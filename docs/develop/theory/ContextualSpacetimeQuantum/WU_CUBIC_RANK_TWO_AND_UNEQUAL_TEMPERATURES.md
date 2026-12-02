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

## 7. Wu’s cubic deficit on the entire singular face with a tracial spectator

The rank-two sector of §3 sits in the singular face treated here. We use the two-mode CAR normalization of §2 throughout. The analytic argument covers $R\ge256$, and §8 gives the exact certificate for $1\le R\le256$. [Approved proof][rank-three-proof] · [Independent review][rank-three-review]

**Theorem 7.1 (strict deficit on the singular face).** Let the two physical CAR Gibbs ratios be $R^3$ and $1$, in either order, with $1<R<\infty$. At Wu’s exponent $s=3$ and actual cap $\beta=3\log R$, every nonzero singular positive semidefinite $X\in M_4(\mathbb C)$ has strictly positive deficit in Wu v1 (3.54). Equivalently, the result holds for every Gibbs-sandwiched spectrum $(0,l,m,h)$ with $0\le l\le m\le h$ and $h>0$, in every complex orthonormal eigenframe. This includes ranks one, two and three and every repeated root. The entropy at the boundary uses $0\log 0=0$. [Wu v1, (3.54)–(3.55)][rank-three-wu]

**Proof (physical normalization and fermionic swap).** In occupation order $00,01,10,11$, put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_s=e\otimes I$, $J=Z\otimes e$, $P_0=JJ^\dagger$ and $P_1=J^\dagger J$. The density and sandwich are

$$
d_R=\frac{\operatorname{diag}(1,R^3)}{1+R^3},\qquad
D=(I/2)\otimes d_R,\qquad S_D=D^{1/6},\qquad M=S_DXS_D.
$$

The unitary fermionic swap $\mathcal F|ij\rangle=(-1)^{ij}|ji\rangle$ conjugates $J_s$ to $J$ and $J$ to $J_s$. It sends $D$ to $d_R\otimes(I/2)$. Conjugating the jumps, their reference factors and $M$ together preserves the operator deficit by trace invariance. Faithfulness of $D$ makes the sandwich a rank-preserving bijection on the positive cone. Scaling $M$ by $h$ multiplies the deficit by $h^3$, since the extra logarithms in the spectral and total-mass terms cancel. We therefore work at $h=1$ and write $x=m/h$, $y=l/h$.

In a complex eigenframe $(u_0,u_l,u_m,u_h)$ of $M$ with roots $(0,y,x,1)$, set $w_{ik}=|\langle u_i,J u_k\rangle|^2$, with target $i$ and source $k$. Use $w_{ik}^s$ for the spectator jump. All traces and partial traces are ordinary. The positive generator of a jump $J_j$ at cubic-root ratio $r$ is $2K_{J_j}/(1+r^3)+2r^3 K_{J_j^\dagger}/(1+r^3)$, where $K_B(X)=\{B^\dagger B,X\}/2-B^\dagger XB$. The occupation terms commute with $D$, and $S_DJ_jS_D^{-1}=r^{-1/2}J_j$. The trace against $M^2$ with Wu’s prefactor $ss'/4=9/8$ gives the directed cost from §2,

$$
C_r(\lambda_i,\lambda_k)
=\frac9{4(1+r^3)}(r\lambda_i-\lambda_k)^2(r\lambda_i+\lambda_k).
$$

Thus the exact cubic expression applies at zero roots as well. Let $E_s=\sum_{ik}C_1(\lambda_i,\lambda_k)w_{ik}^s$. Use the actual coefficient in (3.55), and define

$$
\begin{gathered}
\eta=\alpha\beta=\frac94\frac{R^2-1}{R^2+R+1},\qquad
\alpha=\frac{\eta}{3\log R},\qquad \alpha(1)=\frac12,\qquad T=1+x^3+y^3,\\
f=\operatorname{Tr}(M^3\log M^3)-T\log(T/2),\\
\gamma=\frac9{4(1+R^3)},\quad U=\gamma R^2,\quad V=\gamma R,\quad K=U+V,\\
c=\gamma-\alpha\log(1+R^{-3}),\qquad q=\gamma(R^3-1)-\eta,\qquad d=K-q.
\end{gathered}
$$

The row and column sums of $w_{ik}$ are the diagonal entries of $P_0$ and $P_1$ in this frame. The reference logarithm is $\log D=-\log2\,I-\log(1+R^{-3})I-\beta P_0$. Consequently the entropy has the cold term $+\beta\operatorname{Tr}(M^3P_0)$, and the original deficit takes the form

$$
\Delta=E_s+cT+q\operatorname{Tr}(M^3P_0)
-\sum_{ik}(U\lambda_i^2\lambda_k+V\lambda_i\lambda_k^2)w_{ik}-\alpha f.
\tag{7.1}
$$

Algebra gives

$$
K=\frac94\frac{R}{R^2-R+1},\qquad
\frac dK=\frac{2(2R+1)}{(R+1)(R^2+R+1)},\qquad 0\le q\le K\quad(R\ge1).
\tag{7.2}
$$

For $\beta>0$, the reciprocal of $\alpha$ is $(2\beta/9)[\coth(\beta/3)+\coth(\beta/6)]$. The function $z\coth z$ increases by $\sinh(2z)>2z$ for $z>0$. Hence $\alpha$ decreases with $R$ from its continuous value $1/2$. As the relative entropy against $D$ is nonnegative, the actual-cap result also implies the inequality with a larger finite external cap. [Independent normalization check][rank-three-review]

**Proof (spectator compression and the two highest lines).** Set $A=M^{3/2}$, $a=x^{3/2}$, $b=y^{3/2}$, and $A_0=\mathcal E(A)=I\otimes Q$ with $Q=(\operatorname{Tr}_s A)/2$. The expectation $\mathcal E$ is the Hilbert–Schmidt orthogonal projection onto $I\otimes M_2$. Put

$$
G=\|A-A_0\|_2^2,\qquad G_0=\frac{(1-a)^2+b^2}{2},\qquad g=a-b.
$$

Cauchy–Schwarz applied to the integral of $(3/2)\sqrt{z}$ between two nonnegative roots bounds the square of their $3/2$-power difference by $(9/8)(\lambda_i-\lambda_k)^2(\lambda_i+\lambda_k)$. Applying this cellwise to $E_s$ gives the lower bound $\operatorname{Tr}(A L_s^0(A))$, where $L_s^0(B)=B-J_sBJ_s^\dagger-J_s^\dagger BJ_s$. Its eigenvalues are $0,1,1,2$ on the spectator Pauli components $I,\sigma_x,\sigma_y,Z$, respectively. Thus $E_s\ge G$.

Let $P$ project onto $u_m,u_h$, and $L$ onto $u_l$. The eigenvalues of $(\operatorname{Tr}_s P)/2$ are $(1+\rho)/2,(1-\rho)/2$ with $0\le\rho\le1$. Put $\epsilon=1-\rho$ and $e_P=\|P-\mathcal E(P)\|_2^2=1-\rho^2=2\epsilon-\epsilon^2$. Choose $\Pi=I\otimes|v\rangle\langle v|$ along a top eigenvector of $(\operatorname{Tr}_s P)/2$. Every rank-two product projection $\Pi'=I\otimes|v'\rangle\langle v'|$ satisfies $\operatorname{Tr}(P\Pi')\le1+\rho$, with equality at $\Pi$. Relative to the top mass $1+a$, the lost weight on $P$ costs at least $a[2-\operatorname{Tr}(P\Pi')]$, while the remaining lines return at most $b[2-\operatorname{Tr}(P\Pi')]$. It follows that $\operatorname{Tr}(A\Pi')\le1+a-g\epsilon$. If $\nu\ge\mu$ are the eigenvalues of $Q$ and $S=1+a+b$, then $\max_{\Pi'}\operatorname{Tr}(A\Pi')=2\nu$ and $2(\nu+\mu)=S$. Thus $0\le2(\nu-\mu)\le1+g-2g\epsilon$ and

$$
\begin{aligned}
G&=T-\frac{S^2+[2(\nu-\mu)]^2}{4},\\
G_0+g\epsilon(1+g-g\epsilon)&\le G\le G_0+\frac{(1+g)^2}{4}.
\end{aligned}
\tag{7.3}
$$

The weight bounds use the ordering of the eigenvalues and permit any choice of the labelled lines at a tie.

**Proof (square-root comparison).** Applying the same power-difference inequality to $R\lambda_i,\lambda_k$ gives a lower bound on the cold energy together with its reference term. On Hermitian $B$ define

$$
\begin{gathered}
k(B)=c_2\operatorname{Tr} B^2+q_2\operatorname{Tr}(B^2P_0)-K_2\operatorname{Tr}(BJBJ^\dagger),\\
c_2=\frac{2}{1+R^3}-\alpha\log(1+R^{-3}),\qquad
q_2=2-\frac4{1+R^3}-\eta,\qquad K_2=\frac{4R^{3/2}}{1+R^3}>0.
\end{gathered}
$$

The occupation and conjugation maps in the polarization of $k$ preserve $I\otimes M_2$. Thus the mixed terms vanish for $H=A-A_0$, giving $k(A)=k(A_0)+k(H)$. Hilbert–Schmidt Cauchy–Schwarz on the two diagonal cold blocks, with $Z$ acting by conjugation, bounds the absolute overlap of $H$ by $\|HP_0\|_2\|HP_1\|_2$. The smaller eigenvalue of the resulting two-variable quadratic form gives

$$
k(H)\ge\left[c_2+\frac{q_2-\sqrt{q_2^2+K_2^2}}{2}\right]G
\ge (k_*-K_2/4)G,\qquad k_*=c_2-\frac{(K_2-q_2)^2}{4K_2}.
$$

The difference between the two coefficients is $(\sqrt{q_2^2+K_2^2}-K_2)^2/(4K_2)$. For a top eigenvector of $Q$ let $z$ be its expectation of $Z$. Direct multiplication gives

$$
\begin{aligned}
k(A_0)/2={}&(c_2+q_2/2-K_2/4)(\nu^2+\mu^2)-(K_2/2)\nu\mu\\
&+(q_2/2)(\nu^2-\mu^2)z+(K_2/4)(\nu-\mu)^2z^2.
\end{aligned}
$$

Completing the square in $(\nu-\mu)z$ yields $k(A_0)\ge k_*\operatorname{Tr}A_0^2-4\nu\mu W$ with $W=(K_2+q_2^2/K_2)/4$, including $\nu=\mu$. From (7.3), $4\nu\mu=b(1+a)+G-G_0$. Substitution into $\Delta\ge E_s+k(A)-\alpha f$, followed by both endpoints of (7.3), gives

$$
\Delta\ge k_*T+(1-K_2/4)G_0-Wb(1+a)
+\min(0,1-K_2/4-W)\frac{(1+g)^2}{4}-\alpha f.
\tag{7.4}
$$

**Proof (cubic comparison with the same high projection).** Put $t=\operatorname{Tr}(PP_0)$ and $v_l=\langle u_l,P_1 u_l\rangle$. The designated remaining line is $u_0$ even when more than one root vanishes. Since $P+L+|u_0\rangle\langle u_0|=I$ and $\operatorname{Tr}P_0=2$, the exact occupation identity is

$$
t-v_l=1-\langle u_0,P_0 u_0\rangle=\langle u_0,P_1 u_0\rangle.
\tag{7.5}
$$

In particular $(v_l,t-v_l)$ lies in the closed unit square. Define

$$
\begin{gathered}
B=x(1-x)[Ux+V(1+x)],\qquad B_y=y(U+Vy),\qquad E=Ky^3,\\
F=Uy^2+Vy-qy^3=y(1-y)[Uy+V(1+y)]+dy^3\ge0,\\
L_0=Kx^3/2,\qquad \kappa=\min\{g(1+g)-Kx^3,\,g-L_0\},\\
B_0=\begin{cases}B&\kappa\le0,\\ \min(B,B^2/\kappa)&\kappa>0,\end{cases}\qquad
Q_0(t,v_l)=L_0t^2-(d+B_0)t+Ev_l^2+(F-E)v_l-B_y t v_l.
\end{gathered}
$$

We will use the lower bound

$$
\Delta\ge cT-F+G_0-\alpha f+\min(0,\kappa)
+\min_{0\le v_l\le1,\;0\le t-v_l\le1}Q_0(t,v_l).
\tag{7.6}
$$

Write $W_{HH}=\operatorname{Tr}(PJPJ^\dagger)$. The row marginal gives $W_{HH}\le t$. In its orthogonal decomposition the product compression $\mathcal E(P)$ has cold diagonal entries $t/2$ and $1-t/2$. Its contribution is $t-t^2/2$. The remainder has squared norm $e_P$ and contributes at most $e_P/2$ by the overlap bound used for $H$, so $W_{HH}\le t-t^2/2+e_P/2$.

On the high pair, subtract the row baseline $K\lambda_i^3$ from the coefficient of each directed weight. At target $x$, source $1$, the difference is $B$. At target $1$, source $x$, it is $-(1-x)[U+V(1+x)]\le -B$. The two diagonal differences vanish. The omitted row mass costs at least $Kx^3(t-W_{HH})$ relative to the full high-row baseline $K\operatorname{Tr}(M^3PP_0)$. Adding the field and using (7.2) yields a lower bound on the high contribution of $L_0(t^2-e_P)-dt-B|w_{mh}-w_{hm}|$.

In addition to $|w_{mh}-w_{hm}|\le W_{HH}\le t$, phase $J$ so that the corresponding $\langle v,ev\rangle$ is real. This preserves the weights and makes the compression of $J-J^\dagger$ to $\Pi$ zero. The operator norm of $J-J^\dagger$ is one. The two high vectors have squared leakages $\epsilon_m,\epsilon_h$ out of $\Pi$ with sum $\epsilon$. Subtracting the zero compression bounds the amplitude of $J-J^\dagger$ between them by $\sqrt{\epsilon_m}+\sqrt{\epsilon_h}\le\sqrt{2\epsilon}$. The amplitude of $J+J^\dagger$ is at most $\sqrt{2(w_{mh}+w_{hm})}\le\sqrt{2t}$. The real part of the product of these amplitudes with one conjugated equals the difference of the two directed squared moduli. Therefore

$$
|w_{mh}-w_{hm}|\le\min(t,2\sqrt{t\epsilon}).
\tag{7.7}
$$

From (7.3), the residual $G-G_0-L_0e_P$ is at least $\kappa\epsilon$, since after factoring out $\epsilon$ the two endpoints of the affine coefficient are $g(1+g)-Kx^3$ and $g-L_0$. When $\kappa>0$, the square $(\sqrt{\kappa\epsilon}-B\sqrt{t/\kappa})^2$ pays for the $2\sqrt{t\epsilon}$ bound at cost $B^2t/\kappa$. The bound by $t$ instead costs $Bt$. When $\kappa\le0$, the bound by $t$ and $\kappa\epsilon\ge\kappa$ apply.

The high-to-low reward at target $u_l$ is at most $(Uy^2+Vy)(1-v_l)$ by the row marginal. From $u_l$ into the high pair the sum of weights is at most $t v_l$, since $J=P_0JP_1$ and $\|PP_0\|^2\le\|PP_0\|_2^2=t$. Those rewards are at most $B_y t v_l$. The low diagonal weight is at most $v_l(1-v_l)$ by Cauchy–Schwarz. Including the low field gives the lower bound $-F+(F-E)v_l+Ev_l^2-B_y t v_l$. The mixed rewards with the designated zero line vanish. Together the bounds prove (7.6) at every ordered spectrum, including $y=0$, $x=y$ and $x=1$.

**Proof (analytic sign for $R\ge256$).** Let $H_T=1+a^2$ and $f_H=a^2\log a^2-H_T\log(H_T/2)$. The entropy splits as

$$
f=f_H-y^3\log\frac{T}{2y^3}-H_T\log(1+y^3/H_T).
\tag{7.8}
$$

Both subtracted terms are nonnegative, using the continuous convention at $y=0$. To bound $f_H\le(1-a)^2$, put $w=(1-a^2)/(1+a^2)$. The derivative of the binary divergence to the fair coin in $w$ is $\operatorname{atanh}w$. The derivative of $1-\sqrt{1-w^2}$ is $w/\sqrt{1-w^2}$, which dominates $\operatorname{atanh}w$ by comparing their derivatives $(1-w^2)^{-3/2}$ and $(1-w^2)^{-1}$ and their common value zero at $w=0$. Integrating and multiplying by $H_T$ gives the desired entropy bound, including the endpoints by continuity. In particular $f\le2G_0\le2G$.

Put $p=\operatorname{Tr}(M^3P_0)$. The overlaps multiplying $U,V$ in (7.1) are at most $p^{2/3}(T-p)^{1/3}$ and $p^{1/3}(T-p)^{2/3}$, respectively. Compress the two powers to the cold ground and excited blocks and apply Schatten Hölder with exponents $3/2,3$, transporting the excited block with $Z$. For example, in an eigenbasis of the compression of $M^2$, scalar Jensen bounds $\operatorname{Tr}[(P_0 M^2 P_0)^{3/2}]\le p$. For the compression of $M$, the same argument uses exponent $3$. The complementary block has the corresponding bounds with $T-p$.

By (7.2), $d/K\le6/R^2\le1/(R+1)$, so $q\ge U$. Writing $z_0=(p/T)^{1/3}$ and using $\max_{[0,1]}z_0^2(1-z_0)=4/27$, the field minus the two overlaps is bounded below by $-T(4U/27+V)$. For $R\ge256$ this is at least $-KT/6$, since $4/27+1/R<1/6$ and $V=U/R$. Also

$$
K\le\frac1{112},\qquad \alpha\le\frac9{64},\qquad
cR^3\ge\frac94(1-R^{-3})-\frac9{64}>\frac{21}{10}.
$$

Here $K$ decreases for $R>1$, the bound for $\alpha$ follows from $\log2>2/3$, and $\log(1+R^{-3})\le R^{-3}$. If $\Delta\le0$, then (7.1), $c>0$ and $T\le3$ give

$$
G\le\frac{KT}{6(1-2\alpha)}\le\frac1{161}<\frac1{128}.
$$

Since $G\ge G_0$, we have $a\ge7/8$, $b\le1/8$, $y\le1/4$ and $g\ge3/4$. In particular $\kappa\ge1/2$ by its two defining terms. With $\delta_a=1-a$, the constants satisfy

$$
L_0-B_y\ge K/8,\qquad B\le(17/16)K\delta_a,
\qquad B_0\le3K^2\delta_a^2,\qquad d\le6K/R^2.
$$

For the first bound use $B_y\le Ky$ and $a^2/2-y\ge17/128$. For the second use $1-x\le\delta_a$ and $x[Ux+V(1+x)]\le K+V\le(17/16)K$. The third follows from $B_0\le B^2/\kappa$. Since $0\le v_l\le t$ and $F\ge0$, the quadratic in (7.6) is bounded below by

$$
\frac K8 t^2-(d+3K^2\delta_a^2+Ky^3)t.
$$

Completing the square and using $(r_1+r_2+r_3)^2\le3(r_1^2+r_2^2+r_3^2)$ bounds the possible loss by

$$
\frac{216K}{R^4}+54K^3\delta_a^4+6K y^6.
$$

The first loss multiplied by $R^3$ is $216K/R<1/100$. Also $T\ge113/64$, so the scaled constant after this loss is at least $(21/10)(113/64)-1/100=11833/3200>7/2$. The second loss is at most $(1/2-\alpha)\delta_a^2$ by $K\le1/112$ and $\delta_a\le1/8$. The third loss is at most $y^3/100$ by $y\le1/4$. Inserting (7.8) into (7.6), bounding $f_H$ as above and using $-F\ge-Uy^2-Vy$, gives

$$
\Delta\ge \frac72 R^{-3}+\frac{49}{100}y^3
+\alpha y^3\log\frac{H_T}{2y^3}-Uy^2-Vy.
\tag{7.9}
$$

For $y=0$ the constant is strictly positive. For $z=Ry\ge6$ the rewards are at most $(9/4)(1/6+1/36)y^3=(7/16)y^3$, and the logarithm in (7.9) is nonnegative. For $0<z\le6$, the logarithmic coefficient obeys

$$
\begin{aligned}
\frac{49}{100}+\alpha\log\frac{H_T}{2y^3}
&=\frac{49}{100}+\eta+\alpha\log\frac{H_T}{2z^3}\\
&\ge\frac{49}{100}+\frac94(1-2/R)-\alpha\log432
>\frac95.
\end{aligned}
$$

The last estimate follows from $R\ge256$, $\alpha\le9/64$ and $\log432<9\log2<63/10$. The resulting rational lower bound on the coefficient is $23507/12800>9/5$. Since $R^3(Uy^2+Vy)\le(9/4)(z^2+z)$, we obtain the polynomial lower bound

$$
P(z)=\frac72+\frac95 z^3-\frac94(z^2+z)
=(z-1)^2\left(\frac95z+\frac{27}{20}\right)+\frac{43}{20}-\frac{27}{20}z.
$$

On $[0,3/2]$ the last two terms have sum at least $1/8$. On $[3/2,\infty)$ the derivative is positive, since $P'(3/2)=63/20$ and $P''(z)>0$ there. Hence (7.9) is positive in every case, contradicting $\Delta\le0$ for $R\ge256$. The certificate in §8 supplies the strict sign for $1<R\le256$ and completes the proof. [Analytic derivation and rational checks][rank-three-review]

## 8. Exact dyadic replay for the singular face

The certificate works in $(s,u,v)=(R^{-1/2},\sqrt{x},\sqrt{y})$, where the replay variable $s$ denotes the inverse square root of the ratio. On each closed box with $1/16\le s\le1$ and $0\le v\le u\le1$, it uses (7.4), (7.6), or the classical comparison

$$
\Delta\ge (c-4U/27-V)T+G_0-\alpha f.
\tag{8.1}
$$

The last comparison uses the Hölder estimates in §7 and is applied only on boxes with $R\ge4$. There $d\le V$ by (7.2) and $R^2-3R-1\ge0$, so $q\ge U$.

All real inequalities are enclosed by outward rounding on the integer grid of scale $2^{62}$. Each partial derivative of $f$ in $a^2$ or $b^2$ is $\log(2p/T)\le0$ on $[0,1]^2$, where $p$ is the corresponding variable. Hence the two lower endpoints give its upper enclosure. The coefficient $\alpha$ increases with the replay variable $s$ by §7, with exact value $1/2$ at $s=1$. For other endpoints use $\beta=-6\log s>0$. Logarithms use binary scaling to $[1,2]$ and the series with parameter $z=(x-1)/(x+1)\in[0,1/3]$. After 22 terms the nonnegative tail is bounded by $2(1/3)^{45}/[45(1-1/9)]<2^{-69}$, so one upper rounding unit at scale $2^{62}$ suffices. At zero the entropy factors use the continuous extension of $p\log p$.

For a tighter evaluation of (7.4), set $\mathrm{Ent}_{\rm tr}=f+T\log2$ and $B_{\rm tr}=T-S^2/4-\mathrm{Ent}_{\rm tr}/2$. The right-hand side of (7.4) equals

$$
\begin{aligned}
B_{\rm tr}
&+\frac{2-K_2}{4}[T+G_0+b(1+a)]-\frac{q_2^2}{4K_2}[T+b(1+a)]\\
&+\min(0,1-K_2/4-W)\frac{(1+g)^2}{4}
+(1/2-\alpha)\mathrm{Ent}_{\rm tr}-\alpha T\log\frac{1+s^6}{2s^3}.
\end{aligned}
$$

This follows from $c_2+q_2/2=1-\eta/2-\alpha\log(1+R^{-3})$ and (7.3). The replay encloses $B_{\rm tr}$ by the centered mean-value bound in $(a,b)$. Its derivative in $a$ is $2a-S/2-2a\log a-a\log(4/T)$, continuous at $a=0$. Interchanging $a,b$ gives the other derivative. The replay uses algebraically equivalent expressions in $s$ for $q_2$, $2-K_2$ and $K-q$ to enclose these differences.

For (7.6), write $w=t-v_l$ using (7.5). After substitution the coefficients of $v_l^2,w^2,v_lw,v_l,w$ are bounded below independently, since their monomials are nonnegative on the closed unit square. When the lower endpoint of $\kappa$ is positive, either upper bound for $B_0$ is valid, and their minimum can be used. Otherwise the bound $B_0\le B$ applies, with the lower endpoint used for $\min(0,\kappa)$. The minimum of the resulting lower polynomial is found on the four edges and at any interior stationary point with positive definite Hessian. A negative Hessian direction precludes an interior minimum. With a singular positive semidefinite Hessian, the value at an interior minimum also occurs at an edge along a null direction. Quotients in the returned lower values of the polynomial minimum are rounded down.

The four closed temperature bands meet at their endpoints. Clipping by $u_0\gets\max(u_0,v_0)$ and $v_1\gets\min(v_1,u_1)$ preserves every point with $v\le u$. The certificate discards only if $v_0>u_1$, and each pair of closed children covers the parent. This includes $v=0$, $u=0$, $v=u$, $u=1$, the band endpoints and every tie. The band at $R=256$ overlaps the analytic proof at that endpoint.

| Replay band in $s$ | Range of $R$ | Accepted boxes | Discarded boxes | Maximum depth |
| --- | --- | ---: | ---: | ---: |
| $[1/2,1]$ | $[1,4]$ | 545458 | 0 | 28 |
| $[1/4,1/2]$ | $[4,16]$ | 333237 | 0 | 29 |
| $[1/8,1/4]$ | $[16,64]$ | 1989 | 0 | 24 |
| $[1/16,1/8]$ | $[64,256]$ | 1520 | 0 | 28 |

The independent review replayed all four bands under Python 3 with zero exit status and verified a strictly positive lower bound on all 882204 accepted boxes. SHA-256 of the code inside the fence, including its final newline, is `d5520d795bc18a1e06c31b07a08265890e8fce8a72114aca142236ed5449d839`. Run the complete block under Python 3. Optional arguments `1` through `4` select the bands in table order. [Independent replay][rank-three-review]

~~~python
from functools import lru_cache
from sys import argv

SCALE = 1 << 62

def ceildiv(a, b):
    return -((-a) // b)

class Interval:
    __slots__ = ('lo', 'hi')

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval(min(products) // SCALE, ceildiv(max(products), SCALE))

    def __truediv__(self, other):
        assert other.lo > 0
        return self * Interval(SCALE * SCALE // other.hi,
                               ceildiv(SCALE * SCALE, other.lo))

    def sq(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return Interval(lo // SCALE, ceildiv(max(self.lo**2, self.hi**2), SCALE))

    def cube(self):
        return self.sq() * self

def point(x):
    return Interval(x, x)

def rational(n, d=1):
    return Interval(n * SCALE // d, ceildiv(n * SCALE, d))

ZERO, ONE, TWO, THREE, FOUR = (rational(i) for i in range(5))
HALF, QUARTER, NINE_FOURTHS = rational(1, 2), rational(1, 4), rational(9, 4)

def small_log(x):
    # 1 <= x <= 2. Sum 22 terms; the omitted tail is < 2^-69.
    z = (x - ONE) / (x + ONE)
    zz = z.sq()
    power = z
    value = ZERO
    for i in range(22):
        value = value + power * rational(1, 2 * i + 1)
        power = power * zz
    value = TWO * value
    return Interval(value.lo, value.hi + 1)

LOG_TWO = small_log(TWO)

@lru_cache(maxsize=32768)
def log_endpoint(n):
    assert n > 0
    exponent = n.bit_length() - SCALE.bit_length()
    if exponent < 0:
        reduced = point(n << (-exponent))
    else:
        reduced = Interval(n >> exponent, ceildiv(n, 1 << exponent))
    return small_log(reduced) + rational(exponent) * LOG_TWO

def log_interval(x):
    return Interval(log_endpoint(x.lo).lo, log_endpoint(x.hi).hi)

def xlogx(x):
    if x.hi == 0:
        return ZERO
    # In this program the interval is the square of one endpoint value.
    # With outward rounding it can touch zero for a small positive endpoint.
    if x.lo == 0:
        assert x.hi <= 1
        return Interval(-64, 0)
    return x * log_interval(x)

@lru_cache(maxsize=32768)
def entropy_range_endpoint(a, b):
    a2, b2 = point(a).sq(), point(b).sq()
    mass = ONE + a2 + b2
    return xlogx(a2) + xlogx(b2) - mass * log_interval(HALF * mass)

@lru_cache(maxsize=32768)
def alpha_endpoint(s):
    if s == SCALE:
        return HALF
    root = point(s)
    v = root.sq()
    eta = NINE_FOURTHS * (ONE - v.sq()) / (ONE + v + v.sq())
    return eta / (rational(-6) * log_endpoint(s))

def edge_minimum(a, b, c):
    value = min(c, a + b + c)
    if a > 0 and -2*a < b < 0:
        value = min(value, c - ceildiv(b*b, 4*a))
    return value

def square_minimum(a, d, b, c, e):
    # a*v^2 + d*w^2 + b*v*w + c*v + e*w on [0,1]^2.
    result = min(edge_minimum(a, c, 0), edge_minimum(a, b+c, d+e),
                 edge_minimum(d, e, 0), edge_minimum(d, b+e, a+c))
    determinant = 4*a*d - b*b
    if a > 0 and determinant > 0:
        v = b*e - 2*d*c
        w = b*c - 2*a*e
        if 0 <= v <= determinant and 0 <= w <= determinant:
            result = min(result, (c*v + e*w) // (2*determinant))
    return result

def xlogx_range(x):
    if x.lo > 0:
        return x * log_interval(x)
    if x.hi <= SCALE // 3:
        return Interval(xlogx(point(x.hi)).lo, 0)
    return Interval(-SCALE // 2, 0)

def variance_gap(a, b, mass):
    # A centered mean-value enclosure for the tracial spectral gap.
    amid, bmid = point((a.lo+a.hi)//2), point((b.lo+b.hi)//2)
    midway_mass = ONE + amid.sq() + bmid.sq()
    sum_roots = ONE + a + b
    midpoint = (midway_mass - QUARTER * (ONE+amid+bmid).sq()
                - HALF*(entropy_range_endpoint(amid.lo, bmid.lo)+midway_mass*LOG_TWO))
    reference = log_interval(FOUR/mass)
    def derivative(root):
        return TWO*root - HALF*sum_roots - TWO*xlogx_range(root) - root*reference
    return midpoint + derivative(a)*(a-amid) + derivative(b)*(b-bmid)

def lower(bounds):
    s, u, v = (Interval(*pair) for pair in bounds)
    x, y = u.sq(), v.sq()
    a, b = u.cube(), v.cube()
    a2, b2 = a.sq(), b.sq()
    mass = ONE + a2 + b2
    g_min = HALF * ((ONE - a).sq() + b2)
    s2 = s.sq()
    s4, s6 = s2.sq(), s2.cube()
    denom = ONE + s6
    gibbs = s6 / denom
    alpha = Interval(alpha_endpoint(s.lo).lo, min(HALF.hi,alpha_endpoint(s.hi).hi))
    field = -(alpha * log_interval(denom))
    entropy = -(alpha * point(entropy_range_endpoint(a.lo, b.lo).hi))

    # Square-root cold bound.
    result = -100 * SCALE
    if s.hi >= SCALE // 3:
        roots = s.cube()
        k = FOUR * roots / denom
        two_minus_k = TWO*(ONE-roots).sq()/denom
        q = (ONE-s2)*(TWO*(ONE+s2+s4)/denom - NINE_FOURTHS*(ONE+s2)/(ONE+s2+s4))
        q_penalty = q.sq()/(FOUR*k)
        slope = HALF*two_minus_k - q_penalty
        d_min = b*(ONE+a)
        extra = point(min(0, slope.lo)) * QUARTER * (ONE+a-b).sq()
        tracial_entropy_low = point(max(0, (entropy_range_endpoint(a.hi,b.hi)
                                             + mass*LOG_TWO).lo))
        reference_extra = log_interval(ONE + (ONE-roots).sq()/(TWO*roots))
        result = (variance_gap(a,b,mass) + QUARTER*two_minus_k*(mass+g_min+d_min)
                  - q_penalty*(mass+d_min) + extra + (HALF-alpha)*tracial_entropy_low
                  - alpha*mass*reference_extra).lo
        if result > 0:
            return result

    # Cubic cold bound using the same high spectral projection as g_min.
    U = NINE_FOURTHS * s2 / denom
    V = NINE_FOURTHS * s4 / denom
    k = U + V
    c = NINE_FOURTHS*gibbs+field
    if s.hi <= SCALE // 2:
        classical = ((c-rational(4,27)*U-V)*mass + g_min + entropy).lo
        result = max(result,classical)
        if result > 0:
            return result
    diff = k * TWO * (TWO+s2) * s4 / ((ONE+s2)*(ONE+s2+s4))
    low_loss = y*(ONE-y)*(U*y + V*(ONE+y)) + diff*b2
    reverse = y*(U+V*y)
    extra_linear = x*(ONE-x)*(U*x + V*(ONE+x))
    gap = Interval(max(0, a.lo-b.hi), max(0, a.hi-b.lo))
    L = HALF*k*a2
    kap = min((gap*(ONE+gap) - TWO*L).lo, (gap-L).lo)
    if kap > 0:
        extra_linear = point(min(extra_linear.hi, (extra_linear.sq()/point(kap)).hi))
    linear = diff + extra_linear
    E = k*b2
    angular = square_minimum((L+E-reverse).lo, L.lo, (TWO*L-reverse).lo,
                             (low_loss-E-linear).lo, (-linear).lo)
    cubic = (c*mass - low_loss + g_min
             + entropy).lo + min(0, kap) + angular
    return max(result, cubic)

def certify(lo, hi, maximum_boxes=1500000):
    stack = [(((lo, hi), (0, SCALE), (0, SCALE)), 0)]
    accepted = discarded = seen = deepest = 0
    while stack:
        box, depth = stack.pop()
        (s0,s1), (u0,u1), (v0,v1) = box
        if v0 > u1:
            discarded += 1
            continue
        u0, v1 = max(u0,v0), min(v1,u1)
        box = ((s0,s1),(u0,u1),(v0,v1))
        seen += 1
        if seen > maximum_boxes or depth > 84:
            raise RuntimeError((box, depth, accepted, discarded))
        if lower(box) > 0:
            accepted += 1
            deepest = max(deepest,depth)
            continue
        sm = (s0+s1)//2
        um = (u0+u1)//2
        vm = (v0+v1)//2
        # Scores select the subdivision axis only. They are not used in bounds.
        scores = ((s1-s0)*SCALE//sm,
                  (u1-u0)*SCALE//max(SCALE-um, sm**3//SCALE**2),
                  (v1-v0)*SCALE//max(vm,sm))
        axis = max(range(3), key=scores.__getitem__)
        left, right = box[axis]
        mid = (left+right)//2
        assert left < mid < right
        for sub in ((mid,right),(left,mid)):
            stack.append((box[:axis]+(sub,)+box[axis+1:], depth+1))
    return accepted, discarded, deepest

if __name__ == '__main__':
    bands = tuple(int(i) for i in argv[1:]) if len(argv)>1 else (1,2,3,4)
    for j in bands:
        assert 1 <= j <= 4
        print(j, certify(SCALE >> j, SCALE >> (j-1)), flush=True)
~~~

## 9. Proof provenance and Lean coverage for the singular face

Wu v1 is the `literature-attested` source for the CAR generator, Gibbs embedding, and original entropy, normalization and cap coefficient in (3.54)–(3.55). Theorem 7.1 is `repo-derived`. The Codex CLI proof derives the common high-projection bounds (7.3), (7.6) and (7.7), the analytic sign for $R\ge256$, and the exact closed-band certificate. Its starting points include the rank-two compression and the preceding repeated-middle and two-level sectors. The approved proof is pinned at SHA-256 `5f3a91902c5a4bda696ee6dfa0150a78815eaa45c8f50a83d76b45c72c17660b`. [Wu v1][rank-three-wu] · [Source evidence][rank-three-source] · [Approved proof][rank-three-proof] · [Rank-two predecessor][rank-three-rank-two] · [Repeated-middle predecessor][rank-three-middle] · [Two-level orbit result][rank-three-two-level]

One separate Codex review via `consensus-rnd:sshx` followed the completed proof. Attempt 1 on 2026-11-28 returned `approve` with no invalid step. The reviewer rederived the physical normalization and swap, checked the same-frame estimates and analytic constants, and extracted and ran the original replay across all four bands. The review’s occupation-label correction is incorporated in (7.5). The audit’s supplementary complex-matrix tests check the trace correspondence on selected frames, while the analytic inequalities and exact closed-box enclosures establish the full range. [Independent review result][rank-three-review]

The previously compiled repaired source for `WuTwoTemperatureCubicPhysicalBridge` covers the product Gibbs density and its sixth root, both jump intertwinings, and the directed trace identities `mode_energy_eq_operator` and `energy_eq_operator` for positive ratios. The existing `WuCubicOperatorBridge` has a compiled equal-cap modular trace identity and weighted spectral energy identity. Its operator inequality concerns the equal-cap repeated-middle sector. The existing compiled `WuNearRankTwoSpectralPerturbation` result is conditional on `hbase`, the strict rank-two input margin, as specified in §5. Lean coverage here is limited to those existing results. Theorem 7.1, including the high-$R$ sign and exact finite-band certificate, has the ordinary proof and independent replay recorded above. The two-temperature full-deficit connector cited in §5 has draft status in the compilation record used here. [Two-temperature physical bridge][rank-three-physical-lean] · [Equal-cap compilation receipt][rank-three-equal-lean] · [Conditional perturbation][rank-three-perturb-lean] · [Compilation context][rank-three-canonical] · [Connector record][rank-three-connector]

[rank-three-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[rank-three-source]: nontracial-ou-primary-source-check-20261117/source-evidence.json
[rank-three-proof]: wu-tracial-spectator-rank-three.txt
[rank-three-review]: consensus-rnd/sshx/wu-tracial-rank-three-audit-01a1da1d-20261128/attempt-1/result.json
[rank-three-rank-two]: wu-cubic-unequal-near-diagonal/tracial-spectator-rank-two-proof.txt
[rank-three-middle]: wu-cubic-unequal-near-diagonal/tracial-spectator-repeated-middle.txt
[rank-three-two-level]: wu-unequal-2plus2-closure.txt
[rank-three-physical-lean]: D5/S3/Quantum/Semigroups/WuTwoTemperatureCubicPhysicalBridge.canonical.lean
[rank-three-equal-lean]: wu-cubic-operator-bridge/operator-verified-receipt.txt
[rank-three-perturb-lean]: D5/S3/Quantum/Semigroups/WuNearRankTwoSpectralPerturbation.canonical.lean
[rank-three-canonical]: wu-two-temperature-canonical.log
[rank-three-connector]: wu-two-temperature-deficit-result.txt

## 追加锚（本行以下为增补区）

## 10. Quantitative margin on the singular face with a tracial spectator

For each finite $R\ge1$, let $\mu(R)$ be the largest applicable bound in the table. Each band is closed at its finite endpoints.

| Cold cubic-root ratio $R$ | Bound |
| --- | ---: |
| $[1,4]$ | $65224348329/2^{62}$ |
| $[4,16]$ | $30887054938/2^{62}$ |
| $[16,64]$ | $117014787476/2^{62}$ |
| $[64,256]$ | $77533375/2^{62}$ |
| $[256,\infty)$ | $2/(3R^3)$ |

**Theorem 10.1 (quantitative singular-face margin).** Use the physical deficit of Definition 2.1 at Wu’s exponent $s=3$ and actual cap $\beta=3\log R$. Let $r=1$ and let $M$ have spectrum $h(0,y,x,1)$ with $h>0$ and $0\le y\le x\le1$, in any complex orthonormal eigenframe. Then $\Delta_1(M)/h^3\ge\mu(R)$ and $\Delta_1(M)/T\ge\mu(R)/3$. For every finite $R\ge256$ the analytic estimate gives $\Delta_1(M)/h^3>2/(3R^3)$. At $R=1$ use $\alpha(1)=1/2$ and the continuous entropy with $0\log0=0$. The fermionic swap of §7 allows either placement of the tracial factor. [Wu v1][wu] · [Slab proof][rank-three-slab-proof] · [Independent review][rank-three-slab-review]

**Proof (finite bands).** Work at $h=1$. The Section 8 checker evaluates outward integer lower bounds on closed boxes in $(R^{-1/2},\sqrt{x},\sqrt{y})$. By (7.5), the occupation variables in (7.6) obey the closed unit-square constraints used by the checker. Order clipping and closed midpoint splitting retain both endpoints of each band, zero roots and ties. On an accepted box, $L=\operatorname{lower}(\mathrm{box})>0$ gives $\Delta_1\ge L/2^{62}$ throughout the box. Taking the minimum of these integers in each band therefore gives its uniform bound.

Use the Python block in §8 and apply the following local edits to the extracted code. The existing main loop prints the extra return value and accepts the same band arguments $1$ through $4$.

~~~diff
     accepted = discarded = seen = deepest = 0
+    minimum = None
@@
-        if lower(box) > 0:
+        bound = lower(box)
+        if bound > 0:
+            minimum = bound if minimum is None else min(minimum, bound)
             accepted += 1
@@
-    return accepted, discarded, deepest
+    return accepted, discarded, deepest, minimum
~~~

The replay calls `certify(SCALE >> j, SCALE >> (j-1))` for band $j$, using `SCALE = 1 << 62` to encode the endpoints $[2^{-j},2^{1-j}]$. Recording the accepted integers uses the existing acceptance predicate, bounds and subdivision. The independent replay reported the following tuples. [Independent exact replay][rank-three-slab-review]

| Band $j$ | Closed interval in $R^{-1/2}$ | Accepted | Discarded | Maximum depth | Minimum $L$ |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | $[1/2,1]$ | 545458 | 0 | 28 | 65224348329 |
| 2 | $[1/4,1/2]$ | 333237 | 0 | 29 | 30887054938 |
| 3 | $[1/8,1/4]$ | 1989 | 0 | 24 | 117014787476 |
| 4 | $[1/16,1/8]$ | 1520 | 0 | 28 | 77533375 |

**Proof (analytic margin).** Use the notation of §7 with $h=1$. In (7.1) the spectator energy satisfies $E_s\ge G\ge G_0=((1-a)^2+b^2)/2$, where $a=x^{3/2}$ and $b=y^{3/2}$. Equation (7.8) and $f_H\le(1-a)^2$ give $f\le2G$. For $R\ge256$, the two Hölder overlap bounds and $q\ge U$ give a combined reward minus occupation field of at most $KT/6$. The constants satisfy $K\le1/112$, $\alpha\le9/64$, $d\le6K/R^2$ and $cR^3>21/10$ as in §7. Suppose $\Delta_1\le2/(3R^3)$. Using $cT>0$ and $T\le3$ in (7.1) gives

$$
(1-2\alpha)G
\le KT/6+\frac{2}{3R^3}
\le \frac1{224}+\frac{2}{3\cdot256^3}
< \frac1{200}<\frac{23}{32\cdot128}.
$$

Since $1-2\alpha\ge23/32$, this implies $G<1/128$. Hence $a\ge7/8$, $b\le1/8$, $y\le1/4$ and $g\ge3/4$. In (7.6) these bounds give $\kappa>1/2$, $L_0-B_y\ge K/8$ and $B_0\le3K^2(1-a)^2$, using $B\le(17/16)K(1-a)$. With $F\ge0$ and $0\le v_l\le t$, one has

$$
Q_0(t,v_l)\ge (K/8)t^2-\bigl(d+3K^2(1-a)^2+Ky^3\bigr)t .
$$

Completing the square bounds the loss by $216K/R^4+54K^3(1-a)^4+6Ky^6$. The three terms are bounded, respectively, by $1/(100R^3)$, $(1/2-\alpha)(1-a)^2$ and $y^3/100$. Also $cTR^3>(21/10)(113/64)>7/2+1/100$. Inserting (7.8) in (7.6), using $T\ge H_T=1+a^2$ and $-F\ge-Uy^2-Vy$, thus gives (7.9) throughout the region forced by the supposition.

At $y=0$, (7.9) gives $R^3\Delta_1\ge7/2$ by continuity. For $z=Ry\ge6$, the rewards satisfy $Uy^2+Vy\le(7/16)y^3$ and the logarithm in (7.9) is nonnegative. This gives $R^3\Delta_1\ge7/2+(21/400)z^3$. For $0<z\le6$, use $\eta\ge(9/4)(1-2/R)$ and $\log432<63/10$ in the logarithmic coefficient of (7.9) to get

$$
\frac{49}{100}+\alpha\log\frac{H_T}{2y^3}
\ge \frac{49}{100}+\frac94(1-2/256)-\frac9{64}\frac{63}{10}
=\frac{23507}{12800}>\frac95.
$$

As $R^3(Uy^2+Vy)\le(9/4)(z^2+z)$, the resulting polynomial lower bound expands as

$$
\begin{aligned}
R^3\Delta_1\ \ge\ P(z)
&=\frac72+\frac95z^3-\frac94(z^2+z)\\
&=\frac{419}{625}+\frac{63}{500}(z-6/5)
+\left(\frac95 z+\frac{207}{100}\right)(z-6/5)^2 .
\end{aligned}
$$

The quadratic coefficient in the last line is at least $2$ for $z\ge0$. Completing the square gives $P(z)\ge 419/625-(63/500)^2/8=1336831/2000000>2/3$. All cases contradict the supposition. Restoring $h$ uses cubic homogeneity as in §7, and $T\le3h^3$ yields the trace-normalized estimate. [Analytic margin audit][rank-three-slab-review]

## 11. Full-rank slab with one small root

**Theorem 11.1 (strict original deficit with one small root).** Let $1\le r\le R<\infty$ be the two physical cubic-root ratios. At $s=3$ and actual cap $\beta=3\log R$, let $X$ be positive definite and let $M=D_r^{1/6}XD_r^{1/6}$ have spectrum $h(u,y,x,1)$ with $h>0$ and $0<u\le y\le x\le1$ in any complex orthonormal frame. Suppose

$$
0<u\le\mu(R)/36,\qquad
1\le r\le\min\{R,\exp(\mu(R)/104)\}.
\tag{11.1}
$$

Then $\Delta_r(M)>h^3\mu(R)/2$ and $\Delta_r(M)/T>\mu(R)/8$. The same conclusion holds under the joint conditions

$$
u^3\le\frac1{2(1+R^3)},\qquad
9u+26\log r\le\mu(R)/2,\qquad 1\le r\le R .
\tag{11.2}
$$

The other three roots are arbitrary subject to ordering, including repeated roots. For $R>1$ the slab includes $r>1$. At $R=1$ the cap forces $r=1$ and the coefficient is $\alpha(1)=1/2$. The fermionic swap conjugates both physical jumps and exchanges the Gibbs factors. [Slab proof][rank-three-slab-proof] · [Independent review][rank-three-slab-review]

**Proof (raising the designated zero root).** At $h=1$, form $M_0$ by replacing $u$ by zero in the same frame, with the other eigenvalues and eigenvectors fixed. Compare $M$ and $M_0$ first at $r=1$, using the physical weights of Proposition 2.2. In each directed cell, the pure cubics increase. Any changed mixed monomial starts at zero and ends at most $u$ because every root is in $[0,1]$. At ratio $t\in\{1,R\}$ the loss is at most $(9/4)u(t^2+t)/(1+t^3)\le (9/4)u$, since $1+t^3-t^2-t=(t-1)^2(t+1)$. Each jump has total squared weight two, so the two energies lose at most $9u$.

Write $p=u^3$, $T_0=1+x^3+y^3\ge1$, $g(z)=z\log z$ with $g(0)=0$, and $\ell=\langle v_u,(\log D_1)v_u\rangle$ for the designated lifted eigenline. The entropy increment is exactly

$$
H_{D_1}(M)-H_{D_1}(M_0)
=p\log p-p\ell-\bigl[g(T_0+p)-g(T_0)\bigr].
\tag{11.3}
$$

For $p>0$ this is nonpositive exactly when $\ell\ge \log p-[g(T_0+p)-g(T_0)]/p$, and it is negative exactly when that comparison is strict. At $p=0$ the increment vanishes. The smallest eigenvalue of $D_1$ is $d_*=[2(1+R^3)]^{-1}$, so $\ell\ge\log d_*$. Since $g'(z)=1+\log z\ge1$ on $[T_0,T_0+p]$, the entropy increment is at most $p\log(p/d_*)-p$. Thus the uniform hypothesis $0<p\le d_*$ gives an increment at most $-p$, including at $p=d_*$. Theorem 10.1 now gives $\Delta_1(M)\ge\mu(R)-9u+\alpha(R)u^3$.

**Proof (temperature transfer).** Vary the spectator ratio from $1$ to $r$ at fixed $M$ in the same physical frame. At intermediate ratio $t$ the input is $X_t=D_t^{-1/6}MD_t^{-1/6}$, with $D_t=d_t\otimes d_R$. The cold energy is independent of $t$ by Proposition 2.2. The cap stays $3\log R$ along this path, so $\alpha(R)$ is constant. By the cell derivative estimate in the proof of Theorem 4.1, the spectator energy changes by at most $(135/8)\log r$. The operator norm of the derivative of $\log d_t$ in $\log t$ is at most $3$, so the reference term changes by at most $3T\log r$. Using $T\le4$ at $h=1$ and $\alpha\le3/4$ gives a total loss of at most $(207/8)\log r\le26\log r$. Therefore, in the original units, whenever $u^3\le d_*$,

$$
\frac{\Delta_r(M)}{h^3}\ge
\mu(R)-9u-26\log r+\alpha(R)u^3 .
\tag{11.4}
$$

In (11.1), if a finite-band margin is selected then $\mu(R)\le1/16$ and $R\le256$. Hence $(\mu(R)/36)^3\le 1/576^3\le [2(1+256^3)]^{-1}\le d_*$. If the analytic margin is selected, $(\mu(R)/36)^3=(54R^3)^{-3}\le d_*$, using $54^3(R^3)^3\ge2(1+R^3)$ for $R\ge1$. The two losses in (11.1) are each at most $\mu(R)/4$. Condition (11.2) directly gives the needed Gibbs bound and total loss. Since $\alpha(R)u^3>0$, (11.4) gives the strict inequalities in both cases. Cubic homogeneity follows from cancellation of the scaling logarithms in the spectral and mass terms, and $T\le4h^3$ yields the trace-normalized conclusion. Faithfulness of $D_r$ identifies the embedded full-rank matrices with positive definite $X$. The directed cells and the entropy are continuous in a fixed frame at a vanishing root, including boundary spectra with ties. [Same-frame perturbation proof][perturb] · [Entropy and temperature audit][rank-three-slab-review]

## 12. Proof provenance and scope of the full-rank slab

Wu v1 supplies the original signed two-mode normalization, deficit and coefficient. Theorems 10.1 and 11.1 are repo-derived results in ordinary mathematics. The approved slab proof has SHA-256 a9ed2dc5bafe98ff9d226cfcef3665340d752e309b87bf529d30aec5c22251cc. The independent Codex review via sshx, attempt 1 on 2026-11-28, returned approve, reproduced the integer minima across all 882204 accepted boxes, and checked the analytic margin and strict entropy gain. [Wu v1][wu] · [Approved proof][rank-three-slab-proof] · [Review result][rank-three-slab-review]

The scope is Wu v1 (3.54)–(3.55) for finite physical two-mode complex CAR at exponent three, on the stated singular face and full-rank slab at the actual cap. The Lean coverage is as recorded in §§5 and 9 for the physical correspondence and conditional perturbation. The quantitative singular margins and slab conclusion have the ordinary proof and independent exact replay recorded here. The full two-temperature positive cone and the general signed-spin conjecture remain open in this treatment.

[rank-three-slab-proof]: wu-tracial-rank-three-full-rank-slab.txt
[rank-three-slab-review]: consensus-rnd/sshx/wu-rank-three-slab-audit-01a1da1d-20261128/attempt-1/result.json

## 追加锚（本行以下为增补区）

## 13. Projective bounds in the faithful interior with a tracial spectator

Use Definition 2.1 and Proposition 2.2 with $r=1$, so $D=D_1=(I/2)\otimes d_R$, $1<R<\infty$ and the actual cap is $\beta=3\log R$. In occupation order $00,01,10,11$ the jumps are $J_c=Z\otimes e$ and $J_s=e\otimes I$. The mode at ratio $t$ has generator $2a_tK_J+2b_tK_{J^\dagger}$, with $K_J(X)=\{J^\dagger J,X\}/2-J^\dagger XJ$. The positive generator satisfies $\mathcal L(I)=0$ and $\operatorname{Tr}(D\mathcal L(X))=0$. Write $G=D^{1/6}$, $B=G^2$, $M=GXG$, $T=\operatorname{Tr}M^3=\|X\|_{3,D}^3$ and $\Delta(X)=\Delta_1(M)$. All traces are ordinary. The original operator deficit is

$$
\Delta(X)=\frac98\operatorname{Tr}\bigl(M^2G\mathcal L(X)G\bigr)
-\alpha(R)\bigl[\operatorname{Tr}(M^3\log M^3)-T\log T-\operatorname{Tr}(M^3\log D)\bigr].
\tag{13.1}
$$

Here $\alpha(t)=3(t^2-1)/[4(t^2+t+1)\log t]=1/[4g(3\log t)]$ for $t>1$, with $\alpha(1)=1/2$, where

$$
g(v)=\frac{v}{18}\bigl[\coth(v/3)+\coth(v/6)\bigr],\qquad g(0)=1/2 .
$$

Since $z\coth z$ is strictly increasing for $z>0$, $\alpha$ is strictly decreasing on $[1,\infty)$. Use $0\log0=0$ at singular inputs. For $X\ne0$ write $\rho=M^3/T$ and $\delta(\rho)=\Delta(X)/T$. Every faithful four-dimensional density arises from a positive definite $X$. The normalized entropy is $D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}[\rho(\log\rho-\log D)]$. For the roots $x_i$ of $\rho^{1/3}$ in a complex orthonormal eigenframe $(v_i)$, the normalized mode energy is

$$
E_t(J,\rho)=\sum_{i,k}\gamma_t(tx_i-x_k)^2(tx_i+x_k)
               |\langle v_i,Jv_k\rangle|^2,\qquad \gamma_t=\frac{9}{4(1+t^3)} .
\tag{13.2}
$$

The index $i$ is the target and $k$ the source. The physical sign in $J_c$ is retained. The fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ exchanges the two jumps and their Gibbs factors, so the results apply to either placement of the tracial spectator. [Wu v1, (3.54)–(3.55)][faithful-interior-wu] · [Approved faithful-interior proof][faithful-interior-proof] · [Independent review][faithful-interior-review]

**Theorem 13.1 (projective lower bound and equality).** Let $\tau=\operatorname{Tr}_s\rho$ be the partial trace over the left spectator and $F=(I/2)\otimes\tau$. Write $d_c(\tau)=E_R(e,\tau)-\alpha(R)D_{\rm rel}(\tau\Vert d_R)$ and $B_c(\rho)=E_R(J_c,\rho)-E_R(e,\tau)$. Define the Hermitian spectator unitaries $U=(e+e^\dagger)\otimes I$ and $V=i(e^\dagger-e)\otimes I$. For $W=U,V$, set

$$
\begin{aligned}
p_i&=x_i^3,\qquad r_{ik}=\frac{\max(x_i,x_k)}{\min(x_i,x_k)},\\
b^W_{ik}&=\frac18|\langle v_i,Wv_k\rangle|^2(p_i-p_k)(\log p_i-\log p_k),\\
\mathcal P(\rho)&=d_c(\tau)+B_c(\rho)
+\sum_{W=U,V}\sum_{i,k}\bigl[\alpha(r_{ik})-\alpha(R)\bigr]b^W_{ik}.
\end{aligned}
\tag{13.3}
$$

The sum is over ordered pairs. Both cold terms are nonnegative. In every complex frame, $\delta(\rho)\ge\mathcal P(\rho)$, with strict inequality if $\rho\ne F$. On the full sector $\mathcal P(\rho)\ge0$, equality in Wu’s inequality holds exactly at $\rho=D$, equivalently $X=cI$ for $c>0$. This includes the closed cutoff $\kappa(M)=\lambda_{\max}(M)/\lambda_{\min}(M)\le R$ and permits a negative pair sum when the cold terms offset it.

The product logarithms give the exact entropy split

$$
\delta(\rho)=d_c(\tau)+B_c(\rho)+E_1(J_s,\rho)-\alpha(R)D_{\rm rel}(\rho\Vert F).
\tag{13.4}
$$

Expanding (13.2), the pure terms in the cold energy are affine in $\rho$. The mixed terms subtract positive multiples of $\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\dagger)$ for $J=J_c,J_c^\dagger$. Lieb trace concavity with both arguments equal to $\rho$ makes the energy convex. Each left Pauli conjugation changes $J_c$ at most by a sign, so averaging these conjugations gives $E_R(J_c,F)\le E_R(J_c,\rho)$. The mixed traces and affine terms factor at $F$, yielding $E_R(J_c,F)=E_R(e,\tau)$ and hence $B_c\ge0$. The one-mode cubic theorem gives $d_c\ge0$. Its square completion has a radial term strictly decreasing for root ratios in $(1,R)$ and strictly increasing on $(R,\infty)$, with minimum zero at $R$. Continuity and strict decrease give positivity at ratio one for $R>1$. At ratio $R$ the angular square vanishes exactly in the Gibbs orientation. Thus $d_c(\tau)=0$ exactly at $\tau=d_R$. [Cold-marginal and one-mode checks][faithful-interior-review]

For $P_W=(\mathrm{id}+\operatorname{Ad}_W)/2$, the maps $P_U,P_V$ commute and $P_U P_V\rho=F$. They are trace-self-adjoint mixed-unitary conditional expectations. The trace against $\log P_U\rho$ or $\log F$ is unchanged by $P_U$, which gives the first identity. Data processing under $P_U$ gives the inequality.

$$
D_{\rm rel}(\rho\Vert F)
=D_{\rm rel}(\rho\Vert P_U\rho)+D_{\rm rel}(P_U\rho\Vert F)
\le D_{\rm rel}(\rho\Vert P_U\rho)+D_{\rm rel}(\rho\Vert P_V\rho).
\tag{13.5}
$$

For each $W$ set $A=P_W\rho$, $K=(\rho-W\rho W)/2$ and $h(t)=\operatorname{Tr}[(A+tK)\log(A+tK)]$ for $-1\le t\le1$. Faithfulness gives a positive definite segment, and conjugation by $W$ makes $h$ even. If $S_W=\operatorname{Tr}[(\rho-W\rho W)(\log\rho-W(\log\rho)W)]$, then $D_{\rm rel}(\rho\Vert P_W\rho)=h(1)-h(0)$ and $S_W=4h'(1)$. The resolvent derivative gives

$$
h''(t)=\int_0^\infty\operatorname{Tr}[C_z^2(I+tC_z)^{-2}]\,dz,
\qquad C_z=(A+zI)^{-1/2}K(A+zI)^{-1/2}.
$$

An eigenvalue $c$ of $C_z$ contributes $c^2/(1+tc)^2$, convex and strictly convex when $c\ne0$. Hence $h''$ is even and nondecreasing on $[0,1]$, strictly increasing for $K\ne0$. Integrating $(h''(t)-h''(u))(u-t)\le0$ over the unit square gives $\int_0^1 (1-t)h''(t)\,dt\le\frac12\int_0^1 h''(t)\,dt$. Thus $h(1)-h(0)\le h'(1)/2=S_W/8$, strictly for $K\ne0$. Spectral expansion gives $S_W/8=\sum_{i,k}b^W_{ik}$. If $\rho\ne F$, at least one of the two $K$ is nonzero.

Expanding the spectator jumps gives the sum $(\mathrm{id}-\operatorname{Ad}_U)/2+(\mathrm{id}-\operatorname{Ad}_V)/2$, which transports unchanged through the Gibbs sandwich. Pairing the two orders in the energy trace using the symmetry of the squared entries of each $W$, and then factoring the difference of cubes and logarithms, gives

$$
E_1(J_s,\rho)=\frac9{32}\sum_{W,i,k}|\langle v_i,Wv_k\rangle|^2(x_i-x_k)^2(x_i+x_k)
=\sum_{W,i,k}\alpha(r_{ik})b^W_{ik}.
\tag{13.6}
$$

Equations (13.4)–(13.6) prove the bound and its strictness. At a repeated root the within-eigenspace contributions vanish. Between distinct eigenspaces the weights sum to $\operatorname{Tr}(P_iWP_kW)$ for the corresponding spectral projections, so the expression is independent of the eigenbasis at ties. If $\rho=F$, the spectator energy, conditional entropy and $B_c$ vanish, so $\delta=d_c(\tau)$. This proves the equality assertion. When $\kappa(M)\le R$, every $r_{ik}\le R$ and each term in the signed sum is nonnegative.

**Corollary 13.2 (all-frame enlargement).** For each finite $R>1$ there is an $\eta_R>0$ such that $\kappa(M)\le R+\eta_R$ implies $\Delta(X)\ge0$ in every complex frame, with equality exactly at $X=cI$, $c>0$. This is an existence result at each fixed $R$.

The exact quadratic coefficient of $\Delta(I+uH)$ on centered Hermitian directions $\operatorname{Tr}(DH)=0$ decomposes in the signed thermal basis. On a component of total generator degree $d$ and absolute modular contrast $v$ the multiplier is

$$
\frac94\cosh(v/6)\left[d-\frac{g(v)}{g(3\log R)}\right]
\quad\text{relative to }\|H\|_D^2=\operatorname{Tr}(D^{1/2}HD^{1/2}H).
\tag{13.7}
$$

This is the coefficient of $u^2$, or half the Hessian on the component. In indices $is,jt$ with left indices $i,j$, the signed product of letters $A,C$ has entries $(-1)^{(i+j)s}A_{ij}C_{st}$. Each local family $I,e,e^\dagger,\operatorname{diag}(b,-a)$ has degrees $0,1,1,2$. The products are orthogonal for the displayed norm and diagonalize the generator with eigenvalue the sum of the degrees. The occupation sign in a cold flip cancels against the left parity in its jump. For the entropy coefficient, take $N=GHG$ and an unordered off-diagonal pair at levels $x,y$ of $B$. The divided difference of the derivative of $f(z)=3z^3\log z$, with the mass and Gibbs subtractions, gives $3(x^2+xy+y^2)\log(x/y)/(x-y)$ times $|N_{ij}|^2$. The tie limit is $9x$, with half this coefficient on a single diagonal entry. The quadratic energy is $(9/8)\operatorname{Tr}[(BN+NB)G\mathcal L(H)G]$. Division by the pair weight $2\sqrt{xy}|N_{ij}|^2$, with $v=3|\log(x/y)|$, gives (13.7). At $(R,1)$ only $v=0$ and $v=3\log R$ occur. The centered kernel is the cold degree-one space. Every direction removed by pinching in the left occupation has a spectator off-diagonal letter and a strictly positive multiplier. [Quadratic coefficient][faithful-interior-hessian] · [Gibbs neighborhood proof][faithful-interior-gibbs]

On the pinched algebra, let $M_0,M_1$ be the embedded cold blocks with masses $T_j=\operatorname{Tr}M_j^3$. The entropy splits into the two cold entropies and the spectator mass entropy $\sum_jT_j\log T_j-T\log(T/2)$. Hölder bounds the two spectator mixed traces by products of the mass roots $T_j^{1/3}$. The resulting scalar spectator energy is the diagonal tracial-qubit energy on those roots. Its deficit at $\alpha(R)<1/2$ is strictly positive for unequal masses by the tracial qubit bound at $1/2$ and strict positivity of the mass entropy. Equality requires both cold blocks to be scalar observables and the masses to agree, so the scalars agree. Left $Z$ conjugation preserves the deficit and reverses the removed directions. At every pinched input the first derivative along such a direction vanishes. Hessian continuity and integration along the segment from a pinched input to a nearby observable give strict increase for a nonzero removed direction near $I$. This yields a strict relative neighborhood of the scalar ray, including the Hessian-flat cold directions by the block argument. [Occupation-block bound][faithful-interior-block] · [Independent review][faithful-interior-review]

On $T=1$, the set $\kappa(M)\le R+1$ is compact within the faithful cone because $\lambda_{\min}(M)\ge 4^{-1/3}/(R+1)$. If no enlargement gave strict positivity away from $D$, there would be a sequence $\rho_n\ne D$ with $\kappa(M_n)\le R+1/n$ and $\delta(\rho_n)\le0$. A subsequential limit has $\kappa\le R$ and nonpositive deficit. Theorem 13.1 forces that limit to be $D$. The strict Gibbs neighborhood excludes the sequence there.

**Proposition 13.3 (four distinct roots beyond the cutoff).** At each finite $R>1$ there are open sets of faithful complex observables with four distinct embedded roots, strict inequality, and arbitrarily large $\kappa(M)$. Put $r_0=(1+R)/2$, choose $c>R$ and use $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ on the cold factor. Set

$$
\begin{aligned}
M&=A_0\otimes|+\rangle\langle+|+A_1\otimes|-\rangle\langle-|,\qquad X=G^{-1}MG^{-1},\\
A_0&=\operatorname{diag}(1,r_0),\qquad
A_1=\frac{c}{2}\bigl[(1+r_0)I+(r_0-1)i(e^\dagger-e)\bigr].
\end{aligned}
$$

The roots are $1,r_0,c,cr_0$, so $\kappa(M)=cr_0$. Both physical occupation projections have nonzero commutators with $X$. Both spectator involutions preserve each cold plane. Their nonzero weights between distinct roots compare at ratio $r_0<R$, and the $A_0$ plane has a positive off-diagonal weight. The pair sum in (13.3) is strictly positive. By continuity at the simple spectrum it stays positive in open neighborhoods, including perturbations with nonzero spectator weights between the two cold planes.

## 14. Quantitative continuation from the singular face along parity-odd rays

**Theorem 14.1 (strict mean-scaled continuation).** Let $1<R<\infty$ and let $A\ne0$ be Hermitian with $\Pi A\Pi=-A$ for $\Pi=Z\otimes Z$. Put $m=\|A\|_{\rm op}$ and $Y=mI+A$. Then $Y$ is nonzero singular positive semidefinite, $\operatorname{Tr}(DA)=0$, and for $t=m+c$, $c\ge0$,

$$
t\Delta(Y+cI)\ge m\Delta(Y)>0,\qquad
\Delta(Y+cI)\ge\frac m{m+c}\Delta(Y)
\ge\frac m{m+c}\mu(R)\lambda_{\max}(GYG)^3 .
\tag{14.1}
$$

The first comparison is strict for $c>0$, and $t\Delta(tI+A)$ is strictly increasing on $[m,\infty)$. This holds for arbitrary complex blocks between the two total-parity planes. The proof also applies when a unitary conjugation reverses $A$, fixes $D$ and commutes with $\mathcal L$. [Approved proof][faithful-interior-proof] · [Independent review][faithful-interior-review]

The reversing conjugation makes the spectrum of $A$ symmetric, gives centering against $D$, fixes $B$ and reverses $N=GAG$. Thus $\operatorname{Tr}(tB+N)^3=t^3+qt$ where $q=3\operatorname{Tr}(BN^2)>0$. For $u=1/t<1/m$ and $f(v)=3v^3\log v$, the remainder beyond the degree-three Taylor polynomial of $\operatorname{Tr}f(B+uN)$ at $u=0$ is

$$
3u^4\int_0^\infty z^3\operatorname{Tr}[P_z C_z^4(I+u C_z)^{-1}]\,dz,
\quad P_z=(B+zI)^{-1},\quad C_z=P_z^{1/2}NP_z^{1/2}.
\tag{14.2}
$$

In the log resolvent formula, polynomial division by $B+uN+zI$ leaves $3z^3\operatorname{Tr}(B+uN+zI)^{-1}$ as the sole nonpolynomial integrand. The finite geometric identity for $(I+uC_z)^{-1}$ gives (14.2). Using the spectral resolution $E_{C_z}$, integrate the positive weights $3z^3\operatorname{Tr}[P_z C_z^4\,dE_{C_z}(w)]\,dz$ to obtain a measure $d\nu(w)$. Its integrand is bounded by a constant times $z^3$ near zero and by a constant times $z^{-2}$ at infinity. The support lies in $[-m,m]$ by the congruence $C_z=(B(B+zI)^{-1})^{1/2}A(B(B+zI)^{-1})^{1/2}$. The symmetry makes the measure even. Pairing $w$ and $-w$ replaces $(1+w/t)^{-1}$ by $t^2/(t^2-w^2)$, which increases to its endpoint value as $t\downarrow m$. Monotone convergence and continuity of $v^3\log v$ at zero extend the remainder identity to the singular endpoint.

The quadratic coefficient $Q$ of $\Delta(I+uA)$ is nonnegative by (13.7). The energy and Gibbs-field terms are polynomials of degree at most three. The constant and linear terms of the full deficit vanish at $I$, and symmetry kills the cubic coefficient. The mass term beyond its quadratic part is $\phi(qu^2)$, where $\phi(y)=(1+y)\log(1+y)-y$. By cubic homogeneity,

$$
\begin{aligned}
t\Delta(tI+A)&=t^2Q+\alpha(R)\left[q^2F_0(q/t^2)-\int\frac{t^2}{t^2-w^2}\,d\nu(w)\right],\\
F_0(y)&=\frac{\phi(y)}{y^2}=\int_0^1\frac{1-v}{1+vy}\,dv .
\end{aligned}
\tag{14.3}
$$

As $t$ increases, $t^2Q$ is nondecreasing, the integral is nonincreasing and $q^2F_0(q/t^2)$ is strictly increasing. Theorem 10.1 supplies the positive endpoint margin in (14.1). Equivalently, $\Delta(I+uA)\ge u^4m\Delta(Y)$ for $0<u\le1/m$, with strict comparison for $u<1/m$.

## 15. Physical translation counterexamples and exact replay

**Proposition 15.1 (raw deficit can decrease from a singular endpoint).** At $R=2$ take $K=e+e^\dagger$, $A=I\otimes K$ and $Y=I+A$. Then $Y$ has rank two and $\Delta(Y+(5/2)I)<\Delta(Y)$ by the shared calculation (15.1) and its first two enclosures.

**Proposition 15.2 (mean-scaled deficit can decrease between faithful translates).** At $R=2$ take $a=1/9$, $b=8/9$, $V_0=\operatorname{diag}(b,-a)$, $\epsilon=1/20$ and $A=I\otimes(K+\epsilon V_0)$ with the same $K$. Set $m=-\lambda_{\min}(A)$ and $Y=mI+A$. At $t_1=419/90$ and $t_2=107/9$, both $X_j=t_jI+A$ are faithful translates of the same $Y$. Their exact Gibbs means are $t_j=\operatorname{Tr}(DX_j)$ and $t_2\Delta(X_2)<t_1\Delta(X_1)$.

For both propositions use $X=tI+I\otimes(K+\epsilon V_0)$, with $\epsilon=0$ for Proposition 15.1. The direction is centered and $\mathcal L(A)=I\otimes(K+2\epsilon V_0)$. The spectator generator vanishes on the active algebra and the two $Z$ factors in each cold gain cancel. The spectator factor of the embedded matrix is $(I/2)^{1/3}$, whose cubic trace is one. Its log cancels from the relative entropy in (13.1), giving the exact one-qubit reduction of the physical two-mode deficit. The minimal shift is $m=(\sqrt{4+\epsilon^2}-\epsilon(b-a))/2$. Factoring out $a^{1/3}$ from the cold embedding gives a matrix with diagonal entries $x=t+\epsilon b$, $y=2(t-\epsilon a)$ and off-diagonal entries $\sqrt2$. Let $\ell,h$ be its eigenvalues in increasing order. At $k=9/28$, the energy $E$, cubic mass $T$ and lower diagonal entry $W_0$ of the factored cube are

$$
\begin{aligned}
T&=a(\ell^3+h^3),\qquad W_0=y^3+2(x+2y),\\
E&=\frac98a\bigl[4(x+y)+2\epsilon(b(x^2+2)-2a(y^2+2))\bigr].
\end{aligned}
$$

The exact scalar formula obtained by substituting the cube and the mass into (13.1) is

$$
\begin{aligned}
(\log2)\Delta(X)={}&[E-3ak(h^3-W_0)]\log2-3ak\ell^3\log(\ell/t)\\
&-3ak h^3\log(h/(2t))+kT\log(T/t^3).
\end{aligned}
\tag{15.1}
$$

The $\ell$ term is zero for $\ell=0$. The two $\log a$ terms cancel, and the cubic occupation entry $W_0$ supplies the Gibbs field even when $X$ and $D$ fail to commute. At $\epsilon=0$ the minimum shift is $m=1$. For $\epsilon=1/20$, putting $t=s-2/s+\epsilon(b+2a)$ gives $y-x=s-2/s$, $\ell=x-2/s$ and $h=y+2/s$. Use $s=5,12$, for which $m<2<t$. Every displayed decimal endpoint denotes an exact rational.

| Quantity | $\epsilon$ | $t$ | $\ell$ | $h$ | Replay enclosure | Independent enclosure |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| $\Delta(X)$ | $0$ | $1$ | $0$ | $3$ | $(0.371857,0.371859)$ | $(0.371858034,0.371858035)$ |
| $\Delta(X)$ | $0$ | $7/2$ | $3$ | $15/2$ | $(0.191055,0.191057)$ | $(0.191056182,0.191056183)$ |
| $t\Delta(X)$ | $1/20$ | $419/90$ | $43/10$ | $97/10$ | $(0.639826,0.639828)$ | $(0.639826772,0.639826773)$ |
| $t\Delta(X)$ | $1/20$ | $107/9$ | $353/30$ | $359/15$ | $(0.627845,0.627848)$ | $(0.627846800,0.627846801)$ |

The independent enclosures use a direct physical $4\times4$ calculation, with rational similarity to the factored embedding and a binary-reduced 24-term logarithm bound. The replay below is the approved proof’s direct rational calculation from (15.1). For $\log z$, put $w=(z-1)/(z+1)$ and take the first 20 terms of $2\operatorname{atanh}w$. The tail has absolute value at most $2|w|^{41}/[41(1-w^2)]$. [Approved proof][faithful-interior-proof] · [Independent replay][faithful-interior-review]

The raw decrease mechanism works at every finite $R>1$. Pure cold coherence lies in the kernel of (13.7), and conjugation by $I\otimes Z$ makes $\Delta(I+uA)$ even. Hence $\Delta(tI+A)=O(1/t)$ as $t\to\infty$, whereas $\Delta(Y)>0$ by Theorem 10.1. On the second ray the table also gives a strict raw decrease between the two listed translates. The raw deficit eventually grows as $tQ+O(1)$, with $Q=\epsilon^2(9/2)(1-\alpha(2))ab>0$ by the diagonal degree-two multiplier and its orthogonality to the cold coherence. The general endpoint comparison $t\Delta(tI+A)\ge m\Delta(mI+A)$ remains open on nonsymmetric centered rays.

Run the marked block from the standalone appendix with

~~~sh
awk '/^# BEGIN REPLAY$/{copy=1; next} /^# END REPLAY$/{exit} copy' wu-tracial-faithful-interior-theory-append.txt | python3 -B -
~~~

~~~python
# BEGIN REPLAY
from fractions import Fraction as F


def log_center_radius(value):
    w = (value - 1) / (value + 1)
    polynomial = 2 * sum(w ** (2 * j + 1) / (2 * j + 1)
                         for j in range(20))
    radius = 2 * abs(w) ** 41 / (41 * (1 - w * w))
    return polynomial, radius


def deficit_bounds(eps, t, low, high):
    a, b, k = F(1, 9), F(8, 9), F(9, 28)
    x, y = t + eps * b, 2 * (t - eps * a)
    assert low >= 0 and high > 0
    assert low + high == x + y and low * high == x * y - 2
    mass = a * (low ** 3 + high ** 3)
    cold_cube = y ** 3 + 2 * (x + 2 * y)
    energy = F(9, 8) * a * (
        4 * (x + y) + 2 * eps * (b * (x*x + 2) - 2*a * (y*y + 2)))
    terms = [
        (energy - 3*a*k*(high**3 - cold_cube), F(2)),
        (-3*a*k*high**3, high/(2*t)),
        (k*mass, mass/t**3),
    ]
    if low > 0:
        terms.append((-3*a*k*low**3, low/t))
    center = F(0)
    radius = F(0)
    for coefficient, argument in terms:
        p, e = log_center_radius(argument)
        center += coefficient * p
        radius += abs(coefficient) * e
    p, e = log_center_radius(F(2))
    assert center > radius and p > e
    return (center-radius)/(p+e), (center+radius)/(p-e)


for t, low, high, lower, upper in [
    (F(1), F(0), F(3), 371857, 371859),
    (F(7, 2), F(3), F(15, 2), 191055, 191057),
]:
    left, right = deficit_bounds(F(0), t, low, high)
    assert F(lower, 10**6) < left <= right < F(upper, 10**6)

eps = F(1, 20)
for s, lower, upper in [(F(5), 639826, 639828), (F(12), 627845, 627848)]:
    t = s - 2/s + eps * F(10, 9)
    low = t + eps * F(8, 9) - 2/s
    high = 2 * (t - eps * F(1, 9)) + 2/s
    assert t > 2 and low > 0
    assert 4 + eps**2 < (4 + eps * F(7, 9))**2
    left, right = deficit_bounds(eps, t, low, high)
    assert F(lower, 10**6) < t*left <= t*right < F(upper, 10**6)

print("Verified all four strict rational enclosures.")
# END REPLAY
~~~

## 16. Remaining faithful quantifier and verification scope

Theorem 10.1 gives a strictly positive margin on the entire nonzero singular face. The joint condition (11.2) at $r=1$ also gives strict positivity for $0<1/\kappa(M)\le\mu(R)/18$. The Gibbs cube-floor condition holds there. For a selected finite-band bound, $\mu(R)<1/32$ and $R\le256$ give $(\mu(R)/18)^3<576^{-3}<[2(1+256^3)]^{-1}$. For the analytic bound, $(\mu(R)/18)^3=(27R^3)^{-3}\le[2(1+R^3)]^{-1}$. A negative global minimum or an off-scalar faithful zero would require $\mathcal P(\rho)<0$, $\kappa>R+\eta_R$ and $1/\kappa>\mu(R)/18$. It would also have to lie outside the symmetry sector of Theorem 14.1 and the other proved sectors, including the spectator-occupation block, two-level and repeated-middle results. Both unrestricted nonnegativity over every faithful complex $X$ and global uniqueness of faithful equality at $R>1$ remain open in this analysis.

**Proposition 16.1 (necessary conditions at a negative minimum).** If the unrestricted inequality fails at fixed $R>1$, continuity on the compact density slice and Theorem 10.1 put a global negative minimum in the faithful interior. Freeze any orthonormal spectral frame there. Put $(r_c,r_s)=(R,1)$ and use the weights $w_{ik}^j$ of Proposition 2.2. For $p_i=x_i^3$ define

$$
\begin{aligned}
A_{ik}&=\sum_j \gamma_{r_j}r_j^2 w^j_{ik}p_i^{2/3}p_k^{1/3},
&B_{ik}&=\sum_j \gamma_{r_j}r_j w^j_{ik}p_i^{1/3}p_k^{2/3},\\
H&=\sum_j \gamma_{r_j}(r_j^3J_jJ_j^\dagger+J_j^\dagger J_j)+\alpha(R)\log D,
&h_i&=\langle v_i,Hv_i\rangle .
\end{aligned}
$$

The value at fixed frame is $\sum_i h_i p_i-\sum_{i,k}(A_{ik}+B_{ik})-\alpha(R)\sum_i p_i\log p_i$. The simplex first derivative, with the multiplier found by averaging the gradient against $p_i$, gives

$$
h_i-\alpha(R)\log p_i-\frac{\sum_k(2A_{ik}+B_{ik}+A_{ki}+2B_{ki})}{3p_i}=\delta(\rho).
$$

The second derivative along $p_i+t p_i z_i$ gives, for every real $z_i$ with $\sum_i p_i z_i=0$,

$$
\frac29\sum_{i,k}(A_{ik}+B_{ik})(z_i-z_k)^2
\ge\alpha(R)\sum_i p_i z_i^2 .
\tag{16.1}
$$

Testing a centered indicator of a proper nonempty set $I$ gives the lower bound $(9/2)\alpha(R)p(I)(1-p(I))$ for the sum of $A_{ik}+B_{ik}$ over both crossing directions. For angle variations, write $k_L=\gamma_{r_j}r_j^2$ for $L=J_j$ and $k_L=\gamma_{r_j}r_j$ for $L=J_j^\dagger$. Differentiating the trace along unitary conjugation gives

$$
[\rho,H]=\sum_L k_L\bigl([\rho^{2/3},L\rho^{1/3}L^\dagger]
                +[\rho^{1/3},L^\dagger\rho^{2/3}L]\bigr).
\tag{16.2}
$$

The spectral entropy is constant in that variation. These necessary conditions apply in the same physical complex frame, including repeated roots. If global nonnegativity is established, they also apply at any off-scalar faithful zero because it would be a global minimum. [Stationarity calculations][faithful-interior-proof] · [Independent review][faithful-interior-review]

At the separate endpoint $R=1$, Wu’s tracial power-two inequality at $1/2$ and the scalar Cauchy–Schwarz comparison $(u^{3/2}-v^{3/2})^2\le(9/8)(u-v)^2(u+v)$ applied to (13.2) give the cubic inequality on the same power state. This comparison is strict on a pair of distinct roots with nonzero jump weight. If no such pair occurs, the power state commutes with both jumps and their adjoints. These generate $M_4(\mathbb C)$ in the CAR representation, so the state is scalar. This also covers nonzero positive semidefinite inputs with the continuous convention. For every proved sector, a larger admissible cap gives the inequality by decreasing the coefficient of the nonnegative relative entropy. [Wu v1][faithful-interior-wu] · [Tracial endpoint check][faithful-interior-review]

Wu v1 supplies the literature-attested physical formulas and one-mode bound. The faithful-interior results are repository-derived ordinary mathematics. The Codex proof uses the earlier singular-face and slab bounds of §§7–12, the cold-marginal split and signed Gibbs coefficient, and adapts the equal-cap resolvent and finite-translation arguments to $(R,1)$. The approved proof has SHA-256 `2d8e2413b78a5c518de8adc637ad60cb816a7476d32c128375527ffb6df24688`. The independent Codex review via sshx on 2026-11-28, attempt 1, returned approve with no invalid step. It checked the normalization, strictness and remaining quantifiers, reproduced the four enclosures by two methods, and reused the pinned singular-face receipt. [Approved proof][faithful-interior-proof] · [Independent review][faithful-interior-review] · [Earlier translation resolvent][faithful-interior-resolvent] · [Earlier scaled witness][faithful-interior-scaled]

The current Lean Blueprint records the formerly draft connector cited in §§5 and 9 as machine-checked. Under `D5/S3/Quantum/Semigroups`, `WuTwoTemperatureCubicPhysicalBridge.mode_energy_eq_operator` and `energy_eq_operator` cover the directed energy at positive ratios. `WuTwoTemperatureCubicDeficit.entropy_eq_operator` and `deficit_eq_operator` identify the entropy and full physical deficit. `WuTwoTemperatureCubicDeficit.near_rank_two_operator_deficit` still takes `hbase`, the strict tracial rank-two baseline in the same frame. The equal-cap `WuCubicOperatorBridge.operator_trace_modular_identity` is a separate existing identity. `WuOneModeCubic.one_mode_bound` supplies the nonnegative one-mode premise, and `D5/S3/Quantum/Lieb/LiebConcavity.liebTrace_jointlyConcaveOn_pdSet` supplies positive-definite joint trace concavity. The projective bound and strict equality, the enlargement and beyond-threshold family, the parity-odd comparison, the counterexamples, and the stationary tests have the ordinary proofs and arithmetic evidence recorded in this appendix. The singular margin and full-rank slab likewise have the ordinary proofs and replay of §§7–12.

[faithful-interior-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[faithful-interior-proof]: wu-tracial-full-rank-interior.txt
[faithful-interior-review]: consensus-rnd/sshx/wu-tracial-faithful-interior-audit-01a1da1d-20261128/attempt-1/result.json
[faithful-interior-hessian]: wu-cubic-unequal-near-diagonal/proof.txt
[faithful-interior-gibbs]: wu-cubic-unequal-near-diagonal/full-temperature-decisive-result.txt
[faithful-interior-block]: wu-classical-spectator-lifting/proof.txt
[faithful-interior-resolvent]: wu-cubic-positive-translation/proof.txt
[faithful-interior-scaled]: wu-cubic-scaled-translation-20261127/proof.txt

## 追加锚（本行以下为增补区）

## 17. Failure of pair compensation and the sequential entropy bound

Keep the physical two-mode setting of §13 at $s=3$, $(t_c,t_s)=(R,1)$ and actual cap $\beta=3\log R$, with $1<R<\infty$. Write $\alpha=\alpha(R)$, $E_s=E_1(J_s,\rho)$, $H_s=D_{\rm rel}(\rho\Vert F)$ and $S=\sum_{W=U,V}\sum_{i,k}b^W_{ik}$. Equations (13.3)–(13.6) give

$$
\delta(\rho)=d_c(\tau)+B_c(\rho)+E_s-\alpha H_s,\qquad
\mathcal P(\rho)=d_c(\tau)+B_c(\rho)+E_s-\alpha S.
\tag{17.1}
$$

**Proposition 17.1 (exact faithful witness at $R=16$).** There is a physical faithful state with four distinct embedded roots and $\tau=d_{16}$ for which

$$
E_s<\alpha H_s<E_s+B_c<\alpha S.
\tag{17.2}
$$

Thus the spectator energy alone falls short of the exact conditional entropy comparison. The cold Jensen gap closes that shortfall, while even the full cold contribution fails to offset the signed spectator pair sum in (13.3). In particular $\mathcal P(\rho)<0<\delta(\rho)$, which refutes universal domination of the net spectator pair shortfall by $d_c+B_c$. Domination of the negative pair terms alone would imply that net domination and fails as well.

**Proof.** In occupation order $00,01,10,11$, take the unnormalized embedded roots $x=(u,1,2u,h)$ with $u=2^{-14}$ and $h=1023/1024$. In this calculation set $p_i=x_i^3$ and $T=\sum_i p_i$. With $a=a_R$, $b=1-a$, put

$$
\begin{gathered}
m=\frac{aT-p_0-p_2}{p_3-p_0},\qquad c=\sqrt{1-m},\quad d=\sqrt m,\\
v_0=c|00\rangle+i d|11\rangle,\quad v_1=|01\rangle,\quad
v_2=|10\rangle,\quad v_3=i d|00\rangle+c|11\rangle,\qquad
\rho=\sum_i\frac{p_i}{T}|v_i\rangle\langle v_i|.
\end{gathered}
$$

Here $0<m<1$, and the off-diagonal entry $\rho_{00,11}=i\sqrt{m(1-m)}(p_3-p_0)/T$ disappears under the spectator trace. The cold zero occupation has mass $(p_0+p_2+m(p_3-p_0))/T=a=1/4097$. Hence $\tau=d_{16}$, $F=D$, and $E_R(e,\tau)=d_c(\tau)=0$. The corresponding positive definite observable is $X=G^{-1}(T\rho)^{1/3}G^{-1}$ and $\kappa(GXG)=16384$. The rotation uses the earlier construction with prescribed cold marginal. [Earlier cold-marginal construction][faithful-interior-gibbs]

With $\mu(16)=117014787476/2^{62}$ from §10, one has $u>\mu(16)/36$ and $9u>\mu(16)/2$, placing the witness outside both conditions of Theorem 11.1. The second-smallest root is $2u>16^{-3}/36$, outside the two-small-root condition of Theorem 4.1.

The squared entries of the physical cold jump $J_c=Z\otimes e$ have weights $1-m,m,m,1-m$ at the respective target–source pairs $(0,1),(3,1),(2,0),(2,3)$. Each of $U,V$ has the undirected weights $w_{ik}=1-m,1-m,m,m$ on the edges $\{0,2\},\{1,3\},\{0,1\},\{2,3\}$, respectively. By (13.2), $B_c=E_R(J_c,\rho)$ is the cold cell sum on these unnormalized roots divided by $T$. Counting both directions of each edge for each involution in (13.3) and (13.6) gives

$$
\begin{aligned}
E_s&=\frac9{8T}\sum_{\{i,k\}}w_{ik}(x_i-x_k)^2(x_i+x_k),\\
S&=\frac1{2T}\sum_{\{i,k\}}w_{ik}(p_i-p_k)\log(p_i/p_k),\\
H_s&=\sum_i(p_i/T)\log(p_i/T)-a\log(a/2)-b\log(b/2).
\end{aligned}
$$

The strict, trace-normalized enclosures below use rational endpoints. For the logarithms, reduce the argument by a power of two and sum the first 24 terms of $2\operatorname{atanh}w$ with $w=(z-1)/(z+1)$ for the reduced argument $z$. The absolute tail is bounded by $2|w|^{49}/[49(1-w^2)]$. The independent replay evaluates the physical matrices directly and reproduces the intervals.

| Quantity | Strict interval in units of $10^{-7}$ |
| --- | ---: |
| $E_s$ | $(5510,5511)$ |
| $B_c$ | $(10607,10608)$ |
| $\alpha H_s$ | $(5749,5750)$ |
| $\alpha S$ | $(17343,17344)$ |
| $\mathcal P(\rho)$ | $(-1226,-1225)$ |
| $\delta(\rho)$ | $(10368,10369)$ |

The strict signs and simple spectrum persist in an open neighborhood among faithful complex densities and in a relatively open neighborhood on the cold Gibbs slice. Adding a sufficiently small nonzero real multiple of $U$ keeps that marginal and breaks total-parity symmetry.

For any fixed finite $R>1$, the same frame construction with $h=(1+R^{-1})/2$ and $u\downarrow0$ gives $m\to a_R(1+h^3)/h^3\in(0,1)$. The edge $\{0,1\}$ contributes $3m(1-u^3)\log(1/u)/(2T)$ to $S$, so $\mathcal P(\rho)\to-\infty$ while both energies and $H_s$ stay bounded. Theorem 10.1 and continuity give $\delta(\rho)>0$ for sufficiently small $u$ in this family.

**Proposition 17.2 (sequential pinching identity).** For a single Hermitian unitary $W$ and density $\sigma$ put $A=P_W\sigma$, $K=\sigma-A$ and

$$
\Phi_{A,K}(t)=\operatorname{Tr}(K-tA)_+ + \operatorname{Tr}(-K-tA)_+,\qquad 0\le t\le1,
$$

where $L_+$ is the positive part of a Hermitian matrix $L$. Set $(A_1,K_1)=(P_U\rho,\rho-P_U\rho)$, $(A_2,K_2)=(F,P_U\rho-F)$ and $\Phi=\Phi_{A_1,K_1}+\Phi_{A_2,K_2}$. Then

$$
H_s=\int_0^1\frac{\Phi(t)}{1-t^2}\,dt .
\tag{17.3}
$$

The reversed pinching order gives the same entropy.

**Proof.** First let $\sigma$ be faithful. With $h(v)=\operatorname{Tr}[(A+vK)\log(A+vK)]$, one has $D_{\rm rel}(\sigma\Vert A)=h(1)-h(0)$ and $S_W(\sigma)=4h'(1)$ as in §13. In the resolvent formula for $h''(v)$, $C_z=(A+zI)^{-1/2}K(A+zI)^{-1/2}$ is conjugate to $-C_z$ by $W$ and has spectrum in $[-1,1]$ since $A\pm K\ge0$. Expanding $(I+vC_z)^{-2}$ for $0\le v<1$ and integrating twice gives

$$
h(v)-h(0)=\sum_{n\ge1}\frac{v^{2n}}{2n}J_{2n},
\qquad J_{2n}=\int_0^\infty\operatorname{Tr}C_z^{2n}\,dz .
$$

Indeed the odd powers of $C_z$ have zero trace and the even terms of $h''$ have coefficients $(2n-1)v^{2n-2}$. The series and its first derivative extend to $v=1$ by monotone convergence and continuity on the faithful segment. For $0<t<1$, congruence identifies the eigenvalue count of $\pm C_z$ above $t$ with the positive inertia of $\pm K-tA-tzI$. Integrating the two counts over $z\ge0$ yields $\Phi_{A,K}(t)/t$, since a positive eigenvalue $\lambda$ of $\pm K-tA$ contributes for $0\le z<\lambda/t$. The layer-cake formula therefore gives

$$
J_{2n}=2n\int_0^1t^{2n-2}\Phi_{A,K}(t)\,dt .
$$

Summing the two nonnegative series for $h(1)-h(0)$ and $h'(1)/2$ gives

$$
D_{\rm rel}(\sigma\Vert A)=\int_0^1\frac{\Phi_{A,K}(t)}{1-t^2}\,dt,\qquad
\frac{S_W(\sigma)}8=\int_0^1\frac{\Phi_{A,K}(t)}{(1-t^2)^2}\,dt .
\tag{17.4}
$$

The equality in (13.5) applies the first identity to $\rho$ with $U$ and then to $P_U\rho$ with $V$, since $P_VP_U\rho=F$. This proves (17.3) and also works in reverse order. The first identity of (17.4) and (17.3) extend to singular densities by faithful approximation. Since $\sigma\le2A$, the pinching entropy is still the difference of the continuous trace entropies of $\sigma$ and $A$, and the chord bound below supplies integral domination.

For faithful $\rho$, the excess of the pair surrogate over the exact entropy has the decomposition

$$
S-H_s
=\sum_{W=U,V}\int_0^1
\frac{t^2\Phi_{P_W\rho,\,\rho-P_W\rho}(t)}{(1-t^2)^2}\,dt
+D_{\rm rel}(\rho\Vert P_V\rho)-D_{\rm rel}(P_U\rho\Vert F).
\tag{17.5}
$$

This follows by summing the one-step differences from (17.4) on the original state and using (13.5). The final difference is nonnegative by data processing under $P_U$.

**Proposition 17.3 (uniform finite upper bound).** For $0=t_0<\cdots<t_N=q<1$ let $\ell=\max_j(t_{j+1}-t_j)$ and define

$$
U_q=\sum_{j=0}^{N-1}\Phi(t_j)
       [\operatorname{atanh}t_{j+1}-\operatorname{atanh}t_j]
       +\frac{\Phi(q)}{1-q}\log\frac2{1+q}.
$$

For every complex trace-one density,

$$
0\le U_q-H_s\le4\ell\operatorname{atanh}q+2\log\frac2{1+q}.
\tag{17.6}
$$

**Proof.** The variational formula $\operatorname{Tr}L_+=\max_{0\le Q\le I}\operatorname{Tr}(QL)$ makes each positive-part trace convex and nonincreasing in $t$ because $A\ge0$. As $\Phi_{A,K}(0)=\|K\|_1$ and $\Phi_{A,K}(1)=0$, the chord gives $0\le\Phi_{A,K}(t)\le(1-t)\|K\|_1$. After division by $1-t^2$ this provides the domination used in (17.4). On $[0,q]$ monotonicity gives the left-endpoint sum. On $[q,1]$ the chord from $(q,\Phi(q))$ to $(1,0)$ gives the logarithmic tail term. Each positive-part trace is $1$-Lipschitz by the same variational formula and $\operatorname{Tr}A=1$, so the error on $[0,q]$ is at most $4\ell\operatorname{atanh}q$. Each $K_j$ is half the difference of two densities and has trace norm at most one. The chord slope $\Phi(q)/(1-q)$ is therefore at most two, which bounds the tail excess by $2\log[2/(1+q)]$. In particular the error tends to zero uniformly as $q\uparrow1$ with $\ell\operatorname{atanh}q\to0$.

For the witness of Proposition 17.1, the grid $(0,1/16,1/8,1/4,1/2)$ gives $460<10^5U_q<461$ and $116<10^5\alpha U_q<117$. Each matrix $\pm K_j-tA_j$ splits into Hermitian blocks on $(00,11)$ and $(01,10)$. The replay encloses the roots of their quadratic characteristic polynomials by rational integer-square-root bounds and uses the logarithm enclosures above for the weights. Since $10^5(E_s+B_c)>161$, the finite test $d_c+B_c+E_s\ge\alpha U_q$ certifies $\delta(\rho)>44/10^5$, with a strict margin that persists in a neighborhood. At each fixed $R$, (17.6) guarantees such a finite certificate at every state with $\delta(\rho)>0$.

For Wu v1 (3.54)–(3.55), (17.3) makes the unrestricted faithful comparison with a tracial spectator equivalent to

$$
\alpha\int_0^1\frac{\Phi(t)}{1-t^2}\,dt\le d_c(\tau)+B_c(\rho)+E_s .
$$

This all-state comparison and global uniqueness of faithful equality at $R>1$ remain open in this analysis. The fermionic swap of §13 transfers the results to either placement of the tracial mode. [Wu v1, (3.54)–(3.55)][wu]

The witness and pinching estimates are ordinary mathematical results. The proof and marked exact replay are recorded in the research artifact `wu-faithful-cold-jensen-compensation.txt` (SHA-256 `3e28a08c8a9c1d6d06ec377abb29e2e69e501b9e3ebd61a59a321fbef841ca44`). The independent Codex review via sshx on 2026-11-28 approved the proof with no corrections and reproduced the strict intervals and finite grid certificate from the physical occupation matrices. Its verdict is recorded in `consensus-rnd/sshx/wu-faithful-cold-jensen-audit-01a1da1d-20261128/attempt-1/result.json`.

## 追加锚（本行以下为增补区）

## 18. Full-frame lower-tail bounds for a tracial spectator

Section 17 identified a failure of the pair bound and gave an exact representation of the spectator entropy. Sections 18–21 extend the proved regions of §§13–17 using the physical jump weights and the exact spectral entropy. The lower-tail bounds supply strict margins. Physical localization and a uniform Gibbs-neighborhood comparison give the whole-family cold theorem in §21.

Use the negative-sign two-mode CAR representation in occupation order $00,01,10,11$. Put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_c=Z\otimes e$, $J_s=e\otimes I$, $P_0=J_cJ_c^\dagger$ and $P_1=J_c^\dagger J_c$. At the ratios $(t_c,t_s)=(R,1)$ with $1<R<\infty$, the density is $D=(I/2)\otimes d_R$, where $d_R=\operatorname{diag}(1,R^3)/(1+R^3)$. The cap is $\beta=3\log R$ and the coefficient is $\alpha=\eta/(3\log R)$, where $\eta=9(R^2-1)/(4(R^2+R+1))$. Write $G_D=D^{1/6}$, $M=G_D XG_D$, $T=\operatorname{Tr}M^3$ and $\mathcal L=\mathcal L_c+\mathcal L_s$, where for the mode at ratio $r$ with jump $J$,

$$
K_J(X)=\tfrac12\{J^\dagger J,X\}-J^\dagger XJ,\qquad
\mathcal L_j=\frac{2K_J+2r^3K_{J^\dagger}}{1+r^3}.
$$

All traces are ordinary. The physical deficit from (13.1) is

$$
\Delta_R(X)=\tfrac98\operatorname{Tr}(M^2G_D\mathcal L(X)G_D)
-\alpha\bigl[\operatorname{Tr}(M^3\log M^3)-T\log T-\operatorname{Tr}(M^3\log D)\bigr].
\tag{18.1}
$$

We use natural logarithms and $0\log 0=0$. The deficit is homogeneous of degree three in $X$. The fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ transfers the conclusions to either placement of the tracial mode. [Wu v1, (3.54)–(3.55)][wu]

**Theorem 18.1 (strict lower-tail margins).** Let $X$ be a nonzero complex positive semidefinite observable and let $h(u,y,x,1)$ be the ordered spectrum of $M$, with $h>0$ and $0\le u\le y\le x\le1$. Then $\Delta_R(X)>0$ throughout

$$
4\le R\le8,\quad u\le\frac1{4R},
\qquad\text{or}\qquad
8\le R<\infty,\quad u\le\frac1{2R}.
$$

The bounds are uniform over all intermediate roots and all complex orthonormal eigenframes, including ties. On the band $2^{k-1}\le R\le2^k$ for $k=3,\ldots,8$ one has $\Delta_R(X)>h^3/(100\cdot2^{3k})$, with the cutoff $1/(4R)$ for $k=3$ and $1/(2R)$ for $k\ge4$. For $R\ge256$ and $u\le1/(2R)$ one has $\Delta_R(X)>h^3/(100R^3)$.

**Proof.** Scale to $h=1$, so $\Delta=\Delta_R(X)/h^3$ denotes the deficit in the normalized calculation. Define

$$
\begin{gathered}
\gamma=\frac9{4(1+R^3)},\quad U=\gamma R^2,\quad V=\gamma R,\quad K=U+V,\quad
c_0=\gamma-\alpha\log(1+R^{-3}),\\
q=\gamma(R^3-1)-\eta,\qquad d=K-q,\qquad
f=\operatorname{Tr}(M^3\log M^3)-T\log(T/2).
\end{gathered}
$$

Here $M$ and $T$ in the normalized calculation have top root and cubic mass after scaling. If $w_{ik}=|\langle v_i,J_c v_k\rangle|^2$ for normalized roots $\lambda_i$, the mode cell is $\gamma(R\lambda_i-\lambda_k)^2(R\lambda_i+\lambda_k)w_{ik}$. Its row is the target. The pure terms sum to $\gamma[T+(R^3-1)p]$, where $p=\operatorname{Tr}(P_0M^3)$. The Gibbs field gives the other parts of $q$ and $c_0$, hence

$$
\Delta=E_s+c_0T+qp-\alpha f
-\sum_{i,k}(U\lambda_i^2\lambda_k+V\lambda_i\lambda_k^2)w_{ik}.
\tag{18.2}
$$

Here $E_s$ is the sum of the $r=1$ cells for $J_s$. The identities $K=9R/[4(R^2-R+1)]$ and $d/K=2(2R+1)/[(R+1)(R^2+R+1)]$ give $0\le q\le K$ for $R\ge1$ and $q\ge U$ for $R\ge4$.

Let $A=M^{3/2}$ and $(j,b,a,1)=(u^{3/2},y^{3/2},x^{3/2},1)$. The spectator twirl is $\mathbb E(A)=I\otimes(\operatorname{Tr}_s A)/2$. Cauchy–Schwarz in the integral of $(3/2)\sqrt z$ gives $(r^{3/2}-s^{3/2})^2\le(9/8)(r-s)^2(r+s)$ for $r,s\ge0$. The quadratic form of the spectator generator dominates the squared Hilbert–Schmidt distance to the twirl, since the spectator Pauli degrees are $0,1,1,2$. Thus $E_s\ge G=\|A-\mathbb E(A)\|_2^2$. Let $P$ project onto the two high root lines, choosing either eligible line within a tied eigenspace. Write $(1\pm(1-\epsilon))/2$ for the eigenvalues of $(\operatorname{Tr}_s P)/2$, with $0\le\epsilon\le1$, and $\nu\ge\mu$ for those of $(\operatorname{Tr}_s A)/2$. Define $g=a-b$, $N=1+a-b-j$ and $G_0=((1-a)^2+(b-j)^2)/2$. The largest overlap of $P$ with a rank-two product projection $I\otimes |v\rangle\langle v|$ is $2-\epsilon$. The missing high mass costs at least $a$ per unit and the added low mass brings at most $b$, so $2\nu\le1+a-g\epsilon$. Together with $2(\nu+\mu)=1+a+b+j$, this gives $0\le2(\nu-\mu)\le N-2g\epsilon$. Substituting in $G=T-2(\nu^2+\mu^2)$ gives

$$
G_0+g\epsilon(N-g\epsilon)\le G\le G_0+N^2/4,\qquad
4\nu\mu=(1+a)(b+j)+G-G_0 .
\tag{18.3}
$$

The binary divergence from the fair coin, at pair masses $r^2,s^2$, is at most $(r-s)^2$ in unnormalized units. With bias $v=|r^2-s^2|/(r^2+s^2)$ this follows by integrating $\operatorname{atanh}v\le v/\sqrt{1-v^2}$. The entropy chain rule for the two spectral pairs gives $f\le2G_0$. With $H=1+a^2$, the exact split gives

$$
-\alpha f=-\alpha f_H+\alpha\sum_{\lambda\in\{y,u\}}\lambda^3\log\frac{H}{2\lambda^3}
+\alpha T\log(T/H),\qquad
f_H=a^2\log a^2-H\log(H/2)\le(1-a)^2 .
\tag{18.4}
$$

The sum counts both low lines, even when they have the same root.

For the cold occupation budget put $\tau=\operatorname{Tr}(PP_0)$. If $\ell,m$ are the excited occupations of the $y,u$ lines, respectively, then $\tau=\ell+m$ since $\operatorname{Tr}P_1=2$. Set

$$
\begin{gathered}
L=Kx^3/2,\quad B=x(1-x)[Ux+V(1+x)],\quad
B_\lambda=\lambda(U+V\lambda),\quad
F_\lambda=U\lambda^2+V\lambda-q\lambda^3\ge0,\\
\kappa=\min\{gN-2L,\ g(1-j)-L\},\qquad
B_0=
\begin{cases}
B,&\kappa\le0,\\
\min(B,B^2/\kappa),&\kappa>0 .
\end{cases}
\end{gathered}
$$

The $F_\lambda$ sign follows from $q\le K$ and $0\le\lambda\le1$. The high-to-high total weight $W_{HH}=\operatorname{Tr}(PJ_cPJ_c^\dagger)$ is at most $\tau$. Twirling $P$ gives the product contribution $\tau-\tau^2/2$. The mixed twirl terms have zero trace and the two cold diagonal blocks of $P-\mathbb E(P)$ contribute at most $(2\epsilon-\epsilon^2)/2$ by Cauchy–Schwarz. Thus $W_{HH}\le\tau-\tau^2/2+(2\epsilon-\epsilon^2)/2$. The high-to-high coefficients compared with $K$ times the target cube add $B$ in the cell from $1$ to $x$ and subtract $(1-x)[U+V(1+x)]\ge B$ in the reverse cell. Restricting the high rows to high columns leaves out at least $x^3(\tau-W_{HH})$ in the cube-weighted row budget. The resulting high contribution, including its occupation field, is at least $L[\tau^2-(2\epsilon-\epsilon^2)]-d\tau-B|w_{x,1}-w_{1,x}|$.

The directed weight difference is at most $\min(\tau,2\sqrt{\tau\epsilon})$. For the second estimate take the maximizing product projection $\Pi=I\otimes |v\rangle\langle v|$ and choose an overall phase of $J_c$ so $\langle v,ev\rangle$ with that phase is real. Then $\Pi(J_c-J_c^\dagger)\Pi=0$ and $\|J_c-J_c^\dagger\|=1$. Its matrix element between high lines is bounded by the sum of their leakage amplitudes, at most $\sqrt{2\epsilon}$. The corresponding element of $J_c+J_c^\dagger$ is bounded by $\sqrt{2\tau}$. Their conjugate product has real part equal to the directed difference.

A low target at $\lambda$ and excited occupation $m_\lambda$ has ground row budget $1-m_\lambda$. Its total contribution including its occupation field is at least $-F_\lambda(1-m_\lambda)$, since each source root is at most one. This uses every low-target cell once. A low source into high targets has coefficient at most $B_\lambda$ and total weight $\|PJ_c v_\lambda\|^2\le\tau m_\lambda$ from $J_c=P_0J_cP_1$. Using (18.3) to absorb $L(2\epsilon-\epsilon^2)$ gives the bound before minimization

$$
\begin{aligned}
\Delta\ge{}&c_0T+G_0-\alpha f-F_y-F_u
+L\tau^2-d\tau+\kappa\epsilon
-B\min(\tau,2\sqrt{\tau\epsilon})\\
&+F_y\ell+F_um-\tau(B_y\ell+B_um),\qquad \tau=\ell+m .
\end{aligned}
\tag{18.5}
$$

Indeed the ratio of $g\epsilon(N-g\epsilon)-L(2\epsilon-\epsilon^2)$ to $\epsilon$ is affine with endpoint minimum $\kappa$. The $\epsilon$ terms in (18.5) are bounded below by $\min(0,\kappa)-B_0\tau$, by completing the square when $\kappa>0$. The remaining polynomial in $(\ell,m)$ is

$$
L(\ell+m)^2-(d+B_0)(\ell+m)+F_y\ell+F_um-(\ell+m)(B_y\ell+B_um).
\tag{18.6}
$$

Minimize it over $[0,1]^2$.

Two other scalar bounds are used on the finite bands. Schatten Hölder and Jensen for the compressed cold blocks give the respective mixed-overlap bounds $p^{2/3}(T-p)^{1/3}$ and $p^{1/3}(T-p)^{2/3}$. The exponents in Jensen are $3/2$ for the compression of $M^2$ and $3$ for that of $M$. With $v=(p/T)^{1/3}$ and $q\ge U$, the cold part of (18.2) is at least $c_0T-TUv^2(1-v)-TV$, so

$$
\Delta\ge G+(c_0-4U/27-V)T-\alpha f .
\tag{18.7}
$$

The square-root estimate uses

$$
\begin{gathered}
c_2=2/(1+R^3)-\alpha\log(1+R^{-3}),\quad
q_2=2-4/(1+R^3)-\eta,\quad K_2=4R^{3/2}/(1+R^3),\\
k_*=c_2-(K_2-q_2)^2/(4K_2),\quad
k_H=c_2+\tfrac12(q_2-\sqrt{q_2^2+K_2^2}),\quad
W=(K_2+q_2^2/K_2)/4,\quad s_0=1+k_H-k_* .
\end{gathered}
$$

The integral Cauchy–Schwarz bound at $(R\lambda_i,\lambda_k)$ gives the quadratic lower bound $c_2\operatorname{Tr}A^2+q_2\operatorname{Tr}(P_0 A^2)-K_2\operatorname{Tr}(AJ_cAJ_c^\dagger)$ for the cold energy with its Gibbs field. This form splits under the twirl. For the twirl remainder, Cauchy–Schwarz bounds its jump overlap by the product of its two cold column norms. The least eigenvalue of the resulting two-variable form is $k_H$. On the twirled part, let $z$ be the $Z$ expectation of the top eigenline of $(\operatorname{Tr}_s A)/2$. Half the quadratic form there is

$$
c_2(\nu^2+\mu^2)+\tfrac{q_2}{2}[\nu^2+\mu^2+(\nu^2-\mu^2)z]
-\tfrac{K_2}{4}[(\nu+\mu)^2-(\nu-\mu)^2z^2].
$$

Complete the square in $(\nu-\mu)z$ to bound the form below by $k_*\|\mathbb E(A)\|_2^2-4W\nu\mu$. Substitution of (18.3), with $E_s\ge G$, gives

$$
\Delta\ge k_*T+s_0G_0-W(1+a)(b+j)+\min(0,s_0-W)N^2/4-\alpha f .
\tag{18.8}
$$

For the analytic continuation of the tail let $R\ge256$ and suppose $\Delta\le1/(100R^3)$ and $u\le1/(2R)$. The coefficients satisfy $\alpha\le9/64$, $K\le1/112$, $d\le6K/R^2$, $\eta\ge (9/4)(1-2/R)$, $c_0R^3\ge21/10$ and $4U/27+V\le K/6$. Equations (18.3) and (18.7) yield $(1-2\alpha)G\le KT/6+1/(100R^3)$. Using $T\le4$ gives $G<1/112$, hence $1-a,b-j<1/7$. Since $j<1/8192$, this gives $T<3$. Applying the same bound again gives $G<1/128$, $a\ge7/8$, $b<1/7$ and $y\le9/32$. Now $g\ge41/56$, $\kappa\ge1/2$, $L-B_y\ge K/10$ and $B_0\le3K^2(1-a)^2$. Dropping $F_y\ell+F_um$ and completing (18.6) costs at most $180K/R^4+45K^3(1-a)^4$. The first loss is below $1/(100R^3)$ and the second is absorbed by $(1/2-\alpha)(1-a)^2$ from (18.4).

Put $z=Ry$, $w=Ru$ and $C=(21/10)(113/64)-1/100$. Since $H\ge113/64$, the low logarithmic contributions of (18.4) are nonnegative. Keep them, and use $T\ge H$, $RU,R^2V\le9/4$. The resulting lower bound on $R^3\Delta$ is

$$
C+\tfrac12(z^{3/2}-w^{3/2})^2+
\alpha[z^3\log(H/(2y^3))+w^3\log(H/(2u^3))]
-\tfrac94(z^2+z+w^2+w).
$$

For $z\ge6$ and $w\le1/2$, the variance term is at least $(7/16)z^3\ge(9/4)(z^2+z)$ and $C-27/16>1/100$. On the closed region $0\le w\le\min(z,1/2)$, $0\le z\le6$, the lower bound is at least

$$
C+\tfrac12(z^{3/2}-w^{3/2})^2+
[\eta_0-\tfrac9{64}\log\max(1,128z^3/113)]z^3+\eta_0w^3
-\tfrac94(z^2+z+w^2+w),\qquad
\eta_0=\tfrac94(1-2/256).
\tag{18.9}
$$

Here $\alpha\log(H/(2u^3))=\eta-\alpha\log(2w^3/H)$ when $w>0$, and $\log(2w^3/H)\le0$ there. The weighted terms at zero are continuous. The compact certificate below puts (18.9) strictly above $1/100$, which proves the tail by contradiction.

**Exact replay for Theorem 18.1.** In a finite band the dyadic box starts with $(R^{-1},x,y,Ru)$ in $[2^{-k},2^{1-k}]\times[0,1]^2\times[0,v_{\max}]$, with $v_{\max}=1/4$ for $k=3$ and $1/2$ for $k=4,\ldots,8$. Outward clipping preserves $0\le u\le y\le x\le1$. The checker takes the maximum of the lower enclosures from (18.5)–(18.8), using $G\ge G_0$ in (18.7). Each of the five nonconstant monomials in (18.6) is nonnegative on the square, so one can round their coefficients down independently. Its minimum occurs on an edge or at a positive definite interior critical point, since an interior minimum with singular Hessian extends to an edge. The entropy upper enclosure uses lower root endpoints, since its partial derivative in a variable cube $p$ is $\log(2p/T)\le0$. Logarithms use binary scaling and 22 terms of the atanh series, with normalized tail at most $2(1/3)^{45}/[45(1-1/9)]<2^{-62}$. Tiny masses in $[0,2^{-62}]$ use the enclosure $[-64\cdot2^{-62},0]$ for $p\log p$. The square roots use integer square roots. Closed midpoint subdivision and strict box acceptance verify each entire region.

| Case | Accepted boxes | Discarded boxes | Maximum accepted depth | Minimum accepted lower numerator at scale $2^{62}$ |
| --- | ---: | ---: | ---: | ---: |
| 3 | 282844 | 0 | 30 | 90078935141359 |
| 4 | 89275 | 0 | 29 | 11276366246081 |
| 5 | 29281 | 0 | 30 | 1413319619433 |
| 6 | 15664 | 0 | 32 | 176608562352 |
| 7 | 9791 | 0 | 34 | 22026360393 |
| 8 | 6600 | 0 | 36 | 2816132834 |
| Compact tail | 105 | 0 | 13 | 48476571008111214 |

The band numerators bound $\Delta$ and the compact-tail numerator bounds (18.9) on the scale of $R^3\Delta$. Replay from the research directory with the marked checker in the retained proof artifact.

```sh
awk '/^BEGIN EXACT REPLAY$/{copy=1; next} /^END EXACT REPLAY$/{exit} copy' wu-faithful-sequential-next.txt | python3 -Bu -
```

## 19. Localization in the physical observable

**Proposition 19.1 (sequential localization).** Take any sequence of finite $R\to\infty$ and nonzero complex positive semidefinite observables with $\Delta_R(X)\le0$ and $u\le R^{-1}$ in the normalized roots of Theorem 18.1. In the notation of §18,

$$
Ry\longrightarrow1,\quad Ru\longrightarrow1,\quad R^{3/2}(1-x)\longrightarrow0,\quad
R\tau\longrightarrow0,\quad R^3\epsilon\longrightarrow0 .
\tag{19.1}
$$

With $b_{\rm hi}^3=1/[2(1+R^{-3})]$ and $h=\|M\|_{\rm op}$ for the original embedded root, one has $\|(b_{\rm hi}/h)X-I\|_{\rm op}\to0$.

**Proof.** Equations (18.3) and (18.7), with $f\le2G$, $T\le4$, $\alpha\to0$, $K=O(R^{-1})$ and $c_0\ge0$ eventually, give $G=O(R^{-1})$. Thus $1-a=O(R^{-1/2})$ and $b=O(R^{-1/2})$ because $j\le R^{-3/2}$. In particular $\kappa$ is bounded below by a positive constant and $L-\max(B_y,B_u)\ge K/4$ eventually. Use the occupation estimate (18.5) **before minimization**. Drop $F_y\ell+F_um$ and complete the two squares with

$$
\kappa\epsilon-2B\sqrt{\tau\epsilon}\ge\tfrac12\kappa\epsilon-(2B^2/\kappa)\tau,\qquad
(K/4)\tau^2-c_\tau\tau\ge(K/8)\tau^2-2c_\tau^2/K,\quad c_\tau=d+2B^2/\kappa .
$$

Since $d=O(R^{-3})$, $B=O(K(1-a))$ and $RK\to9/4$, the loss is $2c_\tau^2/K=O(R^{-5})$. Equation (18.4) and $q\ge0$ then give

$$
\begin{aligned}
\Delta\ge{}&c_0T+(1/2-\alpha)(1-a)^2+\tfrac12(b-j)^2
+\tfrac12\kappa\epsilon+(K/8)\tau^2-2c_\tau^2/K\\
&+\sum_{\lambda\in\{y,u\}}\left[\alpha\lambda^3\log(H/(2\lambda^3))-U\lambda^2-V\lambda\right].
\end{aligned}
\tag{19.2}
$$

With $z=Ry$ and $w=Ru\le1$, multiplying by $R^3$ bounds $z$ because the low logarithmic contributions are eventually nonnegative and the cubic growth of $(z^{3/2}-w^{3/2})^2/2$ dominates the quadratic reward. On bounded $z,w$, the scaled logarithms converge uniformly to $(9/4)(z^3+w^3)$ by continuity of $v^3\log v$ at zero and $\alpha\,3\log R\to9/4$. Also $c_0R^3\to9/4$, $T\to2$ and $RU,R^2V\to9/4$. Consequently the right side of the scaled (19.2) is, up to $o(1)$,

$$
\tfrac94[(z-1)^2(z+1)+(w-1)^2(w+1)]
+\tfrac12(z^{3/2}-w^{3/2})^2+(1/2-\alpha)R^3(1-a)^2
+\tfrac12\kappa R^3\epsilon+(KR/8)(R\tau)^2 .
$$

Each summand is nonnegative eventually. The hypothesis forces each to vanish in the limit, giving (19.1).

For the physical normalization put $S=P_1+R^{-1}P_0$. Then $D^{1/3}=b_{\rm hi}S$ and $(b_{\rm hi}/h)X=S^{-1/2}(M/h)S^{-1/2}$. Decompose $M/h=M_H+M_L$ into high and low spectral parts, with $xP\le M_H\le P$ and $u(I-P)\le M_L\le y(I-P)$. The projection compressions $P_0PP_0$ and $P_1(I-P)P_1$ have trace $\tau$, hence norm at most $\tau$. For the actual high part the excited diagonal error satisfies

$$
0\le P_1-P_1M_HP_1\le P_1(I-P)P_1+(1-x)P_1PP_1,\qquad
\|P_1-P_1M_HP_1\|_{\rm op}\le(1-x)+\tau .
\tag{19.3}
$$

The rescaled high ground and off-diagonal blocks have norms at most $R\tau$ and $\sqrt{R\tau}$. In the low part, the rescaled ground compression is squeezed between $Ru\,P_0(I-P)P_0$ and $Ry\,P_0(I-P)P_0$, and tends to $P_0$. The low excited and rescaled off-diagonal norms are bounded by $y$ and $\sqrt R\,y$. These estimates with (19.1) give the claimed convergence.

## 20. A uniform relative Gibbs neighborhood

**Theorem 20.1 (uniform transverse comparison).** Let $32\le R<\infty$ and let $X>0$ be a complex observable with $\|c^{-1}X-I\|_{\rm op}\le10^{-7}$ for some $c>0$. Put $t=R^{-1}$, use cold occupation order with the spectator inside each block, and let $\mathcal P_s$ be the spectator occupation pinching. For a Hermitian $Y$ define

$$
\mathcal W_t(Y)=t^3\|Y_{00}\|_2^2+t\|Y_{01}\|_2^2+\|Y_{11}\|_2^2.
$$

For $Y=X-\mathcal P_s X$ one has

$$
\Delta_R(X)\ge\Delta_R(\mathcal P_s X)+\tfrac9{10}c b_{\rm hi}^3\mathcal W_t(Y)\ge0 .
\tag{20.1}
$$

Equality in the physical inequality on this ball holds exactly when $X$ is a positive scalar.

**Proof.** By homogeneity take $c=1$. In the cold block order, $J_c=\left(\begin{smallmatrix}0&Z\\0&0\end{smallmatrix}\right)$, $J_s=\operatorname{diag}(e,e)$, $S=\operatorname{diag}(tI,I)$ and $D=b_{\rm hi}^3 S^3$. For this proof write $M_S=S^{1/2}XS^{1/2}$, $T_S=\operatorname{Tr}M_S^3$ and $p_S=\operatorname{Tr}(P_0M_S^3)$. The physical embedded root is $b_{\rm hi}M_S$. Expanding (18.2) at this scale, with $E_s^S$ the spectator energy in $M_S$, gives

$$
F_t(X):=\Delta_R(X)/b_{\rm hi}^3
=E_s^S+c_0T_S+q p_S-U\operatorname{Tr}(M_S^2J_cM_SJ_c^\dagger)
-V\operatorname{Tr}(M_S^2J_c^\dagger M_SJ_c)
-\alpha\operatorname{Tr}(3M_S^3\log M_S)+\alpha T_S\log(T_S/2).
\tag{20.2}
$$

In the pinched observable let $M_0,M_1$ be its embedded cold roots on the two spectator fibers, $T_i=\operatorname{Tr}M_i^3$ and $m_i=T_i^{1/3}$. The cold terms split into the two qubit terms, since the cold jump's sign cancels on each fiber. Hölder bounds the spectator mixed traces $\operatorname{Tr}(M_0^2M_1)$ and $\operatorname{Tr}(M_0 M_1^2)$ by $m_0^2m_1$ and $m_0m_1^2$. Their negative signs give a lower bound by the tracial energy on $\operatorname{diag}(m_0,m_1)$. The entropy is exactly the two cold entropies at masses $T_i$ plus the tracial mass entropy

$$
H_{\rm mass}=T_0\log T_0+T_1\log T_1-(T_0+T_1)\log((T_0+T_1)/2).
$$

The one-mode bounds give $F_t(\mathcal P_s X)$ at least the sum of the two nonnegative cold deficits plus $(1/2-\alpha)H_{\rm mass}$. The cold equality is the Gibbs orientation with embedded root ratio $R$ as in Theorem 13.1, hence a scalar observable on each fiber. Since $\alpha\le1/4$ for $R\ge32$, equality requires $T_0=T_1$ and therefore the same scalar on both fibers.

For $\mathcal P_sY=0$ put $A_y=Y_{00}$, $B_y=Y_{01}$ and $C_y=Y_{11}$, all with zero spectator diagonal. The coefficient of $s^2$ in $F_t(I+sY)$ is

$$
\tfrac94\bigl[(1-2\alpha)(t^3\|A_y\|_2^2+\|C_y\|_2^2)
       +2a_R\|A_y+C_y\|_2^2+(1+t)t\|B_y\|_2^2\bigr],\qquad a_R=(1+R^3)^{-1}.
\tag{20.3}
$$

To compute it, write $W=S^{1/2}YS^{1/2}$. The quadratic energy is $\tfrac98\operatorname{Tr}[(SW+WS)S^{1/2}\mathcal L(Y)S^{1/2}]$. The tracial generator acts as the identity on these spectator off-diagonal entries. The cold generator contributes the pair $(2(1-a_R)(A_y+C_y),2a_R(C_y+A_y))$ on the cold diagonal, and acts as the identity across the cold blocks. This gives the energy expression in (20.3) with diagonal factor one and crossing factor $2(1+t)t$. The entropy coefficient per unordered pair of root levels $r,s$ is $3(r^2+rs+s^2)\log(r/s)/(r-s)$ times the squared entry of $W$. It follows from the divided difference of the derivative of $3z^3\log z$, subtracting the mass and Gibbs quadratic terms, whose cubic diagonal coefficients at the two entries are $2r+s$ and $2s+r$. The repeated limit is $9r$, yielding $(9/2)(t^3\|A_y\|_2^2+\|C_y\|_2^2)$ on the cold diagonals. At levels $t,1$ the coefficient multiplied by $\alpha$ is $(9/4)(1+t)$, and the entry of $W$ supplies the factor $t$. Thus (20.3) gives $D^2 F_t(I)[Y,Y]\ge(9/4)\mathcal W_t(Y)$ on the transverse subspace.

For any Hermitian $H_1$ with $\delta=\|H_1\|_{\rm op}\le1/16$ and any Hermitian $Y$, the needed estimate is

$$
|D^2 F_t(I+H_1)[Y,Y]-D^2F_t(I)[Y,Y]|
\le3{,}000{,}000\,\delta\,\mathcal W_t(Y).
\tag{20.4}
$$

In block products assign exponents $3/2,1/2,1/2,0$ to the blocks $00,01,10,11$. For each marked entry of $Y$, its operator norm times the corresponding power of $t$ is bounded by $\sqrt{\mathcal W_t(Y)}$. A closed trace of $n\ge3$ blocks gets a power of $t$ equal to the number of visits to the low block. This pays for two marked low diagonal blocks, which require at least three low visits, for a low diagonal block and a crossing, which require two, and for two crossings, which require one. A single mark also has its weight covered. The counts include repeated visits.

For $T_S,p_S$ and each of the two spectator jump traces there are at most eight three-block cycles, each with six ordered substitutions of two $Y$ factors. Bounding the trace of a two-dimensional block by twice its operator norm gives $96\delta\mathcal W_t(Y)$ for each cubic. With $X=\left(\begin{smallmatrix}A&B\\L&C\end{smallmatrix}\right)$ and $g_0=9/[4(1+t^3)]$, the weighted cold traces in (20.2) are

$$
\begin{aligned}
U\operatorname{Tr}(M_S^2J_cM_SJ_c^\dagger)
 &=g_0[t^3\operatorname{Tr}(A^2 ZCZ)+t^2\operatorname{Tr}(BLZCZ)],\\
V\operatorname{Tr}(M_S^2J_c^\dagger M_SJ_c)
 &=g_0[t^3\operatorname{Tr}(C^2 ZAZ)+t^4\operatorname{Tr}(LBZAZ)] .
\end{aligned}
$$

Each explicit power pays for any two marked factors and the four traces cost at most $108\delta\mathcal W_t(Y)$. Since $|c_0|,|q|\le3$, all cubic terms together cost at most $2{,}000\delta\mathcal W_t(Y)$.

For the high spectral logarithm let $f_3(z)=3z^3\log z$ with branch real on the positive axis. Use the circle $|z-1|=1/2$, which separates the two high and two low eigenvalues by $(1-\delta)S\le M_S\le(1+\delta)S$. In the integral of $f_3(z)\operatorname{Tr}(zI-M_S)^{-1}$ expand the resolvent about $S$, with $\|(zI-S)^{-1}\|\le3$. The Neumann series and its first two derivatives converge uniformly on this ball. The second derivative of the term with two insertions cancels in (20.4). For $n\ge3$ insertions, the resolvents are scalar on the cold blocks and there are at most $2^n$ closed cycles with $n(n-1)$ ordered substitutions. An entirely low cycle has its only pole at $t$ outside the circle. Using $|f_3|\le11$ and normalized circle length $1/2$ bounds the difference by

$$
33\mathcal W_t(Y)\sum_{n\ge3}n(n-1)6^n\delta^{n-2}
\le 33\cdot216\cdot28\,\delta\,\mathcal W_t(Y).
$$

Here $6\delta\le1/2$ and $\sum_{j\ge0}(j+3)(j+2)2^{-j}=28$. Multiplication by $\alpha\le1/4$ gives at most $49{,}896\delta\mathcal W_t(Y)$.

For the low spectral logarithm set $z=t\zeta$ with $|\zeta-1|=1/2$. Temporarily allow complex $H_1=X-I$ with $\|H_1\|_{\rm op}\le1/4$, so $B$ and $L$ may vary independently. The Schur determinant factors as

$$
\det(t\zeta I-M_S)=t^2\det G(\zeta)\det Q(\zeta),\qquad
G(\zeta)=t\zeta I-C,\quad Q(\zeta)=\zeta I-A-BG(\zeta)^{-1}L .
$$

On the disk $G^{-1}$ has norm at most two since $\|C-I\|+t|\zeta|\le1/4+3/64$. On the circle $\|A-I+BG^{-1}L\|\le3/8$, hence $\|Q^{-1}\|\le8$ and $\|Q'\|\le2$, using $Q'=I+tBG^{-2}L$. Deforming $H_1$ to zero preserves the two zeros inside the circle, counted with multiplicity. For a holomorphic function $h_0$ on the disk, the integral

$$
\Phi_{h_0}(H_1)=\frac1{2\pi i}\oint h_0(\zeta)\operatorname{Tr}(Q^{-1}Q')\,d\zeta
$$

sums $h_0$ over the rescaled low roots and is holomorphic in the entries of $H_1$. The logarithmic derivative of $\det G$ gives zero integral. The trace bound gives $|\Phi_{h_0}|\le16\max|h_0|$ on the circle. The scaled low term is exactly $t^3[-\eta\,\Phi_{\zeta^3}+\alpha\Phi_{f_3}]$ for Hermitian $H_1$ in the real ball, since $3\alpha\log t=-\eta$. The function in brackets has modulus at most $200$ on the complex ball by $|\eta|\le9/4$, $|\zeta^3|\le4$ and $|f_3|\le11$. For a center of norm at most $1/16$, three complex parameters of radius $1/16$ in operator-norm unit directions remain in the complex ball. Cauchy's formula bounds the mixed third derivative by $200\cdot16^3$. Integrating between $0$ and $H_1$ costs at most $819{,}200\,\delta\,t^3\|Y\|_{\rm op}^2\le819{,}200\,\delta\,\mathcal W_t(Y)$. The separated contours allow multiplicities within either cluster.

For the mass logarithm let $g_1(T_S)=T_S\log(T_S/2)$, with $1\le T_S\le4$ on the real ball by eigenvalue monotonicity. Its first three derivatives have absolute bounds $2,1,1$. The same cubic cycle count gives $|DT_S[Y]|\le192\sqrt{\mathcal W_t(Y)}$ and $|D^2T_S[Y,Y]|\le192\mathcal W_t(Y)$, using norm at most two for each unmarked block. With one unweighted direction $V_0$, the respective first and mixed second bounds are $192\|V_0\|_{\rm op}$ and $192\|V_0\|_{\rm op}\sqrt{\mathcal W_t(Y)}$, and the third bound is $96\|V_0\|_{\rm op}\mathcal W_t(Y)$. The chain rule and $\alpha\le1/4$ give $(192^3+3\cdot192^2+2\cdot96)/4=1{,}797{,}168$ as the coefficient after integration along $H_1$. With the cubic and two contour bounds this proves (20.4).

Pinching averages $X$ with conjugation by $\operatorname{diag}(Z,Z)$. This conjugation preserves $D$ and changes only the sign of $J_s$. Thus along $\mathcal P_sX+sY$ the first derivative vanishes at $s=0$. The segment stays in the radius $10^{-7}$ by contraction under pinching and convexity. By (20.3)–(20.4) the second derivative is at least $(9/4-3/10)\mathcal W_t(Y)$, so integration with weight $1-s$ gives $(39/40)\mathcal W_t(Y)$. Scaling back gives (20.1), with strict positivity for $Y\ne0$ and the scalar equality condition on the pinched fibers proved above.

## 21. The full physical inequality at sufficiently large finite ratios

**Theorem 21.1 (whole-family cold bound and equality).** There is a finite $R_*\ge32$ such that for every finite $R\ge R_*$ and every complex positive definite $X$ in the negative-sign two-mode system of §18 with ratios $(R,1)$, at the actual cap $\beta=3\log R$,

$$
\frac98\operatorname{Tr}\bigl(M^2D^{1/6}\mathcal L(X)D^{1/6}\bigr)
\ge
\frac{3(R^2-1)}{4(R^2+R+1)\log R}
\left[\operatorname{Tr}(M^3\log M^3)-T\log T-\operatorname{Tr}(M^3\log D)\right].
\tag{21.1}
$$

Equality holds exactly at $X=cI$ for $c>0$. The inequality extends continuously to $X\ge0$, with strictness for nonzero singular $X$. Either placement of the tracial mode is allowed.

**Proof.** On the closed sector $u\ge1/R$ of the faithful cone, Theorem 13.1 gives nonnegativity and equality only for positive scalars. Indeed the root condition number is at most $R$, so each pair coefficient in (13.3) and both cold terms are nonnegative. If nonscalar positive definite inputs with nonpositive deficit occurred at arbitrarily large finite $R$, choose a sequence with $R\to\infty$. It must satisfy $u<1/R$. Apply Proposition 19.1, which used (18.5) before minimization and the excited compression estimate (19.3). Eventually $\|c^{-1}X-I\|_{\rm op}\le10^{-7}$ for $c=h/b_{\rm hi}$. Theorem 20.1 makes the deficit strictly positive there for every nonscalar input, giving a contradiction. Scalars give zero directly in (18.1). Continuity gives the closed-cone inequality, and Theorem 18.1 gives strictness on its nonzero singular face. At any larger admissible external cap the coefficient decreases and the entropy is nonnegative, giving the inequality there too. For a nonscalar nonzero $X$, its actual-cap deficit is already strictly positive.

**Proposition 21.2 (an explicit sufficient cutoff).** The inequality in Theorem 21.1 holds for every finite $R$ with $\log R\ge10^{38}$. The quantitative argument below puts every input with nonpositive deficit into a sector with known equality conditions, so the same cutoff also suffices for scalar equality.

**Proof.** Theorem 13.1 handles $u\ge1/R$. Suppose $u\le1/R$ and $\Delta_R(X)\le0$ with $X\ne0$. Work first at $R\ge65536$. One has $c_0\ge0$ by $\gamma R^3\ge9/8$ and $R^3\log(1+R^{-3})\le1$, and $\alpha\le9/64$ by $\log2>2/3$. Since $R\ge45$, $4U/27+V\le K/6$. Also $2/R\le K\le3/R$. From (18.7) and $T\le4$,

$$
G\le\frac{2K/3}{1-2\alpha}\le\frac{64}{23R}<\frac3R .
$$

By (18.3), $1-a\le\sqrt{6/R}$ and $b\le\sqrt{6/R}+R^{-3/2}$. At $R\ge65536$ these give $a\ge7/8$ and $y\le1/8$. In particular $b,j\le1/16$, so $g\ge13/16$, $N\ge1$, $2L\le K\le3/R$, and both endpoints defining $\kappa$ are at least $1/2$. Also $L-\max(B_y,B_u)\ge(49/128-1/8)K>K/4$. Use $B\le2K(1-a)$ and $d\le6K/R^2$ in the squares leading to (19.2). They give $c_\tau\le(18+864)/R^3\le900/R^3$ and $2c_\tau^2/K\le810000/R^5$.

With $z=Ry$, $w=Ru\le1$, the logarithmic terms of (19.2) are nonnegative because $y\le1/8$ and $H\ge1$. If $z\ge8$ then $1-(w/z)^{3/2}\ge19/20$, so $(z^{3/2}-w^{3/2})^2/2\ge7z^3/16$. This exceeds $(9/4)(z^2+z+2)+1$ on $[8,\infty)$, as is seen by dividing by $z^2$. The scaled negative reward is bounded by $(9/4)(z^2+z+2)$ and the scaled square loss by $810000/R^2<1$. Thus $z<8$.

The constant term after multiplying (19.2) by $R^3$ has lower bound

$$
c_0 R^3 T\ge9/2-(9/2)\sqrt{6/R}-9R^{-3}-4\alpha .
$$

This uses $c_0R^3\ge9/4-(9/4)R^{-3}-\alpha$ and $2-2\sqrt{6/R}\le T\le4$. For $v=z,w$, the scaled logarithm is $\eta v^3-\alpha v^3\log(2v^3/H)$, continuously at zero. The bounds $\eta\ge(9/4)(1-2/R)$, $z^3+w^3\le513$ and $\log(2v^3/H)<10$ for $v>0$ give a combined lower bound $(9/4)(z^3+w^3)-2309/R-5130\alpha$. Since $RU,R^2V\le9/4$, collecting terms in (19.2) yields

$$
\tfrac94[(z-1)^2(z+1)+(w-1)^2(w+1)]
+(1/2-\alpha)R^3(1-a)^2+(KR/8)(R\tau)^2\le E(R),
$$

where

$$
E(R)=\tfrac92\sqrt{6/R}+9R^{-3}+5134\alpha+2309/R+810000/R^2
\le\frac{10^6}{\log R}.
$$

For the last inequality, multiply by $\log R$ and use $\alpha\log R\le3/4$ and $\log R\le\sqrt R,R,R^2$. The coefficient sum is bounded by $(9/2)\cdot3+9+5134\cdot(3/4)+2309+810000<10^6$.

It follows that $|z-1|,|w-1|\le\sqrt E$, $R\tau\le2\sqrt E$ and $1-x\le2\sqrt E$. In $A_{\rm phys}=(b_{\rm hi}/h)X$ the high ground block has norm at most $R\tau$ and the rescaled low ground block differs from $P_0$ by at most $\sqrt E+\tau$. The excited block differs from $P_1$ by at most $(1-x)+\tau+y$ by (19.3), and the off-diagonal block has norm at most $\sqrt{R\tau}+\sqrt R\,y$. Summing the two diagonal bounds and twice the off-diagonal bound, with $y\le8/R$, gives

$$
\|A_{\rm phys}-I\|_{\rm op}\le 9\sqrt E+8/R+3E^{1/4}+16/\sqrt R .
$$

For $\log R\ge10^{38}$, $E\le10^{-32}$ and $\sqrt R\ge\log R$, so the right side is less than $10^{-7}$. Using the weak neighborhood inequality at this point rules out a negative deficit, which is the conclusion of the original cutoff calculation. The estimates assumed $\Delta_R(X)\le0$, so using the strict equality statement of Theorem 20.1 in the same ball also rules out nonscalar zeros. Theorem 18.1 treats nonzero singular inputs and $X=0$ has zero deficit.

## 22. Remaining quantifiers, proof credit and verification

For the original physical cubic problem with one tracial spectator, the tracial endpoint $R=1$ is covered in §16. Theorem 21.1 covers every input at sufficiently large finite $R$, and Proposition 21.2 supplies $\log R\ge10^{38}$ as a sufficient bound. In the remaining range $1<R<\exp(10^{38})$, the following intervals describe what the two full-frame spectral cutoffs alone leave for a possible negative deficit or nonscalar faithful zero.

| Ratio | Necessary range for the smallest normalized embedded root |
| --- | --- |
| $1<R<4$ | $0<u<1/R$ |
| $4\le R<8$ | $1/(4R)<u<1/R$ |
| $8\le R<\exp(10^{38})$ | $1/(2R)<u<1/R$ |

Within those intervals the question is over every positive definite complex $X$ in the original two-mode representation at the actual cap, after excluding the other proved regions. These include the slabs of §§4 and 11, the projective sector $\mathcal P(\rho)\ge0$ and enlargement $\kappa(M)\le R+\eta_R$ from §13, the parity-odd rays of §14, the remaining symmetry sectors in §16, and the radius of Theorem 20.1 where $R\ge32$. Theorem 10.1 already treats the nonzero singular face at each finite $R>1$. The strict cutoff theorem and the whole-family conclusion apply to the physical deficit, so these statements leave the pair-surrogate counterexample of §17 as stated.

Wu v1, Remark 3.15, asks for (3.54) with the coefficient (3.55) at every common finite cap $\beta$, for every finite signed-spin system, every number of modes and choice of commutation signs, every set of thermal parameters $1\le\mu_j^4\le e^\beta$, every real $1<s<\infty$, and every positive invertible observable in the corresponding algebra. In particular the unrestricted faithful inequality and equality analysis for two nontracial modes are outside this cold theorem, as are unrestricted higher-mode or other-sign systems and the sharp profile at general $s$. The original conclusion in Conjecture 3.14 concerns the symmetric $L_p\to L_r$ norm of the $q$-Araki–Woods Ornstein–Uhlenbeck semigroup $\Phi_t$ for $\|A\|<\infty$ and every $1<p\le r<\infty$. With $\beta=\log\|A\|$, $s'=s/(s-1)$ and $B_s(\beta)=\sinh(\beta/(2s'))/\sinh(\beta/(2s))$, $B_s(0)=s-1$, it asks for

$$
\|\Phi_t\|_{p\to r}\le1\quad\Longleftrightarrow\quad
e^{-2t}\le B_p(\beta)/B_r(\beta).
$$

The nontracial same-side ranges $1<p<r<2$ and $2<p<r<\infty$ are the outstanding ranges of the published v1 conjecture. Its tracial and crossing-two results are already given in v1, and $p=r$ is the equal-exponent case. The cubic theorem here supplies only the specified finite-system slice of the finite-sign premise. [Wu v1, Conjecture 3.14 and Remark 3.15][wu]

Wu v1 is the literature-attested source for the physical generator and entropy, the coefficient and the sharp one-mode inequality. The results of §§18–21 are repository-derived ordinary finite-dimensional mathematics and exact integer arithmetic. Existing Lean declarations supply the physical bridge and the one-mode nonnegativity described in §16. The new row budgets, localization, analytic contour estimates and two-mode conclusions have the ordinary proofs recorded here.

The Codex draft follows the repository's `theory-volume-template` and synthesizes the retained Codex proof artifacts. Two completed, independent Codex review attempts via SSHX approved successive proof stages. The full-frame audit, `consensus-rnd/sshx/6b0aed3a7c795dd11bb8623c/attempt-1/result.json`, checked the occupation budget and localization, the outward arithmetic and the strict thresholds. Its logarithm sign clarification at the compact-tail boundary is used in (18.9). Its exact compact-tail replay and the independent full replay for this append agree with the table in §18. The uniform audit, `consensus-rnd/sshx/6b0aef2b2e34168dcac7de6d/attempt-1/result.json`, checked the transverse coefficient, weighted cycles, both contours and the segment estimate. It also recorded a 100-digit direct source evaluation at $R=32,257,10^9$, exact complex-rational Schur and cold overlap checks at $t=1/64$, and enumeration of 458,744 pairs of marked factors for cycle lengths 3–12. The draft applies that review's two corrections in (19.3) and the proof of Theorem 21.1, retaining (18.5) and invoking the faithful equality result of Theorem 13.1. The explicit estimate in Proposition 21.2 was checked separately by symbolic bounds and exact rational checks of the numerical budgets.

The retained research inputs are identified by their SHA-256 digests.

| Artifact | SHA-256 |
| --- | --- |
| `wu-faithful-sequential-next.txt` | `de859a29708b9c763546e1e6940547862a1f4be132f59160b6056631236b6a4f` |
| `wu-cold-physical-gibbs-localization.txt` | `ba5cfa08015612b40c3f1123dd84eb44428c30cf375fdf6265dc5ef52ea1e49d` |
| `wu-uniform-gibbs-neighborhood.txt` | `42f19d6bf5cc60b071e5de472002cd98871a5f9f157d93ff7358f3a85cd18377` |
| `wu-effective-cold-cutoff.txt` | `c19de28e05006cffd74d358ed4fd783052a7b6b5d4c4b6fd26e13a0dd6e2c1aa` |

## 追加锚（本行以下为增补区）

## 23. A sharper weighted Hessian bound and an explicit cold cutoff

Use the physical deficit (18.1) for the negative-sign two-mode CAR system at exponent $s=3$, with ratios $(R,1)$ and actual cap $\beta=3\log R$. For finite $R\ge32$ put $t=R^{-1}$ and use the cold block order, spectator pinching $\mathcal P_s$ and weight $\mathcal W_t$ of Theorem 20.1. Write $b_{\rm hi}^3=1/[2(1+t^3)]$. [Wu v1, (3.54)–(3.55)][wu]

**Theorem 23.1 (weighted comparison).** Let $S=\operatorname{diag}(tI_2,I_2)$, $B=S^{1/2}$, $A=B(I+H)B$, $T_S=\operatorname{Tr}A^3$ and $g(v)=v\log(v/2)$. For Hermitian $H$ with $\delta=\|H\|_{\rm op}\le1/16$ and arbitrary complex Hermitian directions $K,Y$, the real mixed derivative satisfies

$$
\alpha\,|D^3(g\circ T_S)(H)[K,Y,Y]|
\le27\|K\|_{\rm op}\mathcal W_t(Y).
\tag{23.1}
$$

The normalized deficit $F_t$ of (20.2) satisfies

$$
|D^2F_t(I+H)[Y,Y]-D^2F_t(I)[Y,Y]|
\le2811\,\delta\,\mathcal W_t(Y).
\tag{23.2}
$$

For $c>0$ and a Hermitian observable $X$ with $\|X/c-I\|_{\rm op}\le1/6250$, one has

$$
\Delta_R(X)\ge\Delta_R(\mathcal P_s X)
 +\tfrac9{10}c b_{\rm hi}^3\mathcal W_t(X-\mathcal P_s X)\ge0.
\tag{23.3}
$$

The physical deficit vanishes on this ball exactly at positive scalar observables.

**Proof.** Matrix order gives $(1-\delta)S\le A\le(1+\delta)S$, so eigenvalue monotonicity gives $1\le T_S\le4$. For a Hermitian direction $V$ put $Z_V=BVB$ and $Q_V=\operatorname{Tr}(AZ_V^2)$. With $\rho=\|K\|_{\rm op}/(1-\delta)$, the interval $-\rho A\le Z_K\le\rho A$ gives $|\operatorname{Tr}(A^2 Z_K)|\le \rho T_S$. It also gives $Q_K\le\rho^2 T_S$. Indeed, in an eigenbasis of $A$ with eigenvalues $a_i$, write $C=A^{-1/2}Z_KA^{-1/2}$. Then $Q_K=\sum_{i,j}a_i^2a_j|C_{ij}|^2$. Use $a_i^2a_j\le(2a_i^3+a_j^3)/3$ and the squared row and column norms of $C$, each at most $\rho^2$.

Hilbert–Schmidt Cauchy–Schwarz gives $|\operatorname{Tr}(A^2 Z_Y)|^2\le T_S Q_Y$ and $|\operatorname{Re}\operatorname{Tr}(A Z_K Z_Y)|\le\sqrt{Q_K Q_Y}$. Testing the upper bound on $A$ against $Z_Y^2$ gives

$$
Q_Y\le(1+\delta)\operatorname{Tr}(S Z_Y^2)
\le(1+\delta)(1+t)\mathcal W_t(Y),
$$

since the exact coefficient of $\|Y_{01}\|_2^2$ in $\operatorname{Tr}(S Z_Y^2)$ is $t(1+t)$ and the diagonal coefficients are $t^3,1$.

Cyclic differentiation yields $DT_S[V]=3\operatorname{Tr}(A^2 Z_V)$, $D^2T_S[Y,Y]=6Q_Y$, $D^2T_S[K,Y]=6\operatorname{Re}\operatorname{Tr}(A Z_K Z_Y)$ and $D^3T_S[K,Y,Y]=6\operatorname{Tr}(Z_KZ_Y^2)$. Testing $-\|K\|_{\rm op}S\le Z_K\le\|K\|_{\rm op}S$ against $Z_Y^2$ bounds the last derivative by $6\|K\|_{\rm op}(1+t)\mathcal W_t(Y)$ in absolute value. The chain rule gives

$$
D^3(g\circ T_S)[K,Y,Y]
=g'''DT_S[K](DT_S[Y])^2+g''DT_S[K]D^2T_S[Y,Y]
+2g''DT_S[Y]D^2T_S[K,Y]+g'D^3T_S[K,Y,Y],
$$

with scalar derivatives evaluated at $T_S$. Using $|g'''|=T_S^{-2}$, $g''=T_S^{-1}$ and $|g'|\le2$, the four absolute bounds are $27\rho Q_Y$, $18\rho Q_Y$, $36\rho Q_Y$ and $12\|K\|_{\rm op}(1+t)\mathcal W_t(Y)$. Since $\alpha\le1/4$, the coefficient is at most

$$
\tfrac14(81\cdot17/15+12)(33/32)=17127/640<27.
$$

Integrate (23.1) along $uH$, $0\le u\le1$, with $K=H$. The polynomial terms of (20.2) cost $2000\,\delta\,\mathcal W_t(Y)$ by §20. For the entire spectral logarithm, the weighted real resolvent estimate gives a mixed derivative coefficient of $288\alpha[\log 2+G_\delta\log((1+t)/t)+4+(G_\delta-1)]$, where $G_\delta=(1-2\delta)^{-4}$. The summand $4$ comes from pairing the cubic and resolvent terms with zero $H$ insertions on the large-shift tail. With $G_\delta\le4096/2401$, $\alpha\log R\le3/4$ and $\alpha\log(1+t)\le1/128$, the coefficient is at most $1880352/2401<784$. Integration contributes $784\,\delta\,\mathcal W_t(Y)$, giving $2000+784+27=2811$ in (23.2). See `wu-real-resolvent-hessian-proof.txt`.

Let $Y=X-\mathcal P_s X$. The segment $\mathcal P_s(X/c)+uY/c$ lies in the relative ball by pinching contractivity and convexity. Conjugation by $\operatorname{diag}(Z,Z)$ reverses the transverse direction and preserves the deficit, so the first derivative at the pinched point vanishes. The transverse base bound (20.3) and $2811/6250<9/20$ give a second derivative of at least $(9/5)\mathcal W_t(Y/c)$ for $F_t$ along the segment. Integration with weight $1-u$ and cubic homogeneity give the physical gain $(9/10)c^3b_{\rm hi}^3\mathcal W_t(Y/c)=(9/10)c b_{\rm hi}^3\mathcal W_t(Y)$. The two cold fibers and the tracial mass entropy give the pinched nonnegativity and scalar equality condition proved in §20.

**Corollary 23.2 (sufficient cold cutoff).** Theorem 21.1 holds for every finite $R$ satisfying $\log R\ge10^{21}$, including scalar equality on the faithful cone, strictness on the nonzero singular face, and either placement of the tracial mode.

**Proof.** The sector $u\ge1/R$ uses Theorem 13.1 as in §21. For a faithful input with $u\le1/R$ and $\Delta_R(X)\le0$, use (18.5) before minimization, (19.2) and the compression estimate (19.3) as in Proposition 21.2. With $h=\|M\|_{\rm op}$ and $c=h/b_{\rm hi}$, that proposition gives $\|X/c-I\|_{\rm op}\le9\sqrt E+8/R+3E^{1/4}+16/\sqrt R$, where $E=E(R)$ is its localization error. For $R\ge65536$, $\log R\le\sqrt R$ and $\alpha\log R\le3/4$ give

$$
E(R)\log R
\le\tfrac92\sqrt6+9/R^{5/2}+5134\cdot\tfrac34
   +2309/\sqrt R+810000/R^{3/2}<4000.
$$

If $\log R\ge10^{21}$, then $E\le4\cdot10^{-18}$, $\sqrt E\le2\cdot10^{-9}$ and $E^{1/4}\le1/22000$ since $4\cdot22000^4<10^{18}$. Thus

$$
\|X/c-I\|_{\rm op}\le18\cdot10^{-9}+8\cdot10^{-42}
    +3/22000+16\cdot10^{-21}<1/6250.
$$

Theorem 23.1 forces every such input to be a scalar. Theorem 18.1 gives the strict sign for nonzero singular inputs, and the fermionic swap of §18 transfers the result to the other placement. This uses the final improvement in `wu-effective-cold-cutoff.txt`.

The independent review approved the ordinary proof of (23.1)–(23.3) for complex Hermitian directions and checked the physical normalization against Wu v1. The proof is `wu-cold-mass-log-weight-27-proof.txt` and the receipt is `consensus-rnd/sshx/wu-cold-mass-weight-27-01a1da1d-20261129/attempt-1/result.json`. Lean verification of the sharpened estimates and the cutoff remains pending in this proof record.

The cutoff improves the one-tracial-spectator cubic range in §22. The full finite-sign premise of Remark 3.15 ranges over every finite signed-spin system, all admissible thermal parameters at a common cap, and all real $1<s<\infty$. The outstanding nontracial same-side ranges of Conjecture 3.14 are as stated in §22. [Wu v1, Conjecture 3.14 and Remark 3.15][wu]

## 追加锚（本行以下为增补区）

## 24. Uniform transverse stability below two in the finite signed-spin system

Let $n$ be finite, let $\varepsilon_{jk}=\varepsilon_{kj}\in\{-1,1\}$ for distinct modes, and let $0\le\beta_j=\log\mu_j^4\le\beta<\infty$. Use the ordinary matrix trace and Wu's product density $D=\bigotimes_j\operatorname{diag}(a_j,b_j)$, where $a_j=(1+e^{\beta_j})^{-1}$ and $b_j=1-a_j$. Write $L$ for the positive Wick degree generator, so the semigroup is $e^{-tL}$. For a real $s>1$ set $s'=s/(s-1)$, $A=D^{1/s}$, $G=A^{1/2}$, $M=GXG$ and $T=\operatorname{Tr}M^s$. The physical deficit of (3.54) is
$$
\begin{aligned}
E_s(X)&=\frac{ss'}4\operatorname{Tr}\bigl(M^{s-1}G L(X) G\bigr),\\
\operatorname{Ent}_s(X)&=\operatorname{Tr}\bigl(M^s(\log M^s-\log D)\bigr)-T\log T,\\
\Delta_{s,\beta}(X)&=E_s(X)-\alpha_s(\beta)\operatorname{Ent}_s(X),
\qquad \alpha_s(\beta)=\frac1{4g_s(\beta)},\\
g_s(v)&=\frac{v}{4ss'}\left(\coth\frac{v}{2s}+\coth\frac{v}{2s'}\right),\qquad
B_s(v)=\frac{\sinh(v/(2s'))}{\sinh(v/(2s))}.
\end{aligned}
$$

The addition formula for $\sinh$ gives the expression for $\alpha_s$ in (3.55). At zero use $g_s(0)=1/2$ and $B_s(0)=s-1$. Write $E_s^{(2)}(H)$ and $\operatorname{Ent}_s^{(2)}(H)$ for the coefficients of $t^2$ on $X=I+tH$, each equal to half the respective directional Hessian at $I$. [Wu v1, (3.54)–(3.55)][wu]

### 24.1. Occupation convention and the weighted Bohr gap

In Wu's occupation realization, (3.21) puts $a_j$ at the empty entry and $b_j$ at the occupied entry. The representation following (3.22) identifies $\gamma_j$ with the scaled $e_{21}$ and a diagonal sign string on earlier factors. Put $\kappa_j=\mu_j^2+\mu_j^{-2}$, $`U_j=\gamma_j^\ast/\sqrt{\kappa_j}`$ and $`N_j=U_j^\ast U_j`$. On one mode $U=e_{12}$, $N=e_{22}$ and $`UU^\ast=e_{11}`$. Thus Wu's centered letter $`\gamma_j^\ast\gamma_j-\mu_j^{-2}I`$ is $\kappa_j(I-N_j-a_j I)=-\kappa_j(N_j-b_j I)$. His one-mode formula (3.26) sends $N-bI$ to $e^{-2t}(N-bI)$ and sends $`U,U^\ast`$ to $`e^{-t}U,e^{-t}U^\ast`$. The local letters used below are $`I,U_j,U_j^\ast,N_j-b_j I`$ with degrees $0,1,1,2$. [Wu v1, (3.20)–(3.26)](https://arxiv.org/html/2610.33686v1#S3.E20)

Ordered products of these letters give a basis orthogonal for the Gibbs KMS form with squared norm $`\|H\|_D^2=\operatorname{Tr}(D^{1/2}H^\ast D^{1/2}H)`$. Indeed, in the triangular realization the two off-diagonal letters at site $j$ use the same diagonal sign string. Two words with different local off-diagonal choices have disjoint matrix-entry supports. For words with the same choices, their strings cancel in the entrywise inner product, leaving the product of the local inner products. The diagonal pair $I,N_j-b_jI$ is orthogonal by centering. Each word has signed charge for $[\,\cdot\,,\log D]$ given by the sum of its local charges $0,\beta_j,-\beta_j,0$. Group charges of opposite sign for Hermitian $H$, and denote the joint degree and absolute charge components by $H_{\ell,v}$. This grouping includes zero charges and coincidences of charges. In particular $v\le\ell\beta$ and a perturbation supported in degrees $\ell\ge2$ is centered, meaning $\operatorname{Tr}(DH)=0$.

**Theorem 24.1 (uniform weighted Bohr gap).** For all real $s>1$, set $\eta=2/(1+e^{\beta/2})$. For any centered complex Hermitian direction $H$ the coefficient of $t^2$ in $\Delta_{s,\beta}(I+tH)$ is
$$
\frac{ss'}4\sum_{\ell,v} B_s(v)
  \left(\ell-\frac{g_s(v)}{g_s(\beta)}\right)\|H_{\ell,v}\|_D^2.
\tag{24.1}
$$

The degree-one multiplier in parentheses is nonnegative, and for every $\ell\ge2$ and $0\le v\le\ell\beta$ the multiplier is at least $\eta(\ell-1)$. The constant $\eta$ is sharp as a bound uniform in $s>1$ and $\ell$. For $s\ge2$ the transverse coefficient is also bounded below by $s^2\eta/4$ times $\sum_{\ell\ge2,v}(\ell-1)\|H_{\ell,v}\|_D^2$.

Proof. Put $Y=GHG$. For a component of degree $\ell$, use $L(H)=\ell H$ and differentiate the energy. In an $A$-eigenbasis the coefficient of $|Y_{ik}|^2$ in $E_s^{(2)}$ is $(ss'/4)\ell f[x,y]$, where $x,y$ are the corresponding eigenvalues, $f(x)=x^{s-1}$ and $f[x,y]$ is the divided difference with derivative on the diagonal. The KMS multiplier in $Y$ coordinates is $(xy)^{(s-2)/2}$, so $f[x,y]$ divided by this weight equals $B_s(s|\log(x/y)|)$. The entropy has zero derivative in the powered-density chart at $D$. Its second variation along $I+tH$ has mass derivative $s\operatorname{Tr}(DH)=0$. The coefficient per $|Y_{ik}|^2$ is therefore
$$
\frac{s}{2}\frac{(x^s-y^s)(\log x-\log y)}{(x-y)^2}.
$$

Dividing this by $f[x,y]$ gives $ss' g_s(v)$ with $v=s|\log(x/y)|$, by the hyperbolic addition formula. The derivative limits give the same expressions at $x=y$. Both forms diagonalize in the orthogonal joint decomposition since the entry multipliers after dividing by the KMS weight depend only on $v$, and $L$ acts by $\ell$. This proves (24.1) and gives
$$
E_s^{(2)}(H)=\frac{ss'}4\sum_{\ell,v}\ell B_s(v)\|H_{\ell,v}\|_D^2
\tag{24.2}
$$

for centered $H$.

Each function $v\coth(v/(2a))$ for $a>0$ increases on $v>0$, since $\sinh z\cosh z-z>0$ there for $z=v/(2a)$. This proves the degree-one bound. At $\beta=0$ the higher-degree bound is equality. For $\beta>0$ write $g_s(v)=v/(2ss')+e_s(v)$, where
$$
e_s(v)=\frac{v}{2ss'}\left(\frac1{e^{v/s}-1}+\frac1{e^{v/s'}-1}\right).
$$

The function $v/(e^{v/a}-1)$ decreases because the numerator of its derivative is $e^{v/a}(1-v/a)-1<0$. Monotonicity of $g_s$ and this decrease give $\ell g_s(\beta)-g_s(v)\ge(\ell-1)e_s(\beta)$. Convexity of $z\mapsto(e^z-1)^{-1}$ gives
$$
F=(e^{\beta/s}-1)^{-1}+(e^{\beta/s'}-1)^{-1}
 \ge 2/(e^{\beta/2}-1).
$$

Hence $e_s(\beta)/g_s(\beta)=F/(1+F)\ge\eta$. At $s=2$ and $v=\ell\beta$, dividing the multiplier by $\ell-1$ gives a limit of $\eta$ as $\ell\to\infty$. If $s\ge2$, convexity of $\sinh$ on $[0,\infty)$ gives $B_s(v)\ge s-1$, including its continuous value at zero. This proves the last assertion. $\square$

**Proposition 24.2 (physical obstruction to an unweighted KMS gap).** At each fixed $\beta>0$ and real $1<s<2$, there are physical complex Hermitian transverse directions of KMS norm one for which the coefficient of $t^2$ in $\Delta_{s,\beta}(I+tH)$ tends to zero as the mode count increases. Thus the raw KMS norm admits neither a dimension-independent positive transverse gap nor one proportional to degree.

Proof. Take $n\ge2$ equal modes of bias $\beta$. The product of all raising letters maps the vacuum to the fully occupied vector up to a sign, and its adjoint reverses this transition. Their sum is a Hermitian Wick direction of degree $n$ and absolute charge $n\beta$. Normalize it in the KMS norm. For each $n$, $I+tH$ is strictly positive for sufficiently small $|t|$. By (24.1), its coefficient is between zero and $(ss'/4)n B_s(n\beta)$. Here
$$
B_s(n\beta)=e^{-(2-s)n\beta/(2s)}
 \frac{1-e^{-(s-1)n\beta/s}}{1-e^{-n\beta/s}},
$$

so the upper bound tends to zero. $\square$

### 24.2. Relative comparison of the physical energy and entropy curvature

Assume $1<s<2$, put $r=s-1$, and take $X=I+H$ with $\|H\|_{\mathrm{op}}\le\delta<1$. Write $c_\pm=1\pm\delta$, so $c_-A\le M\le c_+A$. Let $\mathrm d f_C$ denote the Fréchet derivative of $C\mapsto f(C)$ at $C>0$. Write
$$
Q_C^r(Z)=\operatorname{Tr}\bigl(Z^\ast\,\mathrm d(x^r)_C[Z]\bigr),\qquad
\mathcal K_C(Z)=\operatorname{Tr}\bigl(W_C^\ast\,\mathrm d\log_{C^s}[W_C]\bigr),
\qquad W_C=\mathrm d(x^s)_C[Z].
$$

**Lemma 24.3 (relative energy and curvature bounds).** For all such $H$ and every complex Hermitian matrix direction $Z$ in the embedded chart,
$$
\begin{aligned}
c_+^{s-2} E_s^{(2)}(H)&\le E_s(I+H)\le c_-^{s-2} E_s^{(2)}(H),\\
\frac{c_-^r}{c_+}\mathcal K_A(Z)&\le \mathcal K_M(Z)\le \frac{c_+^r}{c_-}\mathcal K_A(Z),\\
\left|\mathrm d^2\operatorname{Ent}_s[Z,Z]
      +\frac{(\operatorname{Tr}W_M)^2}{T}-\mathcal K_M(Z)\right|
 &\le s^2\log(c_+/c_-)\,c_-^{s-2}Q_A^r(Z).
\end{aligned}
\tag{24.3}
$$

Here the entropy derivative varies $M$ at fixed $D$, and (24.2) describes $E_s^{(2)}$ also for noncentered $H$ if its degree-zero term is included.

Proof. The lowering jump representing degree at mode $j$ is
$$
J_j=U_j\prod_{k\ne j:\,\varepsilon_{jk}=-1}(I-2N_k).
$$

Wu's local sign factor in (3.22) is $`I-2U_kU_k^\ast=-(I-2N_k)`$. The two parity conventions change this jump by a constant sign and give the same dissipators. Each factor $I-2N_k$ flips the off-diagonal letters at its own mode and commutes with $D$ and all other modes. The sign cancels the exchange sign of $U_j$ with that mode, so $`J_j,J_j^\ast`$ commute with all other Wick letters. Put $`K_V(X)=(V^\ast V X+X V^\ast V)/2-V^\ast X V`$. On the $j$th letters, the corrected dissipators act as the one-mode pair $`2a_jK_{U_j}+2b_jK_{U_j^\ast}`$. Each $K$ acts by $1/2$ on $`U_j,U_j^\ast`$, and on $N_j$ the two $K$ actions are $N_j$ and $-(I-N_j)$, respectively. The pair thus gives $0,1,1,2$ on $`I,U_j,U_j^\ast,N_j-b_jI`$. By the Wick basis this proves $`L=\sum_j(2a_jK_{J_j}+2b_jK_{J_j^\ast})`$.

Fix a mode, abbreviate its jump and rates by $J,a,b$, and put $c=e^{\beta_j/s}$, so $JA=cAJ$ and $b=ac^s$. Congruence with $G$ sends the sandwich $`J^\ast XJ`$ to $`cJ^\ast MJ`$ and $`JXJ^\ast`$ to $`c^{-1}JMJ^\ast`$. The anticommutator factors commute with $G$. In an eigenbasis of $M$ with eigenvalues $\lambda_i$, the paired contribution to $4E_s/(ss')$ is exactly
$$
2a\sum_{i,k}|J_{ik}|^2
  \bigl(\lambda_k^r-(c\lambda_i)^r\bigr)(\lambda_k-c\lambda_i).
$$

Expanding the product gives the diagonal terms $\lambda_k^s+c^s\lambda_i^s$ and the sandwich terms $-c\lambda_i\lambda_k^r-c^r\lambda_i^r\lambda_k$, with the required rates. With $V=JM-cMJ=J(M-A)-c(M-A)J$, the same expression is
$$
2a\,\frac{\sin(\pi r)}{\pi}\int_0^\infty u^r
  \operatorname{Tr}\bigl(V^\ast(cM+uI)^{-1}V(M+uI)^{-1}\bigr)\,du .
\tag{24.4}
$$

The scalar identity is the resolvent divided difference of $x^r$, continuous at equal arguments. For positive left and right factors, $`\operatorname{Tr}(V^\ast P V Q)`$ increases with each factor in Loewner order, by positivity of $`VQV^\ast`$ and $`V^\ast PV`$. Inversion reverses order, and scaling both references by $k>0$ scales the integral by $k^{r-1}$ via $u\mapsto ku$. Compare $(cM,M)$ with $(cc_\pm A,c_\pm A)$. Holding the linear vector $V$ fixed and taking the references at $A$ gives exactly the coefficient of $t^2$ on $I+tH$. Summing (24.4) yields the first line of (24.3). The same resolvent argument with identical references gives $Q_M^r(Z)\le c_-^{r-1}Q_A^r(Z)$.

In a $C$-eigenbasis the multiplier of $\mathcal K_C$ at eigenvalues $x,y$ is
$$
s\,\frac{(x^s-y^s)(\log x-\log y)}{(x-y)^2},
$$

with continuous value $s^2 x^{s-2}$ for $x=y$. Write $L_C,R_C$ for left and right multiplication on Hilbert–Schmidt space and $S_t(C)=tL_C+(1-t)R_C$. Integrating the scalar derivatives of the power and the logarithm along the segment from $x$ to $y$ gives
$$
\mathcal K_C(Z)=s^2\int_0^1\int_0^1
    \langle Z,S_t(C)^r S_u(C)^{-1}Z\rangle\,dt\,du .
$$

For fixed $t,u$ the inverse integrand operator is $uL_C S_t(C)^{-r}+(1-u)R_C S_t(C)^{-r}$. Allow distinct left and right references $L,R$, which still commute. The first summand without its scalar weight is increasing in $L$ at fixed $R$. Indeed, in the Stieltjes integral for $(tL+(1-t)R)^{-r}$, on a right eigenspace the factor is $L(tL+dI)^{-1}$ with $d>0$. At $t>0$ this equals $t^{-1}(I-d(tL+dI)^{-1})$ and increases with $L$. At $t=0$ it is linear in $L$. At fixed $L$, the summand decreases in $R$ by the inverse order under that same integral and multiplication by the commuting positive $L$. For the second summand the roles exchange. Compare the first summand from below at $(c_-L_A,c_+R_A)$ and from above at $(c_+L_A,c_-R_A)$. For these commuting references the respective multipliers relative to the original summand at $A$ are bounded below by $c_-c_+^{-r}$ and above by $c_+c_-^{-r}$. The second summand has the same bounds by exchanging left and right. Add, invert and integrate to obtain the second line of (24.3).

The entropy Hessian in the $M$ chart satisfies the exact identity
$$
\mathrm d^2\operatorname{Ent}_s[Z,Z]
 =\mathcal K_M(Z)-\frac{(\operatorname{Tr}W_M)^2}{T}
  +\operatorname{Tr}\left(\mathrm d^2(x^s)_M[Z,Z]\,
      [s(\log M-\log A)-(\log T)I]\right).
\tag{24.5}
$$

This follows by differentiating $\operatorname{Tr}(P(\log P-\log D))-(\operatorname{Tr}P)\log(\operatorname{Tr}P)$ with $P=M^s$. The two first-derivative identity terms cancel, and the derivative of $\log T$ gives the displayed mass term. The second differential of $M^s$ is positive semidefinite on a Hermitian direction. In the integral for $x^s$ with positive density proportional to $u^{s-2}\,du$, differentiate $M^2(M+uI)^{-1}=M-uI+u^2(M+uI)^{-1}$ twice. This gives $2u^2 R Z R Z R$ with $R=(M+uI)^{-1}$, which is positive semidefinite by congruence with $R^{1/2}$. Its integrated trace is $sQ_M^r(Z)$ by differentiation of $\operatorname{Tr}M^s$. These derivative integrals converge by faithfulness at zero and the resolvent decay at infinity. Operator monotonicity of $\log$ bounds $s(\log M-\log A)$ between $s\log c_\pm I$. Sorted eigenvalue comparison and $\operatorname{Tr}A^s=1$ put $\log T$ in the same scalar interval. The absolute trace error in (24.5) is at most $s^2\log(c_+/c_-)Q_M^r(Z)$. The fractional metric bound proves the last line of (24.3). The resolvent and segment formulas use continuous divided differences at repeated eigenvalues throughout. $\square$

**Proposition 24.4 (exponential powered-density ratio).** Fix $\beta>0$, $1<s<2$ and $0<\delta<1$. On the same equal-bias vacuum and fully occupied pair as in Proposition 24.2, choose $H$ to be $\delta$ times the off-diagonal swap, extended by zero. Even the normalized powered density $M^s/T$ fails to have a dimension-independent Loewner upper bound by a multiple of $D$. On this family the comparison of $\mathcal K_M$ with $\mathcal K_A$ in (24.3) holds with constants independent of $n$.

Proof. Order the pair with the larger eigenvalue $x$ of $A$ first (the fully occupied vector) and the smaller $y$ second. Then $x/y=e^{n\beta/s}$ and the block of $M$ has diagonals $x,y$ and off-diagonal $\delta\sqrt{xy}$. Let $R=\sqrt{(x-y)^2+4\delta^2xy}$. The larger eigenvalue is at least $x$, and its spectral projection has second diagonal entry
$$
\frac{1-(x-y)/R}{2}=\frac{2\delta^2xy}{R(R+x-y)}
 \ge \frac{\delta^2 y}{2x},
$$

since $R\le x+y$ and $R+x-y\le2x$. The second diagonal entry of $M^s$ is at least $\delta^2 x^{s-1}y/2$. Dividing by the corresponding Gibbs entry $y^s$ gives a ratio at least $(\delta^2/2)e^{n\beta(s-1)/s}$. Normalizing by $T\le(1+\delta)^s$ still leaves an exponentially diverging lower bound. The operator-neighborhood hypothesis of Lemma 24.3 holds for every $n$, so its combined curvature estimates apply on the entire family. $\square$

### 24.3. The uniform nonlinear neighborhood

**Theorem 24.5 (uniform nonlinear transverse lower bound).** For every real $1<s<2$, every finite system and cap specified above, and every complex Hermitian $H$ with Wick support in degrees at least two, put $\delta=\|H\|_{\mathrm{op}}$. If $\delta\le\eta/32$, then
$$
\Delta_{s,\beta}(I+H)\ge\frac{\eta}{4}E_s^{(2)}(H).
\tag{24.6}
$$

In particular the physical deficit is strictly positive for $H\ne0$ in this neighborhood.

Proof. Put $Y=GHG$ and $Q=Q_A^r(Y)$. At Gibbs the entropy and its first derivative vanish. The mass derivative is zero by centering, so $\operatorname{Ent}_s^{(2)}(H)=\mathcal K_A(Y)/2$. Apply (24.3) along $A+tY$ for $0\le t\le1$, use the same relative bounds $c_\pm$, and integrate the Hessian with weight $1-t$. The term $-(\operatorname{Tr}W)^2/T$ in (24.5) is nonpositive and gives
$$
\operatorname{Ent}_s(I+H)
 \le \frac{c_+^r}{c_-}\operatorname{Ent}_s^{(2)}(H)
  +\frac{s^2}{2}\log(c_+/c_-)\,c_-^{s-2}Q.
$$

Since $(\ell-1)\ge\ell/2$ on the support, (24.1) gives $\alpha_s(\beta)\operatorname{Ent}_s^{(2)}\le(1-\eta/2)E_s^{(2)}$. Also $Q\le 2E_s^{(2)}/(ss')$ by (24.2) and the divided difference for $Q$. Monotonicity of $g_s$ gives $\alpha_s(\beta)\le1/2$. Combining the energy lower bound with the entropy upper bound gives a multiple of $E_s^{(2)}$ with multiplier at least
$$
c_+^{s-2} - \frac{c_+^r}{c_-}(1-\eta/2)
 -\frac{s-1}{2}\log(c_+/c_-)\,c_-^{s-2}.
$$

For $\delta\le1/4$, use $c_+^{s-2}\ge1-\delta$, $c_+^r/c_-\le1+8\delta/3$, $\log(c_+/c_-)\le7\delta/3$ and $c_-^{s-2}\le4/3$. The logarithm bound follows by integrating $2/(1-t^2)\le32/15$ from zero to $\delta$. The multiplier is at least $\eta/2-(47/9)\delta\ge\eta/4$ at the stated radius. Positivity of $B_s$ and (24.2) give strictness. $\square$

**Corollary 24.6 (mixed first-chaos criterion).** In the same range $1<s<2$, let $H\ne0$ be centered and complex Hermitian. Write $E_\perp$ for the part of (24.2) from degrees at least two and set $\theta=E_\perp/E_s^{(2)}(H)$. If $\|H\|_{\mathrm{op}}\le\eta\theta/32$, then $\Delta_{s,\beta}(I+H)\ge(\eta/4)E_\perp$.

Proof. The degree-one coefficient in (24.1) is nonnegative, so the bound on the quadratic entropy in the preceding proof uses $1-\eta\theta/2$. For centered $H$ we have $Q\le4E_s^{(2)}/(ss')$, since every degree on its support is at least one. This doubles the last error and gives a multiplier of at least $\eta\theta/2-(61/9)\delta\ge\eta\theta/4$. In particular a negative deficit in the relative ball $\delta\le\eta/32$ would require $E_\perp<32\delta E_s^{(2)}(H)/\eta$. $\square$

### 24.4. Sources and scope

The section gives ordinary proofs based on §3.3 and Remark 3.15 of Wu v1. The derivation was checked independently in the final answer of `wu-relative-transverse-independent-codex.log`, against `wu-bohr-uniform-weighted-gap-proof.txt` and `wu-petz-relative-modular-metric-proof.txt`. The parity convention above follows (3.21)–(3.26). Uniform control of first-chaos directions and their coupling to higher Wick degrees remains open for the unrestricted inequality (3.54) with (3.55). [Wu v1, Remark 3.15][wu]

The frozen `WuModularEdgeSpectral.generatorTrace_eq_cosh` gives the paired trace expansion for modular jumps and mode-dependent rates at real $s>1$. The frozen `PowerPullback.omega_cube` gives the three-term identity for the BKM integral at a positive definite cube. The relative estimates and neighborhood here are recorded as ordinary proofs, with formal coverage outstanding. [Paired trace expansion](https://github.com/the-omega-institute/trureturing/blob/898166c578ee89b1973d805be294efd727d8279d/D5/S3/Quantum/Semigroups/WuModularEdgeSpectral.lean#L385) · [Cubic BKM integral](https://github.com/the-omega-institute/trureturing/blob/898166c578ee89b1973d805be294efd727d8279d/D5/S3/Quantum/Recovery/BKM/PowerPullback.lean#L69)

## 追加锚（本行以下为增补区）

## 25. Exact first-chaos radius with coalescing exponents and varying odds

Use the finite signed Wick system and occupation convention of §24, with at least one mode. Fix $1<p<2$. For $u\downarrow0$ let the actual log odds $\beta_i(u)\ge0$ converge to finite limits $\beta_i^*$, and set $\beta(u)=\max_i\beta_i(u)$ and $\beta_*=\max_i\beta_i^*$. Let $D_u$ be the actual Gibbs density and $\|H\|_{D_u}$ the KMS norm of §24.1. For $q=q(u)\ge p$ with $q\to p$, put

$$
\rho^2=\frac{B_p(\beta)}{B_q(\beta)},\qquad
\|X\|_{r,D}=\|D^{1/(2r)}X D^{1/(2r)}\|_r ,
$$

where the norm on the right is the Schatten $r$-norm and $\Phi_u$ acts by $\rho^\ell$ in Wick degree $\ell$. At $q>p$ this is the equality time in Wu's (3.53). On the centered slice $\operatorname{Tr}(D_uH)=0$, define

$$
\widetilde F_u(H)=
\frac{\log\|I+H\|_{p,D_u}-\log\|I+\Phi_u(H)\|_{q,D_u}}{q-p}.
$$

At $q=p$ use the derivative of the numerator in $q$ at fixed Gibbs data and cap. Write $\overline R(v)=(\log B_q(v)-\log B_p(v))/(q-p)$ with diagonal value $2g_p(v)/(p-1)$. The first-mode quadratic penalty is

$$
d_i=\overline R(\beta)-\overline R(\beta_i),\qquad
Q_i(u)=\tfrac12 B_p(\beta_i)d_i\int_0^1 e^{-t(q-p)d_i}\,dt .
$$

[Wu v1, Conjecture 3.14 and (3.53)](https://arxiv.org/html/2610.33686v1#S3.E53)

For a graph $G$ of negative exchange signs write $P_G(w)=\sum_i w_i^2+2\sum_{ij\in E(G)}w_iw_j$, counting each edge once. Let $a(s,b)$ denote the optimized physical one-mode quartic per fourth power of the observable coherence, at actual odds and cap $b$ and exponent $1<s<2$. At $b=0$, $a(s,0)=s^2((s-1)^2+1)/24$. For $b>0$, put $r=s-1$, $c=e^{b/s}$, $h=(c-1)(c^r-1)$ and $K=ss'/[2(1+c^s)]$. Then

$$
\begin{aligned}
D_2&=Kc^{s-2}\left(r-\frac{sh}{2\log(c)(c^s-1)}\right),&
D_1&=-\frac{2Ksc^{s-1}h}{c^s-1},&
C_2&=Kh(c+c^r),\\
a(s,b)&=\frac{C_2-D_1^2/(4D_2)}{1+c^s}
             \left(\frac{c}{(c-1)^2}\right)^2>0 .
\end{aligned}
$$

To obtain these coefficients, scale the small embedded eigenvalue to $1$, write the large eigenvalue as $y=c+\xi$, and let $m$ be the squared low-occupation component of its unit eigenvector. The paired jump formula of §24.2 gives the energy

$$
K\left[m(1-m)(1+y^s)h+(1-m)^2(y^r-c^r)(y-c)+m^2((cy)^r-1)(cy-1)\right].
$$

The entropy is $(1+y^s)D_{\rm Bern}(y^s/(1+y^s)\,\|\,c^s/(1+c^s))+bm(y^s-1)$, where $D_{\rm Bern}$ denotes the relative entropy of the corresponding Bernoulli laws. The cap coefficient is $K(1+c^s)h/[b(c^s-1)]$. Expanding the difference gives $D_2\xi^2+D_1\xi m+C_2m^2$ through degree two. The centered population varies the leading eigenvalue shift freely. The mixing probability at leading order is $c/(c-1)^2$ times the squared observable coherence, and restoring the Gibbs scale multiplies the deficit by $(1+c^s)^{-1}$. For positivity put $z=\log(c)/2$, $U=\sinh z$, $V=\sinh(rz)$ and $S=\sinh(sz)$. The Schur complement is positive since $sUV/(2zS)<r/2$ by $\coth t>1/t$, and $s^2 UV/(2S^2\cosh((1-r)z))<r/2$ by the increase of $\sinh(t)/t$. At $b=0$, conjugation by the real coherence flip negates the population response. For $I+x\sigma_x$ put $T_x=((1+x)^s+(1-x)^s)/2$. The entropy is $s\partial_s T_x-T_x\log T_x$ and the energy is $(ss'/8)x[(1+x)^{s-1}-(1-x)^{s-1}]$. Expanding with $\alpha_s(0)=1/2$ gives the stated quartic. See the spectral and tracial calculations in the archived `wu-first-chaos-one-mode-quartic-proof.txt`.

**Theorem 25.1 (joint limit at the exact centered KMS radius).** Let $M_*=\{i:\beta_i^*=\beta_*\}$ and suppose that $Q_i(u)/u^2\to\eta_i\in[0,\infty]$ for every $i\in M_*$. Set $J=\{i\in M_*:\eta_i<\infty\}$ and let $G$ be the graph of negative signs induced on $J$. A mode attaining the maximum along a sequence $u\downarrow0$ has $\eta_i=0$. Put $a_*=(1+e^{\beta_*})^{-1}$ and

$$
k=\frac{a(p,\beta_*)}{4a_*(1-a_*)\alpha_p(\beta_*)p^2}.
$$

In particular $k=((p-1)^2+1)/12$ at $\beta_*=0$. With $\mathcal S(J)$ the probability simplex on $J$,

$$
\lim_{u\downarrow0}
\min_{\operatorname{Tr}(D_uH)=0,\ \|H\|_{D_u}=u}
\frac{\widetilde F_u(H)}{u^4}
=\min_{w\in\mathcal S(J)}
\left(\sum_{i\in J}\eta_iw_i+kP_G(w)\right).
\tag{25.1}
$$

The minimum on the left is over complex matrices. For small $u$ every minimizer has $I+H$ positive definite. Each minimizing $w$ is realized by an asymptotically minimizing positive input with the prescribed radius. Infinite penalties force the corresponding normalized first-mode masses to vanish on bounded scaled-deficit sequences. The first-mode penalties for $i\in M_*$ obey

$$
Q_i(u)=
\begin{cases}
\bigl(B_p(\beta_*)g_p'(\beta_*)/(p-1)+o(1)\bigr)(\beta-\beta_i),&\beta_*>0,\\
\bigl((p-1)/(24p^2)+o(1)\bigr)(\beta^2-\beta_i^2),&\beta_*=0.
\end{cases}
\tag{25.2}
$$

At $q=p$ the same exact-radius limit for $\Delta_{p,\beta(u)}(I+H)/u^4$ on Hermitian inputs equals the right side of (25.1) times $\alpha_p(\beta_*)p^2$.

Proof. Treat the cap as an independent parameter before evaluating it at the actual maximum. The two squared singular-value matrices stay uniformly positive near $H=0$ in this fixed finite system. The endpoint difference is jointly real analytic there and vanishes identically in $H$ at $q=p$. The integral of its output-exponent derivative along the segment from $p$ to $q$ gives the analytic divided difference, including a uniform Taylor remainder through order four in $H$. This works at any relative rate of exponent coalescence. For $X=I+H>0$, put $A_p=D_u^{1/(2p)}$, $M=A_p X A_p$ and $T=\operatorname{Tr}M^p$. Differentiating the outside reciprocal exponent and the two Gibbs powers gives $\operatorname{Ent}_p(X)/(p^2 T)$ for the endpoint norm derivative at fixed $X$. The time derivative of the output contributes $-t'_q\operatorname{Tr}(M^{p-1}A_p L(X)A_p)/T$, where $t'_q=g_p(\beta)/(p-1)=1/[4(p-1)\alpha_p(\beta)]$. Thus

$$
\left.\widetilde F_u(H)\right|_{q=p}
=\frac{\Delta_{p,\beta}(X)}{\alpha_p(\beta)p^2 T}.
\tag{25.3}
$$

[Wu v1, (3.54)–(3.55)][wu]

The Hermitian and anti-Hermitian quadratic weights of the log norm at exponent $r$ are $B_r(v)/2$ and $C_r(v)/2$ per squared KMS norm, respectively, with $C_r(v)=\cosh(v/(2r'))/\cosh(v/(2r))$. For a Gibbs eigenvalue pair with embedded eigenvalues $x,y$, the Hermitian coefficient per independent off-diagonal entry is $(x^{r-1}-y^{r-1})/(x-y)$. For the anti-Hermitian variation $iZ$ with $Z$ Hermitian, the second-order terms of the squared singular-value matrix are obtained from $A^2+i[A,Z]+Z^2$ with $A=D_u^{1/r}$. The trace-power expansion combines the $Z^2$ term and the divided difference from the commutator to give $(x^{r-1}+y^{r-1})/(x+y)$ per entry. Both formulas extend to equal eigenvalues and give the centered diagonal weights $(r-1)/2$ and $1/2$. Adjoint symmetry removes cross terms. The KMS orthogonality in §24.1 and the degree multiplier give the Hermitian coefficient $[B_p(v)-\rho^{2\ell}B_q(v)]/[2(q-p)]$, and the same expression with $C$ for anti-Hermitian directions. At $q=p$ the Hermitian coefficient is $B_p(v)[\ell g_p(\beta)-g_p(v)]/(p-1)$. The anti-Hermitian bracket has positive gap wherever the Hermitian bracket is nonnegative, since $\partial_p\log C_p(v)<\partial_p\log B_p(v)$ by $\tanh x<\coth x$ for $x>0$ and the diagonal values at zero.

Use continuous real KMS-orthonormal coordinates on the centered slice. Decompose $H=K_1+V_1$ with $K_1$ in the Hermitian first-mode planes of $M_*$ and $V_1$ transverse. For all sufficiently small $u$, the transverse quadratic form $Q_\perp$ has a fixed positive lower bound per squared norm by Theorem 24.1, strict increase of $g_p$ at positive frequency, and the anti-Hermitian gap. The first-mode quadratic terms are exactly $Q_i(u)\|(K_1)_i\|_{D_u}^2$. Positivity of these weights and (25.2) follow by taking the exponent divided difference first and then the mean value in $v$ at positive cap or in $v^2$ at zero. The latter uses $g_p(v)=1/2+v^2/(24pp')+O(v^4)$. This gives a relative error in each actual gap and the exact zero at a tie.

The simultaneous sign flip of the modes kills the pure first-chaos cubic. Complete the square in $V_1$ using $Q_\perp$ and the cubic term quadratic in $K_1$ and linear in $V_1$. The optimal response $V_*(K_1)$ is quadratic and Hermitian by adjoint symmetry. The expansion on the radius $u$ has the form

$$
\widetilde F_u(H)=\sum_{i\in M_*}Q_i(u)\|(K_1)_i\|_{D_u}^2
 +Q_\perp(V_1-V_*(K_1))+\mathcal R_u(K_1)
 +O\!\left(u\|V_1-V_*(K_1)\|_{D_u}^2+u^5\right)
$$

with $\mathcal R_u$ the reduced quartic. The remaining cubic terms are bounded by a constant times $u\|V_1\|_{D_u}^2$ and quartic terms containing $V_1$ by a constant times $u^3\|V_1\|_{D_u}$. Use $2u^3\|V_1\|_{D_u}\le u\|V_1\|_{D_u}^2+u^5$ and $V_*=O(u^2)$ to obtain the remainder displayed above.

At the limit, (25.3) and $T=1+O(\|H\|_{D_u}^2)$ on the centered slice transfer the physical reduced quartic to $\mathcal R_u$, since the limiting quadratic form vanishes on $K_1$. The earlier signed quartic factorization applies to the saturated modes in the limiting system. Independent occupation phases permit only the singleton and pair mass terms. In the embedded chart, with spectator Gibbs power $S$ and active matrix $B$, its conditional gradient identity is $\nabla\Delta(S\otimes B)=S^{p-1}\otimes\nabla\Delta_{\rm active}(B)$ after signed occupation reordering. This identity makes the quadratic forcing orthogonal to corrections of zero weighted spectator trace. The commuting two-mode tensor-product response adds the singleton quartics, and the equal-odds CAR rotation gives the square of the sum of the two masses. These identities apply with lower-odds spectators and extend to zero cap by continuity of the transverse completion. The squared KMS norm of the first letter with observable coherence $x$ is $2\sqrt{a_*(1-a_*)}|x|^2$. Dividing the physical quartic by $\alpha_p(\beta_*)p^2$ and converting the squared masses yields $kP_G$ on $J$.

For the upper bound, choose a unit Hermitian $K_0$ with the desired squared masses supported in $J$. Take $H=tK_0+t^2V_*(K_0)$ with $t>0$ determined by $t^2+t^4\|V_*(K_0)\|_{D_u}^2=u^2$. Then $t/u\to1$. Conversely, for any sequence with bounded scaled deficit, the transverse excess and the nonnegative penalty sum in the expansion are $O(u^4)$ since the reduced quartic is uniformly $O(u^4)$. In particular $\|V_1\|_{D_u}=O(u^2)$ and a coordinate with $\eta_i=\infty$ loses its normalized mass. Passing to a subsequence of masses gives total mass one on $J$. Dropping the nonnegative transverse excess and retaining the finite penalties gives the lower bound, and the trial inputs give attainment in the limit.

For an exact complex minimizer, the expansion gives a value $O(u^4)$. If $Q$ is the full quadratic term, then $\widetilde F_u=Q+O(u^3)$ and $\mathrm d\widetilde F_u(H)[H]=2Q+O(u^3)$. Hence the sphere multiplier is $O(u)$. Write $H=X_0+Z_0$ with $X_0$ Hermitian and $Z_0$ anti-Hermitian in the centered slice. Adjoint symmetry gives zero derivative in $Z_0$ at $X_0$, and integration along $X_0+tZ_0$ gives $\mathrm d\widetilde F_u(H)[Z_0]\ge c_0\|Z_0\|_{D_u}^2$ for some fixed $c_0>0$ by the uniform anti-Hermitian Hessian gap. Stationarity and orthogonality bound the same derivative by $O(u)\|Z_0\|_{D_u}^2$, forcing $Z_0=0$. Uniform norm equivalence gives $I+H>0$. The positive limit in (25.1) and $T=1+O(u^2)$ uniformly on the Hermitian sphere now give the physical minimum from (25.3). $\square$

**Corollary 25.2 (physical observable amplitudes at a fixed external cap).** Fix $1<s<2$ and an external cap $b>0$. Let the actual log odds be $b_i=b-\epsilon^2 h_i$ with fixed finite $h_i\ge0$. In the actual centered observable chart fix the degree-one component of $X-I$ to be $\epsilon V$ with $V$ given by

$$
V=\sum_i(z_iU_i+\overline{z_i}U_i^\ast),\qquad \sum_i|z_i|^2=1.
$$

The local minimum of $\Delta_{s,b}(X)$ over Hermitian corrections in degrees at least two is attained. Divided by $\epsilon^4$, it converges uniformly in the amplitudes to

$$
\sum_i\lambda_i w_i+a(s,b)P_G(w),\quad w_i=|z_i|^2,\quad
\lambda_i=h_i\,e_s^{\rm coh}(b)\frac{g_s'(b)}{g_s(b)},\quad
e_s^{\rm coh}(b)=\frac{ss'}2\frac{c(c^{s-1}-1)}{(1+c^s)(c-1)},\quad c=e^{b/s}.
\tag{25.4}
$$

Here $G$ uses all modes and the cap stays at $b$ even when all actual odds are smaller. The minimum over amplitudes converges to the minimum of (25.4), and every minimizing mass vector gives an asymptotically minimizing physical curve.

Proof. By (24.2) and the one-mode KMS norm, the energy coefficient per squared coherence at actual odds $v$ is $e_s^{\rm coh}(v)$. Equation (24.1) gives the exact deficit coefficient $e_s^{\rm coh}(v)[1-g_s(v)/g_s(b)]$, whose first term at $v=b_i$ is $\epsilon^2\lambda_i$. The mixed first-to-transverse quadratic form vanishes throughout. In actual centered Wick coordinates the transverse gradient is analytic in $\epsilon^2$, first coordinates and transverse coordinates. Its positive transverse Hessian at Gibbs gives a unique local minimizing graph by the implicit function theorem. A fixed small transverse ball suffices by strict convexity near Gibbs. The graph starts at order $\epsilon^2$, with leading term the equal-odds quadratic response. Compactness of the unit amplitude sphere gives uniform remainders. Completing the equal-odds square as above gives (25.4). $\square$

### 25.1. Graph optimization and scope

Both formulas use the existing weighted graph objective and its independent-support minimum. An independent set consists of pairwise commuting modes. On a fixed nonempty independent set $S$, for penalties $\lambda_i$ and quartic scale $a>0$, the unique restricted optimum is $w_i=(\nu-\lambda_i)_+/(2a)$ with $\sum_{i\in S}(\nu-\lambda_i)_+=2a$. This follows from the constrained first-order conditions. Taking the least value over independent sets gives the full minimum. [WuQuarticGraph.objective and independent_support_minimum](https://github.com/the-omega-institute/trureturing/blob/484700878a6edd7bbe040a44bc837821fd0be47d/D5/S3/Quantum/Semigroups/WuQuarticGraph.lean#L204)

For two modes write $a=a(s,b)$ and $\delta=\lambda_2-\lambda_1\ge0$. In the strict intermediate gap $0<\delta<2a$, the commuting pair has $w_2=1/2-\delta/(4a)$ and value $a/2+(\lambda_1+\lambda_2)/2-\delta^2/(8a)$, strictly below the CAR value $a+\lambda_1$ at $w_2=0$. For $\delta\ge2a$ both limiting optima concentrate on the lower-penalty mode. At zero gap the commuting optimum splits equally and every CAR mass vector minimizes. The threshold $2a$ concerns the limiting profile.

The exact-radius argument for fixed distinct exponents, including heterogeneous limiting odds, infinite penalties and the complex minimization, is credited to `wu-ranktwo-full-euler-20261123/near-degenerate-temperature/proof.txt`. The equal-odds signed factorization and endpoint derivative are from `wu-parity-orbit/signed-spin-local-quartic-factorization.txt`. Theorem 25.1 combines them through the regular exponent divided difference, with the penalties expressed in the actual odds. The fixed external cap calculation uses `wu-first-chaos-detuning-proof.txt` and its independent `wu-first-chaos-detuning-20261130/audit.txt`. The independent `wu-first-chaos-coalescing-20261130/review-result.txt` checked the joint limit and physical coefficient against Wu v1. These are ordinary proofs on shrinking centered neighborhoods for fixed finite systems. Formal coverage of the new limits and the unrestricted same-side inequalities of Conjecture 3.14 and Remark 3.15 remain outstanding. [Wu v1, Conjecture 3.14 and Remark 3.15][wu]

## 追加锚（本行以下为增补区）

## 26. A mode-count-independent mixed Gibbs neighborhood for CAR

Use the physical conventions of §24, with the actual degree generator $L$ and the Gibbs density $D$ at the actual log odds. Write $\Delta=\Delta_{s,\beta}=E_s-\alpha_s(\beta)\operatorname{Ent}_s$ for the deficit in Wu's (3.54) with the original cap coefficient (3.55). Put $\eta=2/(1+e^{\beta/2})$. We work in the Gibbs-mean-one section $X=I+H$, $\operatorname{Tr}(DH)=0$. Both terms of $\Delta$ are homogeneous of degree $s$ in $X$ under positive scaling, so this chart describes a relative neighborhood of the Gibbs ray. [Wu v1, (3.54)–(3.55)][wu]

**Theorem 26.1 (uniform mixed Gibbs neighborhood at equal CAR odds).** Fix $1<s<2$ and $0\le\beta<\infty$. In every finite CAR system with at least one mode and with all actual log odds equal to $\beta$, there is a radius $\delta(s,\beta)>0$, independent of the number of modes, with the following property. Let $H$ be any complex Hermitian matrix with $\operatorname{Tr}(DH)=0$ and $\|H\|_{\mathrm{op}}\le\delta(s,\beta)$. After a passive CAR rotation, the Wick degree-one part of $H$ is $V=vU_j+\overline v U_j^\ast$ in a single actual mode. There is a one-mode Gibbs-centered occupation correction $W_*(v)=O(|v|^2)$ with $X_*=I+V+W_*(v)$ such that, in the rotated coordinates,

$$
\Delta(X)\ge \frac{a(s,\beta)}{2}|v|^4+\frac{\eta}{4}E_\perp,
\qquad
E_\perp=E_s^{(2)}(X-X_*).
\tag{26.1}
$$

Here $a(s,\beta)>0$ is the optimized physical one-mode quartic given in §25. In particular the deficit is strictly positive for $H\ne0$. The same estimate and radius work for any exchange-sign pattern and any actual odds in $[0,\beta]$ when the entire first part already lies on a single cap-saturating mode.

Proof. We first estimate the energy and entropy remainders at an arbitrary active point and then choose the point whose transverse derivative vanishes. Let $X_0=I+H_0$ belong to the algebra generated by a specified set of $m$ modes. Let $Z=X-X_0$ be Hermitian and supported in degrees at least two. Set $r=s-1$, $A=D^{1/s}$, $G=A^{1/2}$, $M_0=GX_0G$ and $Y=GZG$. Suppose $\max(\|H_0\|_{\mathrm{op}},\|X-I\|_{\mathrm{op}})\le\tau\le1/16$. The two endpoints and their entire segment in the $M$ chart lie between $(1-\tau)A$ and $(1+\tau)A$.

For each corrected lowering jump $J_j$ of §24.2, put $c=e^{\beta_j/s}$, $a_j=(1+e^{\beta_j})^{-1}$ and $F_j(M)=J_jM-cMJ_j$. The paired physical rates are $2a_j$ and $2a_jc^s$. By (24.4), the contribution of the pair to $E_s(X)$ is

$$
\int_0^\infty
 \operatorname{Tr}\bigl(F_j(M)^\ast(cM+tI)^{-1}F_j(M)(M+tI)^{-1}\bigr)\,d\mu_j(t),
\qquad
d\mu_j(t)=\frac{ss'}4\,2a_j\frac{\sin(\pi r)}{\pi}\,t^r\,dt .
\tag{26.2}
$$

At fixed $j,t$ let $P=(cM_0+tI)^{-1}$, $Q=(M_0+tI)^{-1}$, $S=cP^{1/2}YP^{1/2}$, $T=Q^{1/2}YQ^{1/2}$, $B=P^{1/2}F_j(M_0)Q^{1/2}$ and $C=P^{1/2}F_j(Y)Q^{1/2}$. The trace at $M=M_0+Y$ is $\operatorname{Tr}((B+C)^\ast R_S(B+C)R_T)$, where $R_S=(I+S)^{-1}$ and $R_T=(I+T)^{-1}$. Relative order gives $\|S\|_{\mathrm{op}},\|T\|_{\mathrm{op}}\le d=2\tau/(1-\tau)\le1/4$. The constant and linear terms are

$$
 \operatorname{Tr}B^\ast B,\qquad
 2\operatorname{Re}\operatorname{Tr}B^\ast C
  -\operatorname{Tr}B^\ast S B-\operatorname{Tr}B^\ast B T .
$$

With $\|\cdot\|_2$ the Hilbert–Schmidt norm, the $C$-only term is at least $(1+d)^{-2}\|C\|_2^2$. For the mixed term use $R_S C R_T-C=(R_S-I)C R_T+C(R_T-I)$, $\|R_S\|_{\mathrm{op}},\|R_T\|_{\mathrm{op}}\le4/3$ and $\|R_S-I\|_2\le(4/3)\|S\|_2$ with the same estimate for $T$. The mixed remainder is bounded below by $-4\|B\|_{\mathrm{op}}\|C\|_2(\|S\|_2+\|T\|_2)$. In the pure $B$ remainder the terms with $R_S-I+S=S^2R_S$ and $R_T-I+T=T^2R_T$ are nonnegative. The remaining product of $R_S-I$ and $R_T-I$ costs at most $\|B\|_{\mathrm{op}}^2(\|S\|_2^2+\|T\|_2^2)$ by the Hilbert–Schmidt inequality and $2xy\le x^2+y^2$.

The identity $J_j A^{1/2}=\sqrt c\,A^{1/2}J_j$ now gives

$$
F_j(M_0)=\sqrt c\, A^{1/2}[J_j,H_0]A^{1/2},
\qquad \|B\|_{\mathrm{op}}\le \frac{d_j}{1-\tau},
\qquad d_j=\|[J_j,H_0]\|_{\mathrm{op}} .
$$

Indeed, $M_0\ge(1-\tau)A$ bounds the operator norms of $P^{1/2}A^{1/2}$ and $A^{1/2}Q^{1/2}$ by $[c(1-\tau)]^{-1/2}$ and $(1-\tau)^{-1/2}$. Corrected spectator jumps commute with the entire active algebra by §24.2. Each lowering jump has operator norm one, so $\sum_j d_j^2\le4m\tau^2$.

Put $A_E=\sum_j\int\|C\|_2^2\,d\mu_j$ and $D_E=\sum_j\int [d_j/(1-\tau)]^2(\|S\|_2^2+\|T\|_2^2)\,d\mu_j$. The integral of $\|T\|_2^2$ with the weight $\sin(\pi r)t^r\,dt/\pi$ is the derivative metric $Q_{M_0}^r(Y)$ of §24.2. In the left integral set $t=ct'$ to get $c^sQ_{M_0}^r(Y)$. Since $a_j(1+c^s)=1$ for each actual temperature,

$$
D_E=\frac{ss'}2\,\frac{\sum_j d_j^2}{(1-\tau)^2}Q_{M_0}^r(Y).
$$

The literal derivatives of (26.2) are integrable. At zero the faithful resolvents are bounded, and at infinity the weighted trace and differentiated terms are $O(t^{r-2})$. Integrating the subtracted trace and using Cauchy–Schwarz gives

$$
R_E:=E_s(X)-E_s(X_0)-\mathrm d E_s(X_0)[Z]
 \ge (1+d)^{-2}A_E-4\sqrt{2A_E D_E}-D_E .
$$

The relative comparison of both resolvents as in (24.4) bounds $A_E$ between $(1+\tau)^{s-2}E$ and $(1-\tau)^{s-2}E$, where $E=E_s^{(2)}(Z)$. Also $Q_{M_0}^r(Y)\le(1-\tau)^{s-2}Q_A^r(Y)$ and $Q_A^r(Y)\le2E/(ss')$ by the degree bound in (24.2). With $h=\sqrt m\,\tau$, this gives $D_E\le 4h^2(1-\tau)^{s-4}E\le5h^2E$ and $A_E\le(16/15)E$. The bounds $(1+d)^{-2}\ge1-2d$, $(1+\tau)^{s-2}\ge1-\tau$ and $d\le32\tau/15$ give $(1+d)^{-2}(1+\tau)^{s-2}\ge1-6\tau$. We obtain

$$
R_E\ge (1-6\tau-14h-5h^2)E\ge (1-21h)E
\quad\text{for }h\le1/16 .
$$

For the entropy remainder $R_H=\operatorname{Ent}_s(X)-\operatorname{Ent}_s(X_0)-\mathrm d\operatorname{Ent}_s(X_0)[Z]$, integrate the exact Hessian (24.5) along $M_0+uY$, $0\le u\le1$, with weight $1-u$. The mass term is nonpositive. At $A$ the mass derivative vanishes by centering, so $\mathcal K_A(Y)=2\operatorname{Ent}_s^{(2)}(Z)$. By (24.3), with $c_\pm=1\pm\tau$,

$$
R_H\le \frac{c_+^r}{c_-}\operatorname{Ent}_s^{(2)}(Z)
        +\frac{s^2}{2}\log(c_+/c_-)\,c_-^{s-2}Q_A^r(Y).
$$

The Bohr gap gives $\alpha_s(\beta)\operatorname{Ent}_s^{(2)}(Z)\le(1-\eta/2)E$. Use $\alpha_s(\beta)\le1/2$, $c_+^r/c_-\le1+8\tau/3$, $\log(c_+/c_-)\le7\tau/3$, and $c_-^{s-2}\le4/3$ to bound $\alpha_s(\beta)R_H$ by $(1-\eta/2+(38/9)\tau)E$. Therefore

$$
\Delta(X)-\Delta(X_0)-\mathrm d\Delta(X_0)[Z]
 \ge [\eta/2-21h-(38/9)\tau]E
 \ge\frac{\eta}{4}E
 \quad\text{if }h\le\eta/128 .
\tag{26.3}
$$

We next give the exact active derivative used here and in §27. Place the active modes $I$ first by a signed occupation permutation. Its diagonal sign is $(-1)$ to the power $\sum n_i n_j$ over inverted pairs with negative exchange sign, where $n_i$ is the occupation bit. This implements the triangular Wick convention in the new order. The active algebra acts as full matrices tensored with spectator identity, and $D=D_I\otimes D_S$. Gibbs partial expectation $\mathbb E_I$ with spectator weight $D_S$ fixes active words and kills words with spectator letters. A spectator off-diagonal letter gives an off-diagonal matrix entry in that bit, and spectator diagonal letters have zero Gibbs mean by centering and factorization. Thus $\mathbb E_I$ preserves degree, commutes with the degree generator under restriction, and identifies the embedded generator on the active algebra with $L_I$.

At an active point write $X_0=X_I\otimes I$ and $M_0=B_I\otimes A_S$, where $B_I=G_I X_I G_I$, $G_I=D_I^{1/(2s)}$ and $A_S=D_S^{1/s}$. On a diagonal spectator block where $A_S$ has eigenvalue $a$, the derivative of $M_0^q$ in $Y=GZG$ is $a^q\,\mathrm d(x^q)_{B_I}[G_I Z_{aa}G_I]$ by scaling the divided difference. Off-diagonal spectator blocks have zero trace against spectator-diagonal multipliers. In the energy derivative, the derivative of $M_0^{s-1}$ pairs with $G_I L_I(X_I)G_I\otimes A_S$, and the derivative of $L(X_0)$ pairs after sandwiching with $B_I^{s-1}\otimes A_S^{s-1}$. Both have block weight $a^s$. In the entropy derivative the full multiplier is $\log(M_0^s)-\log D-\log(\operatorname{Tr}M_0^s)I$. Since $A_S^s=D_S$ and $\operatorname{Tr}M_0^s=\operatorname{Tr}B_I^s$, this multiplier is the active multiplier tensored with identity. The entropy derivative also has block weight $a^s$, including the mass normalization. The values themselves reduce by $\operatorname{Tr}D_S=1$ and cancellation of the spectator logarithm. In particular,

$$
\Delta(X_0)=\Delta_I(X_I),\qquad
\mathrm d\Delta(X_0)[Z]=\mathrm d\Delta_I(X_I)[\mathbb E_I Z].
\tag{26.4}
$$

Here $\Delta_I$ uses the same cap $\beta$.

On a single active mode at the cap, the centered occupation Hessian is positive by (24.1) and the cross Hessian with the coherence vanishes. The analytic implicit function theorem gives the exact stationary occupation correction $`W_*(v)=O(|v|^2)`$ at prescribed $v$. The one-mode quartic of §25 gives $`\Delta(X_*)\ge a(s,\beta)|v|^4/2`$ for $|v|\le\rho(s,\beta)$ after shrinking $\rho$ to ensure $`\|X_*-I\|_{\mathrm{op}}\le2|v|`$. This uses the tracial quartic when $\beta=0$. If $`Z=X-X_*`$ has no first part, $\mathbb E_I Z$ is a centered occupation and (26.4) makes its derivative zero.

In equal-odds CAR, the passive exterior lift of a one-particle $U(n)$ rotation preserves total occupation and parity $P$. It preserves $D$ and mixes all corrected jumps $J_j=-U_j P$ unitarily. The adjoints mix conjugately and the paired rates are equal for all modes. Thus the degree generator and Gibbs sandwich commute with conjugation, and the deficit is invariant. Conjugation preserves each Wick degree, so the first part can be rotated into one mode. Its norm $|v|$ is at most $\|H\|_{\mathrm{op}}$ because it is the odd part of $\mathbb E_{\{j\}}H$. Taking the odd part by $(Y-(I-2N_j)Y(I-2N_j))/2$ is a contraction, as is Gibbs partial expectation on Hermitian operators. This norm argument also applies when the first part initially lies on a single cap-saturating mode in a signed system. Choose $\delta(s,\beta)=\min(\rho(s,\beta),\eta/256)$. Both endpoints then meet (26.3) with $m=1$ and $`Z=X-X_*`$ lies in degrees at least two. Equations (26.3) and (26.4) prove (26.1). If $v=0$ the active correction vanishes and (24.2) is positive on every nonzero transverse direction. This proves strictness. $\square$

## 27. Uniform Gibbs neighborhoods for fixed signed quotients with CAR classes

**Theorem 27.1 (uniformity over arbitrary CAR class multiplicities).** Fix $1<s<2$, a finite cap $0\le\beta<\infty$, and $k\ge1$ classes with fixed log odds $b_\ell\in[0,\beta]$ and arbitrary fixed symmetric exchange signs $\varepsilon_{\ell m}\in\{-1,1\}$ across distinct classes. Within class $\ell$ all exchange signs are negative and every mode has actual log odds $b_\ell$. Each class is nonempty and its finite multiplicity may be arbitrary. The class temperatures may be distinct. There exists a $\delta>0$, depending only on $s,\beta$ and the fixed quotient data, such that every complex Hermitian $X=I+H$ with $\operatorname{Tr}(DH)=0$ and $\|H\|_{\mathrm{op}}\le\delta$ satisfies Wu's (3.54) with coefficient (3.55), strictly for $H\ne0$. After compression to one actual representative per class, its deficit satisfies

$$
\Delta(X)\ge\Delta_I\bigl(I+V+W_*(V)\bigr)
               +\frac{\eta}{4}E_s^{(2)}(X-X_0),
\qquad X_0=(I+V+W_*(V))\otimes I .
\tag{27.1}
$$

Here $V$ is the compressed first part on the fixed $k$-mode active system and $`W_*(V)`$ is the local stationary correction in degrees at least two. The active deficit is positive for small nonzero $V$. [Wu v1, (3.54)–(3.55)][wu]

Proof. In class order let $Q_\ell=\sum_{j\in\ell}N_j$, $P_\ell=(-1)^{Q_\ell}$, and $d_{\ell j}$ be the normalized CAR lowering operator on the exterior space of class $\ell$ alone. In the triangular realization one has, for $j$ in class $\ell$,

$$
U_j=d_{\ell j}\prod_{m<\ell:\,\varepsilon_{m\ell}=-1}P_m,\qquad
J_j=-d_{\ell j}P_\ell\prod_{m>\ell:\,\varepsilon_{m\ell}=-1}P_m .
$$

The correction on the active class is $P_\ell(I-2N_j)$, and $d_{\ell j}(I-2N_j)=-d_{\ell j}$. The earlier outside parities cancel and each negatively signed later class contributes its whole parity. A passive exterior rotation in class $\ell$ preserves $Q_\ell,P_\ell$ and the Gibbs density with weight $e^{b_\ell Q_\ell}$. It mixes the actual $U_j$ and $J_j$ of that class by the same unitary, rotates their adjoints conjugately and fixes the other classes' operators. The two rate sums are invariant because both rates are constant within the class. Thus these rotations preserve the original Gibbs state and deficit and commute with $L$. Independent rotations within the classes compress the Hermitian first part to one representative per class. As in §26, each representative component is the odd part of its Gibbs partial expectation and has norm at most $\|H\|_{\mathrm{op}}$. Hence $\|V\|_{\mathrm{op}}\le k\|H\|_{\mathrm{op}}$.

On the active system write $X_I=I+V+W$ with centered $W$ in degrees at least two. Analyticity on positive matrices, the positive transverse Hessian and the vanishing cross Hessian from (24.1) yield the analytic branch $`W_*(V)`$ solving the exact transverse stationary equation, with $`W_*(0)=0`$ and $`\mathrm dW_*(0)=0`$. The transverse Hessian stays positive nearby, so the branch is the strict local minimizer for each $V$. Independent occupation phases and uniqueness of the branch make the reduced value analytic in $u_j=|v_j|^2$, where $v_j$ is the active coherence. Its linear cost in $u_j$ is positive when $b_j<\beta$ by strict increase of $g_s$, and vanishes at $b_j=\beta$. On the slice of saturated coordinates the first nonzero term is the finite signed quartic of §25, with the tracial value at $\beta=0$,

$$
a(s,\beta)\left(\sum_{j:\,b_j=\beta}u_j^2+
      2\sum_{i<j:\,b_i=b_j=\beta,\,\varepsilon_{ij}=-1}u_i u_j\right).
$$

The saturated calculation permits lower-odds spectators by (26.4), as in the signed factorization recalled in §25. On the saturated slice the remaining terms are $O((\sum_{\mathrm{sat}}u_j)^3)$ and the displayed quartic bounds the squared sum of the saturated masses from below by a positive fixed multiple. Off the slice, the error beyond the unsaturated linear cost is $O((\sum_{\mathrm{unsat}}u_j)(\sum_j u_j))$ by analyticity. This is absorbed by the unsaturated cost for small $V$. The same reasoning with only the linear cost applies when there are no saturated modes. Therefore the active optimized value is strictly positive for small $V\ne0$.

Order the $k$ representatives first and lift the optimizer. Equation (26.4) gives exact stationarity against $Z=X-X_0$, since it has zero first part and Gibbs mean, and $\mathbb E_I Z$ is an active transverse direction. In (26.3) only the $m=k$ active jumps enter $\sum_j d_j^2$. Shrink a fixed $\rho>0$ so that $`\|V+W_*(V)\|_{\mathrm{op}}\le2\|V\|_{\mathrm{op}}`$ for $\|V\|_{\mathrm{op}}\le\rho$, with the active strictness there. Taking $0<\delta<\min(\rho/k,\eta/(256 k^{3/2}))$ ensures $\sqrt{k}\,\tau\le\eta/128$ and proves (27.1). If $V=0$ then $X_0=I$ and (24.2) gives strictness for $X\ne I$. Positive scaling transfers the result to the Gibbs ray. $\square$

### 27.1. Proof sources and scope

Section 24 supplies the physical rate-paired energy, the relative entropy curvature bound and the weighted Bohr gap. The optimized one-mode quartic and its tracial limit come from `wu-first-chaos-one-mode-quartic-proof.txt` and §25. The exact Gibbs partial derivative and the active signed quartic use `wu-first-chaos-signed-quartic-proof.txt` and `wu-parity-orbit/signed-spin-local-quartic-factorization.txt`, including the saturated slice with lower-odds spectators.

The mixed CAR proof is from `wu-car-uniform-mixed-gibbs-proof.txt` at SHA-256 `c04e28a61906a8897f9aaca17ce966260751144539301c1cfc80962807a2f55e`. The independent architecture and tests reviews recorded in `wu-car-uniform-audit-result.txt` approved the analytic argument and replayed finite complex matrix cases. The fixed quotient proof is from `wu-car-quotient-uniform-gibbs-proof.txt` at SHA-256 `30250854819730f954c44399574931d07f66c3624ebbd36b19a8d31e3e2ac59c`, with separate independent approval in `wu-car-quotient-audit-20261130/review-result.txt` for the physical range $0\le b_\ell\le\beta$. The uniformity follows from the analytic estimates for arbitrary finite multiplicities. At the tracial endpoint, earlier literature has stronger results. [Carlen–Lieb](https://arxiv.org/abs/hep-th/9209053)

These ordinary proofs concern relative Gibbs neighborhoods for the original Wu v1 (3.54)–(3.55) at $1<s<2$. The radius in (27.1) depends on the fixed quotient. Uniform estimates for arbitrary increasing quotient count, the unrestricted inequality, and formal coverage of these proofs remain outstanding. [Wu v1, Remark 3.15][wu]

## 追加锚（本行以下为增补区）

## 28. Conjugate-exponent Gibbs neighborhoods and cubic high-charge obstructions

Use the faithful Gibbs density $D$, the corrected jumps, the degree generator and the deficit of the finite signed-spin system in §24 at a common external cap $\beta$. Set $s'=s/(s-1)$, $r=s-1$, $A=D^{1/s}$ and $M=A^{1/2}XA^{1/2}$. The Gibbs-mean-one chart uses $\operatorname{Tr}(DX)=1$. [Wu v1, (3.54)–(3.55)][wu]

**Theorem 28.1 (exact conjugate-exponent transfer).** For every $s>1$ and every positive semidefinite $X$ define the positive semidefinite observable

$$
X^\vee=D^{-1/(2s')}M^{s-1}D^{-1/(2s')}.
$$

Then $E_s(X)=E_{s'}(X^\vee)$, $\operatorname{Ent}_s(X)=\operatorname{Ent}_{s'}(X^\vee)$ and $\Delta_{s,\beta}(X)=\Delta_{s',\beta}(X^\vee)$.

Proof. The actual sandwich at $s'$ is $M^r$, and $(M^r)^{s'}=M^s$. Hence the entropy trace and its mass correction are identical, with positive powers and $x\log x$ extended continuously to zero. The hyperbolic formula in §24 gives $g_s(\beta)=g_{s'}(\beta)$, including its tracial limit. For a corrected lowering jump $J_j$ with actual odds $b_j$, put $c=e^{b_j/s}$ and $q_j=(1+e^{b_j})^{-1}$. The entrywise paired energy formula in the proof of Lemma 24.3 holds for $s>1$ by expansion of the two dissipators. In an eigenbasis of $M$ the contribution of the pair is

$$
\frac{ss'}4\,2q_j\sum_{i,k}|(J_j)_{ik}|^2
  \bigl(\lambda_k^r-c^r\lambda_i^r\bigr)(\lambda_k-c\lambda_i).
$$

At $s'$ the physical rates $2q_j$ and $2q_je^{b_j}$ are unchanged and the frequency multiplier is $e^{b_j/s'}=c^r$. The same basis diagonalizes $M^r$ and the two factors are interchanged because $r(s'-1)=1$. This argument allows repeated eigenvalues, arbitrary complex frames and every physical sign pattern. $\square$

**Theorem 28.2 (uniform Gibbs neighborhood for bounded Bohr band).** Use the equal-odds CAR family of Theorem 26.1 or the fixed signed quotient of Theorem 27.1. Fix $s>2$. There is a positive $c_*$ depending only on $s$ and the respective fixed temperature and quotient data such that the following holds for every finite multiplicity and every $B\ge0$. Suppose $X=I+H$ with $H$ Hermitian, $\operatorname{Tr}(DH)=0$, and $H_{ik}=0$ in a $D$-eigenbasis whenever $|\log d_i-\log d_k|>B$. Then $\Delta_{s,\beta}(X)\ge0$, strictly for $H\ne0$, if

$$
\|H\|_{\mathrm{op}}\le c_*e^{-B\theta_s},
\qquad
\theta_s=
\begin{cases}
(s-2)/(2s),&s\text{ integral},\\
\lfloor s-1\rfloor/(2s),&s\text{ nonintegral}.
\end{cases}
\tag{28.1}
$$

In particular, at $s=3$ the radius is $c_*e^{-B/6}$. Under the same hypotheses, a perturbation supported in Wick degrees at most $d_0$ can take $B=d_0\beta$.

Proof. Write $\delta=\|H\|_{\mathrm{op}}$. For unit vectors $u,v$ the scalar coefficient of $D^{iz}HD^{-iz}$ is an entire finite sum of exponentials with real frequencies in $[-B,B]$. Its real-axis modulus is at most $\delta$ by unitarity. Multiply it by $e^{iBz}$ in the upper half-plane and by $e^{-iBz}$ in the lower half-plane. Each resulting sum is bounded analytic in its half-plane, with boundary modulus at most $\delta$, so the half-plane maximum principle gives that bound inside. Evaluate at $z=-it$ and take the supremum to get $\|D^tHD^{-t}\|_{\mathrm{op}}\le e^{B|t|}\delta$ for real $t$.

For a positive integer $m$, multiplication in increasing $j$ gives

$$
A^{-m/2}M^m A^{-m/2}
 =\prod_{j=1}^m A^{j-(m+1)/2} X A^{-j+(m+1)/2}.
\tag{28.2}
$$

Each factor differs from $I$ in operator norm by at most $\delta e^{B(m-1)/(2s)}$. Expansion of the ordered product bounds its distance from $I$ by $(1+\delta e^{B(m-1)/(2s)})^m-1$. If $r=s-1$ is integral then $X^\vee$ is the left side for $m=r$. At $s=3$ the bound is $2d+d^2$ with $d=\delta e^{B/6}$.

If $r$ is nonintegral, let $k=\lfloor r\rfloor$ and $e=(1+\delta e^{Bk/(2s)})^{k+1}-1$. Take $c_*<1$ small enough that $e<1$ and $X>0$. For $F(z)=M^z A^{-z}$, the Gram matrix at $z=m/2$ is the left side of (28.2). Thus at $m=k,k+1$ the Gram matrices lie between $(1-e)I$ and $(1+e)I$. On the boundary lines $\operatorname{Re}z=m/2$ the norms of $F$ and $F^{-1}$ are at most $\sqrt{1+e}$ and $(1-e)^{-1/2}$, respectively, since the imaginary powers act by left and right unitaries. This factorization also bounds both functions on the closed strip for each finite system. Apply the three-lines theorem to matrix coefficients of the analytic functions $F$ and $F^{-1}=A^z M^{-z}$. The same two norm bounds at $z=r/2$ give $(1-e)I\le X^\vee=F(r/2)^\ast F(r/2)\le(1+e)I$.

In either case, if $\|X^\vee-I\|_{\mathrm{op}}\le e<1$ then $\nu=\operatorname{Tr}(DX^\vee)$ belongs to $[1-e,1+e]$ and $\|X^\vee/\nu-I\|_{\mathrm{op}}\le 2e/(1-e)$. Reduce $c_*$ so that this last bound falls within the corresponding radius in Theorem 26.1 or 27.1 at $s'\in(1,2)$. By Theorem 28.1 and homogeneity the original deficit is nonnegative. A scalar $X^\vee$ would give $M^r$ proportional to $A^r$, which forces $X$ scalar and then $X=I$ by centering. Hence the transferred inequality is strict away from $I$. The Wick-band claim follows from the charge bound in §24.1. $\square$

**Proposition 28.3 (sharp band dependence of the dual radius at integer exponents).** Fix $\beta>0$ and $s>2$. On $n$ equal-odds CAR modes take $H$ to be the Hermitian transition between the fully occupied and vacuum vectors, with a choice of phase giving matrix entry $1$. Then $X=I+\delta H$ is faithful and Gibbs-mean one for $0<\delta<1$, and $\|H\|_{\mathrm{op}}=1$. Let $B=n\beta$ and $a=e^{-B/s}$. For every fixed relative radius $R<\infty$, keeping $\|X^\vee/\operatorname{Tr}(DX^\vee)-I\|_{\mathrm{op}}\le R$ in this family requires $\delta=O_{s,R}(e^{-B(s-2)/(2s)})$. At $\delta=\kappa a^{(s-2)/2}$ with fixed $\kappa>0$, the normalized dual block converges, in the stated occupation order, to

$$
\begin{pmatrix}1&\kappa\\\kappa&1+\kappa^2\end{pmatrix}.
\tag{28.3}
$$

In particular (28.1) has the matching exponential scale for the dual map at integer $s\ge3$.

Proof. The product of the raising letters gives this transition up to sign by Proposition 24.2. Divide the embedded block by the larger Gibbs level of $A$. The result is $C=\left(\begin{smallmatrix}1&\delta\sqrt a\\\delta\sqrt a&a\end{smallmatrix}\right)$, whose gap is $g=\sqrt{(1-a)^2+4\delta^2a}$. The larger eigenvalue $\lambda_+$ is at least $1$. Its eigenprojection has low-coordinate weight $2\delta^2a/[g(g+1-a)]\ge\delta^2a/(1+a)$ since $g\le1+a$. Therefore $(X^\vee)_{\rm lo,lo}\ge \delta^2a^{1-r}/(1+a)$. The Gibbs mean satisfies

$$
\nu=\operatorname{Tr}(A M^r)\le(\operatorname{Tr}A^s)^{1/s}(\operatorname{Tr}M^s)^{1/s'}
 \le(1+\delta)^r.
$$

Here the first bound is Schatten Hölder. The second uses the eigenvalue comparison from $M\le(1+\delta)A$. Combining gives the necessary radius and divergence at any fixed $\delta>0$ as $B\to\infty$.

At the critical scaling the eigenvalues satisfy $\lambda_+\to1$ and $\lambda_-/a\to1$, the latter by $\det C=a(1-\delta^2)$. The low-coordinate weight is asymptotic to $\delta^2a=\kappa^2a^r$. Its contribution after the dual sandwich to the low diagonal tends to $\kappa^2$, and the small eigenvalue contributes $1$. The high diagonal tends to $1$. The off-diagonal of $C^r$ equals $\delta\sqrt a\,(\lambda_+^r-\lambda_-^r)/g$, so after the sandwich it tends to $\kappa$. Also $\operatorname{Tr}M^s\le(1+\delta)\nu$ by positivity of $M^r$ and $M\le(1+\delta)A$, and $\operatorname{Tr}M^s\ge(1-\delta)^s$ by eigenvalue comparison. The two bounds on $\nu$ tend to $1$. This proves (28.3). $\square$

**Proposition 28.4 (physical cubic entropy Hessian in the extreme-occupation family).** In the family of Proposition 28.3 at $s=3$, let $P_{\rm hi},P_{\rm lo}$ be the fully occupied and vacuum projections, $d_{\rm hi}=\operatorname{Tr}(DP_{\rm hi})$, $a=e^{-n\beta/3}$ and $X_0=I+\delta H$. The direction $Z=P_{\rm lo}-a^3P_{\rm hi}$ is Gibbs centered and belongs to Wick degrees at least two. Write $p_{\rm hi}=1/(1+e^{-\beta})$ and $p_{\rm lo}=1-p_{\rm hi}$. For $n\ge2$,

$$
\begin{aligned}
\mathrm d^2\operatorname{Ent}_3(I)[Z,Z]&=9d_{\rm hi}(a^3+a^6),\\
\mathrm d^2\operatorname{Ent}_3(X_0)[Z,Z]
 &=18d_{\rm hi}\delta^2a^3\log(1/a)+O(d_{\rm hi}a^3),\\
E_3^{(2)}(Z)&=\frac92 n d_{\rm hi}(p_{\rm hi}a^3+p_{\rm lo}a^6).
\end{aligned}
\tag{28.4}
$$

The error is uniform for $0\le\delta\le\delta_0<1$ with fixed $\beta$. The Hessian ratio against Gibbs diverges at fixed $\delta>0$ and also at $\delta=n^{-1/4}$, where $X_0$ converges to $I$ in relative operator norm. In the same range of $\delta$ the ratio of the Hessian at $X_0$ to the Gibbs quadratic energy is $4\beta\delta^2/(3p_{\rm hi})+O(1/n)$.

Proof. The low Gibbs mass is $d_{\rm hi}a^3$, which gives centering. A diagonal direction expands in products of occupation letters, each centered local occupation having degree two, and centering removes degree zero. The off-diagonal part of $X_0$ has absolute Bohr charge $n\beta$, while the diagonal test direction $Z$ has charge zero. Differentiating the commuting entropy at $I$ gives $9\operatorname{Tr}(DZ^2)$ because $\operatorname{Tr}(DZ)=0$.

In the extreme block the sandwich of $X_0+tZ$, divided by $d_{\rm hi}^{1/3}$, is $C(t)=\left(\begin{smallmatrix}x&\delta\sqrt a\\\delta\sqrt a&ay\end{smallmatrix}\right)$ with $x=1-a^3t$ and $y=1+t$. All other blocks agree with the corresponding Gibbs levels. A small fixed interval of $t$ about zero keeps the block positive for $\delta\le\delta_0$. After cancelling the common $\log d_{\rm hi}$ terms the entropy before the global mass correction is

$$
3d_{\rm hi}\left[\sum_{\pm}\lambda_\pm^3\log\lambda_\pm-(C(t)^3)_{\rm lo,lo}\log a\right],
$$

where $\lambda_\pm$ are eigenvalues of $C(t)$. The low diagonal of $C(t)^3$ is $\delta^2a(x+2ay)+a^3y^3$, with second derivative $6a^3$ at $t=0$. The separated larger root is analytic near $a=0$, uniformly on a small fixed $t$ interval. Expanding its quadratic equation gives

$$
\lambda_+=x+\frac{\delta^2a}{x}+\delta^2a^2
 \left(\frac y{x^2}-\frac{\delta^2}{x^3}\right)+O(a^3)
$$

in $C^2$ in $t$. Since $x'= -a^3$ and $y$ is affine, $\lambda_+=1+O(a)$, $\lambda_+'=O(a^2)$ and $\lambda_+''=O(a^3)$. Thus the second derivative of its cubic logarithm is $O(a^3)$. The determinant identity yields $\lambda_-/a=(xy-\delta^2)/\lambda_+=1+t-\delta^2+O(a)$ in $C^2$, bounded away from zero there. Differentiating $\lambda_-^3\log\lambda_-$ twice at zero gives $a^3[6(1-\delta^2)\log a+O(1)]$ since $a|\log a|$ is bounded. Combining the two roots with the cubic diagonal gives the stated positive leading logarithm.

The mass $T(t)=\operatorname{Tr}M(t)^3$ equals $1+d_{\rm hi}[\operatorname{Tr}C(t)^3-1-a^3]$. The cubic trace gives $T(0)=1+O(d_{\rm hi}a)$, $T'(0)=O(d_{\rm hi}a^2)$ and $T''(0)=O(d_{\rm hi}a^3)$. Therefore the second derivative of $T\log T$ at zero is $(1+\log T)T''+(T')^2/T=O(d_{\rm hi}a^3)$ there. This retains the full mass-normalized Hessian in (28.4).

On the diagonal algebra, the generator is $2\sum_i(I-\mathbb E_i)$ where $\mathbb E_i$ averages the $i$th bit in its one-mode Gibbs law. For either extreme indicator its diagonal Dirichlet form is twice its mass times $n$ times the opposite occupation probability. The mixed Dirichlet term vanishes for $n\ge2$ since the extreme configurations differ in every bit and each summand changes only one. At zero charge, $B_3(0)=2$, so (24.2) gives $E_3^{(2)}(Z)=(9/4)\operatorname{Tr}(DZ LZ)$. This yields (28.4). Dividing by the Gibbs Hessian gives $2\delta^2\log(1/a)+O(1)$ and dividing by the Gibbs quadratic energy gives the claimed ratio since $\log(1/a)=n\beta/3$. $\square$

**Proposition 28.5 (cubic energy Bregman bound).** In any finite physical signed system at $s=3$, take $X_0=I+H_0$, $X=X_0+Z$ with $\max(\|H_0\|_{\mathrm{op}},\|X-I\|_{\mathrm{op}})\le\tau<1$ and Hermitian $Z$ supported in degrees at least two. Put $d_j=\|[J_j,H_0]\|_{\mathrm{op}}$ for the corrected lowering jumps. Then

$$
E_3(X)-E_3(X_0)-\mathrm dE_3(X_0)[Z]
\ge \left(1-\tau-\sqrt{2\sum_j d_j^2}\right)E_3^{(2)}(Z).
\tag{28.5}
$$

If $H_0$ is supported on one active mode, the factor is bounded below by $1-(1+2\sqrt2)\tau$ at all actual temperatures and charges.

Proof. Write $A=D^{1/3}$, $G=A^{1/2}$, $M_0=GX_0G$, $Y=GZG$ and $M=M_0+Y$. For mode $j$, put $c=e^{b_j/3}$, $q_j=(1+e^{b_j})^{-1}$ and $K_j=(9/8)2q_j$. Set $V_0=J_jM_0-cM_0J_j$ and $V_1=J_jY-cYJ_j$. The paired factorization at $s=3$ gives the contribution

$$
K_j\operatorname{Tr}\bigl((V_0+V_1)^\ast[cM(V_0+V_1)+(V_0+V_1)M]\bigr).
$$

The pure $V_0$ term is affine in $M$. Subtracting constant and linear terms leaves the pure $V_1$ term at $M$ and the two mixed trace terms $2K_j\operatorname{Re}\operatorname{Tr}(V_0^\ast(cYV_1+V_1Y))$. The pure $V_1$ term is at least $(1-\tau)K_j Q_j$ by $M\ge(1-\tau)A$, where $Q_j=c\|A^{1/2}V_1\|_2^2+\|V_1A^{1/2}\|_2^2$ and $\|\cdot\|_2$ is Hilbert–Schmidt. At Gibbs $J_jA-cAJ_j=0$, so $E_3^{(2)}(Z)=\sum_j K_j Q_j$.

Use $V_0=\sqrt{c}\,A^{1/2}[J_j,H_0]A^{1/2}$ and cyclicity in the two mixed traces. Hilbert–Schmidt Cauchy–Schwarz bounds their absolute values before the common factor $2K_j$ by $c^{3/2}d_j\|A^{1/2}Y\|_2\|V_1A^{1/2}\|_2$ and $\sqrt{c}d_j\|YA^{1/2}\|_2\|A^{1/2}V_1\|_2$, respectively. The two $Y$ norms agree by Hermiticity. Cauchy–Schwarz on the two terms gives $d_j\sqrt{1+c^3}\|A^{1/2}Y\|_2\sqrt{Q_j}$. Since $K_j(1+c^3)=9/4$, summation and a second Cauchy–Schwarz bound the loss by

$$
2\sqrt{E_3^{(2)}(Z)}
\sqrt{(9/4)\|A^{1/2}Y\|_2^2\sum_j d_j^2}.
$$

The power derivative gives $Q_A^2(Y)=2\|A^{1/2}Y\|_2^2$. The degree bound from (24.2) gives $Q_A^2(Y)\le (4/9)E_3^{(2)}(Z)$, yielding (28.5). At a one-mode base the corrected spectator jumps commute with the active algebra, and the only remaining commutator has norm at most $2\tau$ since $\|J_j\|_{\mathrm{op}}=1$. $\square$

### 28.1. Proof sources and scope

The conjugate transfer, Bohr-band bounds and critical scaling are from `wu-conjugate-exponent-radius-obstruction-proof.txt` at SHA-256 `46cc2ed9d2b1a5d5769c6e3e837d4faae3e8b01f8b0e1b130627c9b542feee88`. The centered cubic Hessian calculation, quadratic energy and cubic energy remainder are from `wu-cubic-entropy-hessian-relative-obstruction-proof.txt` at SHA-256 `f04ad7e061f9cc89abc5922d4f201d2173adcf2d78002e988eea130dd305b726`. The core review is recorded in `wu-cubic-charge-transfer-audit-20261130/review-result.txt`. The separate review in `wu-cubic-transfer-supplement-audit-20261130/review-result.txt` verified the real-exponent interpolation, the Hessian-to-energy ratio and the cubic energy remainder. The construction uses the physical extreme-occupation block of Proposition 24.4 and the Gibbs neighborhoods of §§26–27.

The matching band exponent measures the radius under the change of observable. The Hessian obstruction concerns the ambient cubic entropy relative to its Gibbs Hessian. The unrestricted cubic Gibbs neighborhood and formal coverage of these results remain outstanding. [Wu v1, Remark 3.15][wu]

## 追加锚（本行以下为增补区）

## 29. Radial cubic entropy and a uniform equal-odds CAR neighborhood

Use finite complex matrices, the ordinary trace, the operator norm $\|\cdot\|$, and the Hilbert–Schmidt norm $\|\cdot\|_2$. For $A>0$ with $\operatorname{Tr} A^3=1$ and $N>0$, the embedded entropy at exponent three is

$$
F_A(N)=3\operatorname{Tr}\bigl(N^3(\log N-\log A)\bigr)-T\log T,
\qquad T=\operatorname{Tr}N^3.
$$

This is the actual mass-normalized entropy in the chart $N=A^{1/2}XA^{1/2}$ of §24. Write $R_F(M;Y)=F(M+Y)-F(M)-\mathrm dF_M[Y]$. In an $A$-eigenbasis with eigenvalues $a_i$, set

$$
P_A(Y)=\sum_{i,j}(a_i^2+a_i a_j+a_j^2)\log[a_i,a_j]|Y_{ij}|^2,
\qquad \log[a,a]=1/a,
$$

where $\log[x,y]=(\log x-\log y)/(x-y)$ for $x\ne y$. Put $Q_A(Y)=3P_A(Y)/2$. For Hermitian $Y$ with $\operatorname{Tr}A^2Y=0$, this is the coefficient of $u^2$ in $F_A(A+uY)$ by §24.1. The mass derivative vanishes by centering. Also $\log[x,y]\ge 2/(x+y)$ by Jensen's inequality on the segment from $x$ to $y$, so $P_A(Y)\ge 3\operatorname{Tr}AY^2$.

**Lemma 29.1 (relative radial estimate).** For any $A>0$, Hermitian $Y$ and $0\le\epsilon\le1/2$ with $-\epsilon A\le Y\le\epsilon A$, put $D_+(U\|V)=\operatorname{Tr}(U(\log U-\log V))-\operatorname{Tr}U+\operatorname{Tr}V$. Then

$$
(1-14\epsilon)Q_A(Y)
 \le D_+((A+Y)^3\|A^3)
 \le (1+14\epsilon)Q_A(Y).
\tag{29.1}
$$

If $\operatorname{Tr}A^3=1$, the same upper bound holds for $F_A(A+Y)$.

Proof. Let $N=A+uY$, $0\le u\le1$. The derivative of $D_+(N^3\|A^3)$ is $3\operatorname{Tr}((N^2Y+NYN+YN^2)(\log N-\log A))$ by trace differentiation of $x^3\log x$. For the logarithm integral with parameter $t\ge0$, put $P=A+tI$, $R=P^{-1}$, $W=R^{1/2}YR^{1/2}$ and $S=W(I+uW)^{-1}$. Then $\log N-\log A=u\int_0^\infty R^{1/2}SR^{1/2}\,dt$. The two similarities of $N$ are $R^{1/2}NR^{-1/2}=A+uWP$ and $R^{-1/2}NR^{1/2}=A+uPW$. Expanding the sandwiched derivative gives $3u\int_0^\infty J(u)\,dt$, where

$$
\begin{aligned}
J(u)&=\operatorname{Tr}((G_0+uG_1+u^2G_2)S),\\
G_0&=A^2W+AWA+WA^2,\quad
G_1=2(AWPW+WPWA+WPAW),\quad G_2=3WPWPW.
\end{aligned}
$$

With $b=\operatorname{Tr}A^2W^2$, one has $J(0)=2b+\|A^{1/2}WA^{1/2}\|_2^2$. The order hypothesis gives $\|W\|\le\epsilon$ and $-\epsilon A\le tW\le\epsilon A$, using $tR\le I$ and commutation of $R$ with $A$. In a $W$-eigenbasis $t|w_i|\le\epsilon A_{ii}$ and $A_{ii}^2\le(A^2)_{ii}$. Consequently $t\|W^2\|_2\le\epsilon\sqrt b$, both $\|PW^2\|_2$ and $\|WPW\|_2$ are at most $2\epsilon\sqrt b$, and

$$
t\left|\operatorname{Tr}\bigl(AW^3(I+uW)^{-1}\bigr)\right|
 \le \frac{\epsilon b}{1-u\epsilon}.
$$

For the $G_0$ term use $S-W=-uW^2(I+uW)^{-1}$. The two $A^2$ terms each cost at most $u\epsilon b/(1-u\epsilon)$ by functional calculus in $W$. The $AWA$ term has the same bound by Hilbert–Schmidt Cauchy–Schwarz and $\|A^{1/2}JA^{1/2}\|_2\le\|AJ\|_2$ for Hermitian $J$. For $G_1$, the two terms containing $WPW$ at an end of the product with $A$ cost at most $8\epsilon b/(1-u\epsilon)$ in total, using $\|SA\|_2\le\sqrt b/(1-u\epsilon)$. Cycling the remaining trace gives $2\operatorname{Tr}((A^2+tA)W^3(I+uW)^{-1})$, at cost at most $4\epsilon b/(1-u\epsilon)$. For $G_2$, split the trace into $WPW$ and $PWS$, whose norms are at most $2\epsilon\sqrt b$ and $2\epsilon\sqrt b/(1-u\epsilon)$. Thus

$$
|J(u)-J(0)|\le\frac{15u\epsilon+12u^2\epsilon^2}{1-u\epsilon}\,b
 \le 21u\epsilon J(0).
$$

In the $A$-eigenbasis the integral of $J(0)$ is exactly $P_A(Y)$, since $\int_0^\infty ((a_i+t)(a_j+t))^{-1}\,dt=\log[a_i,a_j]$. This also supplies an integrable majorant. Integrating $3u(1\pm21u\epsilon)$ gives (29.1). For normalized $A^3$, $F_A(N)$ is $D_+(N^3\|A^3)$ minus the nonnegative scalar divergence $T\log T-T+1$. $\square$

**Proposition 29.2 (cubic entropy remainders at two classes of bases).** Assume $\operatorname{Tr}A^3=1$. For Hermitian $H_0,H$, set $M=A^{1/2}(I+H_0)A^{1/2}$, $N=A^{1/2}(I+H)A^{1/2}$, $Y=N-M$, and $\tau=\max(\|H_0\|,\|H\|)$. Assume $\operatorname{Tr}A^2Y=0$. Then

$$
R_{F_A}(M;Y)\le (1+K\tau)Q_A(Y)
\tag{29.2}
$$

under either of the following hypotheses.

- $A=A_1\otimes B$, $M=M_1\otimes B$, with $A_1,B>0$. Set $\kappa=\|A_1\|/\lambda_{\min}(A_1)$, $C=2(3+\kappa)\kappa^2$, and assume $\tau\le\min(1/8,1/(2C))$. Here $K=146+3C+8\sqrt{3\kappa}$.
- The entries of $H_0$ vanish for $|\log a_i-\log a_j|>B_0$ in the $A$-eigenbasis. Set $k=e^{B_0/2}$ and assume $\tau\le\min(1/8,1/(4k))$. Here $K=174+18k$. A band $B_D$ for $\log D$ with $D=A^3$ gives $B_0=B_D/3$.

In both cases the centered direction may have arbitrary Bohr support. In the physical chart this includes all Wick degrees at least two.

Proof. The relative size of $Y$ at $M$ is at most $\delta=2\tau/(1-\tau)\le4\tau\le1/2$. Put $T_0=\operatorname{Tr}M^3$ and $K_0=3(\log M-\log A)-\log T_0\,I$. Entropy with reference $M^3/T_0$ equals $D_+(N^3\|M^3)$ minus $T\log(T/T_0)-T+T_0$. It vanishes at $M$ with zero derivative and is bounded above by $(1+14\delta)Q_M(Y)$ by (29.1). Changing to the reference $A^3$ adds $\operatorname{Tr}N^3K_0$, whose remainder is

$$
\operatorname{Tr}((MY^2+YMY+Y^2M+Y^3)K_0).
\tag{29.3}
$$

The outer quadratic products in this trace are bounded using $\|M^{\pm1/2}K_0M^{\mp1/2}\|$ against the positive $M^{1/2}Y^2M^{1/2}$. The middle product uses $\|K_0\|$ against $YMY$. In a $Y$-eigenbasis, $-\delta M\le Y\le\delta M$ gives $\operatorname{Tr}|Y|^3\le\delta\operatorname{Tr}MY^2$. Use also $\operatorname{Tr}MY^2\le(1+\tau)\operatorname{Tr}AY^2$.

For the kernel, write $f_{p,t}(x)=x^p/(x+t)$ for $p=0,1,2$. The divided logarithm represents $P_A$ as the integral of the sum of $f_{p,t}$ on the left multiplication leg times $f_{2-p,t}$ on the right multiplication leg. Each is a product of positive operators on separate Hilbert–Schmidt tensor legs, so upper comparisons on the legs multiply.

For a tensor-local base, apply this representation on each ordered pair of spectator eigenspaces, using separate eigenvector indices also at repeated eigenvalues. Each leg is scaled by its own spectator eigenvalue. Inversion gives $f_{0,t}(M_1)\le(1+C\tau)f_{0,t}(A_1)$. For $p=1,2$, put $a=\lambda_{\min}(A_1)$ and $b=\|A_1\|$. Telescoping the powers and using the resolvent identity bounds $\|f_{p,t}(M_1)-f_{p,t}(A_1)\|$ by

$$
\frac{3\tau b^p+\tau b^{p+1}/(a+t)}{(1-\tau)a+t}
 \le C\tau\frac{a^p}{a+t}.
$$

The factor $a^p/(a+t)$ is the minimum eigenvalue of $f_{p,t}(A_1)$, and scaling a leg preserves the relative bound by $f_{p,t}(\lambda X)=\lambda^{p-1}f_{p,t/\lambda}(X)$. Hence $P_M\le(1+C\tau)^2P_A\le(1+3C\tau)P_A$. Log monotonicity and $(1-\tau)^3\le T_0\le(1+\tau)^3$ give $\|K_0\|\le6\ell_0$, where $\ell_0=-\log(1-\tau)\le2\tau$. The spectator factors cancel in the weighted conjugations of $K_0$, and $\operatorname{cond}(M_1)\le3\kappa$ gives the corresponding bound $6\sqrt{3\kappa}\ell_0$. Thus (29.3) is bounded in absolute value by $(12\sqrt{3\kappa}+6+6\delta)\ell_0\operatorname{Tr}MY^2\le (8\sqrt{3\kappa}+6)\tau Q_A(Y)$. The radial and kernel factors give $(1+14\delta)(1+3C\tau)\le1+(140+3C)\tau$.

For the bounded-Bohr base, set $U=(M-A)A^{-1}$. The finite-band similarity estimate in Theorem 28.2, applied with $\log A$, gives $\|U\|\le k\tau$ and $\|A^{-1/2}UA^{1/2}\|=\|H_0\|\le\tau$. Adding $UAU^\ast\le(k\tau)^2 A$ and $tUU^\ast\le t(k\tau)^2 I$ gives $\|(A+tI)^{-1/2}U(A+tI)^{1/2}\|\le k\tau$. On the two kernel legs the relative upper factors for $p=0,1,2$ are $(1-\tau)^{-1}$, $1+\tau$, and $(1+k\tau)^2/(1-\tau)$, respectively. The first follows by inversion, the second from $f_{1,t}(M)=(I+tM^{-1})^{-1}$, and the third by comparing $\|(M+tI)^{-1/2}Mx\|_2^2$ with $\|(A+tI)^{-1/2}Ax\|_2^2$ using $M=(I+U)A$. Their products are at most $1+8k\tau$ since $k\tau\le1/4$, giving $P_M\le(1+8k\tau)P_A$.

For the weighted log bounds with $R=(A+tI)^{-1}$ and $W_t=R^{1/2}(M-A)R^{1/2}$, expand

$$
\log M-\log A=\sum_{j\ge1}(-1)^{j-1}L_j,\qquad
L_j=\int_0^\infty R^{1/2}W_t^j R^{1/2}\,dt .
$$

Writing $W_t=T_tH_0T_t$ for the positive contraction $T_t=A^{1/2}R^{1/2}$ bounds the integrand above and below by $\pm\tau^j RAR$, since the Hermitian middle factor in $W_t^j$ has norm at most $\tau^j$. As $\int_0^\infty RAR\,dt=I$, this justifies termwise integration and bounds $\|L_j\|\le\tau^j$. Each $L_j$ has band $jB_0$, so the two $A^{\pm1/2}$ conjugations have norm at most $(k\tau)^j$. Summing and comparing $A$ with $M$ bounds the two $M^{\pm1/2}$ conjugations of $\log M-\log A$ by $\sqrt{(1+\tau)/(1-\tau)}\,k\tau/(1-k\tau)\le3k\tau$. Log monotonicity and the mass bounds give $\|K_0\|\le12\tau$ and the weighted bounds are at most $15k\tau$. Hence (29.3) costs at most $(30k+18)\tau\operatorname{Tr}MY^2\le(10k+6)\tau Q_A(Y)$. The radial and kernel factors are bounded by $(1+56\tau)(1+8k\tau)\le1+(168+8k)\tau$. This proves (29.2) in both cases. $\square$

**Theorem 29.3 (uniform physical cubic neighborhood).** In the finite equal-odds CAR system at any fixed $0\le\beta<\infty$, there is a $\rho_3(\beta)>0$ such that Wu's physical deficit $\Delta_{3,\beta}(I+H)$ is positive for every nonzero complex Hermitian $H$ with $\operatorname{Tr}DH=0$ and $\|H\|\le\rho_3(\beta)$. It vanishes at $H=0$ and the radius is independent of the number of modes. The same radius works in the finite signed-spin system with actual log odds in $[0,\beta]$ when the full first chaos lies on a single cap-saturating mode. By homogeneity this gives strict positivity off the scalar ray in the corresponding relative neighborhood of that ray.

Proof. Use $A=D^{1/3}$ and $G=A^{1/2}$, and take a one-mode base $X_0=I+H_0$ at the cap. Let $X=I+H$, $Z=X-X_0$ have Wick degrees at least two, and $Y=GZG$. In the active factor $\kappa=e^{\beta/3}$ and $C=2(3+\kappa)\kappa^2$. With $\eta=2/(1+e^{\beta/2})$, Theorem 24.1 gives

$$
\alpha_3(\beta)Q_A(Y)\le(1-\eta/2)E_3^{(2)}(Z).
$$

Indeed, the true KMS multipliers for $E_3^{(2)}$ and $\alpha_3 Q_A$ are $(9/8)B_3(v)$ times $\ell$ and $g_3(v)/g_3(\beta)$, respectively, with $B_3(v)=2\cosh(v/6)$. The Bohr estimate for $v\le\ell\beta$ gives a gap $\eta(\ell-1)$ and $\ell-1\ge\ell/2$. Here $g_3(v)=v(\coth(v/6)+\coth(v/3))/18$ with $g_3(0)=1/2$, and $\alpha_3(\beta)=1/(4g_3(\beta))$.

Proposition 28.5 uses the actual pair of rates $2a_j,2b_j$ for the corrected lowering jump and its adjoint, with $a_j=(1+e^{\beta_j})^{-1}$ and $b_j=e^{\beta_j}a_j$. Its cubic energy remainder is at least $(1-\tau-\sqrt{2\sum_j\|[J_j,H_0]\|^2})E_3^{(2)}(Z)$ for $\tau=\max(\|H_0\|,\|H\|)$. Only the active jump can contribute, at cost $\|[J_j,H_0]\|\le2\tau$. Combining with (29.2) yields

$$
\begin{aligned}
R_{\Delta_{3,\beta}}(X_0;Z)&\ge(\eta/2-K_5\tau)E_3^{(2)}(Z),\\
K_5&=147+2\sqrt2+3C+8\sqrt{3\kappa},\qquad
\tau_*=\min\bigl(1/8,1/(2C),\eta/(4K_5)\bigr).
\end{aligned}
\tag{29.4}
$$

Thus the transverse coefficient is at least $\eta/4$ when $\tau\le\tau_*$.

For a prescribed Hermitian first letter $V$ of norm $|v|$ on the active mode, solve for the centered occupation $W_*(V)$ so that $X_*=I+V+W_*(V)$ is stationary in the occupation direction. Its stationarity equation is real analytic and has strictly positive occupation derivative at Gibbs by the degree-two gap. The phase flip eliminates the mixed coherence and occupation Hessian. The analytic implicit function theorem therefore gives $W_*(V)=O(|v|^2)$. By Theorem 28.1, on the active mode $X^\vee=A_1^{-1/2}X_* A_1 X_* A_1^{-1/2}$ has the same deficit at $s'=3/2$. Its Gibbs mean tends to one and after division by that mean its first letter is $2\cosh(\beta/6)V+O(|v|^2)$, by expanding the product. The centered occupation is $O(|v|^2)$ there. The optimized one-mode quartic $a(3/2,\beta)>0$ in §25 bounds the fourth-order coefficient for every such occupation correction. Using homogeneity gives $\Delta_{3,\beta}(X_*)\ge k_\beta|v|^4$ at small $|v|$, with $k_\beta=\tfrac12 a(3/2,\beta)(2\cosh(\beta/6))^4$. The formula includes the tracial quartic of §25 at $\beta=0$.

Place the active mode first. The degree-preserving Gibbs partial expectation of $Z$ is a centered occupation, and (26.4) reduces the full derivative at $X_*$ to the one-mode derivative against that expectation. This identity holds at $s=3$ by its block calculation with spectator weights $B^3$ and the same mass normalization. Thus the derivative term in (29.4) vanishes. In equal-odds CAR the exterior lift of a passive $U(n)$ rotation preserves $D$ and parity and mixes the corrected jumps unitarily. Both rate sums and the degree eigenspaces are therefore preserved, and any complex first chaos rotates into one mode as in §26. Its norm is at most $\|H\|$ by Gibbs partial expectation followed by the contractive odd projection. This bound also holds for an initially single-mode first chaos in the signed system.

Choose $r_\beta>0$ for the one-mode construction and quartic estimate small enough that $\|X_*-I\|\le2|v|$ there, and take $\rho_3(\beta)=\min(r_\beta,\tau_*/2)$. The endpoint bounds then hold with $X_0=X_*$ and $Z=X-X_*$ transverse. We obtain $\Delta_{3,\beta}(X)\ge k_\beta|v|^4+(\eta/4)E_3^{(2)}(Z)$, positive unless $v=0$ and $Z=0$. Positive rescaling gives the relative neighborhood at the scalar ray. $\square$

### 29.1. Sources and outstanding scope

The radial proof and tensor-local remainder come from `wu-cubic-radial-resolvent-uniform-neighborhood-proof.txt` and use the positive-kernel comparison in `wu-cubic-local-factor-uniform-hessian-proof.txt`. The bounded-Bohr comparison is from `wu-cubic-bounded-bohr-base-unrestricted-direction-proof.txt`. The physical gap and energy use `wu-bohr-uniform-weighted-gap-proof.txt` and `wu-cubic-entropy-hessian-relative-obstruction-proof.txt` as in §§24 and 28. The independent review `wu-cubic-radial-resolvent-review-01a1da1d-20261130/attempt-1/result.json` approved the radial estimate, tensor-local remainder, and physical neighborhood, including the stationary dual quartic and CAR covariance. It replayed a complex eight-mode example. This section records ordinary proofs. [Wu v1](https://arxiv.org/abs/2610.33686v1) · [Conjecture 3.14, (3.54) at S3.E54 and (3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

Large perturbations at $s=3$ remain outstanding even in equal-odds CAR. The signed-spin case with arbitrary multimode first chaos still needs a suitable stationary base with a uniform energy commutator budget and a positive optimized deficit. The bounded-Bohr estimate supplies entropy control under its stated base hypothesis. The unrestricted quantifiers in Conjecture 3.14 and formal coverage of §29 remain outstanding.

## 追加锚（本行以下为增补区）

## 30. Uniform cubic Gibbs neighborhoods for fixed signed quotients

**Theorem 30.1 (fixed signed quotient at exponent three).** Fix a finite cap $0\le\beta<\infty$ and $k\ge1$ nonempty CAR classes. In class $\ell$ all internal exchange signs are negative and every mode has the same fixed log odds $b_\ell\in[0,\beta]$. Between distinct classes $\ell,m$ all exchange signs equal the prescribed symmetric sign $\varepsilon_{\ell m}\in\{-1,1\}$. The class log odds may differ and each class may have any positive finite size. There is a radius $\rho>0$ depending only on the cap, the quotient signs and the fixed class log odds, such that a positive complex Hermitian observable $X$ with

$$
\left\|X/\operatorname{Tr}(DX)-I\right\|\le\rho
$$

satisfies Wu's physical inequality (3.54) at $s=3$ with coefficient (3.55), that is, $\Delta_{3,\beta}(X)\ge0$ in the chart of §24. Equality holds exactly for $X=\lambda I$ with $\lambda>0$, whose powered density is $\lambda^3 D$. [Wu v1, (3.54)–(3.55)][wu]

Proof. Normalize by $\operatorname{Tr}(DX)$ and use $X$ for the resulting Gibbs-mean-one observable. Homogeneity restores the original scale at the end. We use the class-order representation of §27. For a mode $j$ in class $\ell$, let $d_{\ell j}$ be its intrinsic CAR lowering operator and $P_\ell=(-1)^{\sum_{j\in\ell} N_j}$ the class parity. The raw Wick lowering is $d_{\ell j}$ times the parities of the earlier negatively signed neighbor classes, and the corrected lowering is

$$
J_j=-d_{\ell j}P_\ell\prod_{m>\ell:\,\varepsilon_{m\ell}=-1}P_m .
$$

Here $d_{\ell j}(I-2N_j)=-d_{\ell j}$. The exterior lift of a one-particle unitary within a class preserves class occupation, parity and $D$, mixes that class's corrected lowering jumps unitarily, and fixes the other classes' jumps. The adjoints mix conjugately. Both physical rates are constant within each class, so the Gibbs chart, degree generator and deficit are invariant under these rotations. Rotate the complex first-chaos amplitude vector of each class to one actual representative. Let $\mathcal I$ be the set of representatives and $V$ the resulting Hermitian first chaos. For each representative, Gibbs expectation onto its actual one-mode Wick algebra followed by the parity-odd projection extracts its first-chaos term. The expectation is Gibbs partial trace after signed reordering that makes this mode tensor-local, first in the earlier-string convention of §24 and last in the reversed convention. Both maps have norm at most one on Hermitian inputs. Summing gives $\|V\|\le k\|X-I\|$.

Put the representatives together at the tensor-local end of the signed order. The occupation permutation carries the sign $(-1)^{\sum n_i n_j}$, summed over inverted negative pairs with occupations $n_i,n_j$. With the active modes first as in (26.4), the corrected spectator jumps and their adjoints act on the spectator factor, while each active jump is its intrinsic signed active jump tensored with a diagonal spectator parity. In particular every corrected spectator jump commutes with the entire active algebra. The active density $D_{\mathcal I}$ has the specified product odds and $\operatorname{cond}(D_{\mathcal I}^{1/3})=\exp((\sum_\ell b_\ell)/3)$.

On the fixed active system take $X_{*,\mathcal I}=I+V+W_*(V)$ with $W_*(V)$ in centered Wick degrees at least two. The positive transverse Hessian and the zero mixed block with first chaos in (24.1) give an analytic implicit solution to the exact transverse stationarity equation with $W_*(0)=0$, $\mathrm dW_*(0)=0$ and $\|W_*(V)\|=O(\|V\|^2)$. For $\beta>0$ the finite signed-spin quartic used in §27 applies at $s=3$. In first-chaos coordinates $v_j$ on the cap-saturating modes, its optimized quartic is a positive constant times

$$
\sum_{j:\,b_j=\beta}|v_j|^4+
  2\sum_{i<j:\,b_i=b_j=\beta,\,\varepsilon_{ij}=-1}
       |v_i|^2|v_j|^2 ,
$$

where $b_j$ denotes the log odds of representative $j$. The lower-odds modes have strictly positive quadratic cost by (24.1). Independent occupation phases make the reduced value analytic in the $|v_j|^2$, so the higher terms involving a lower-odds mode are bounded by a constant times $(\sum_{b_j<\beta}|v_j|^2)(\sum_j|v_j|^2)$ and are absorbed by that quadratic cost. On the saturated slice the quartic bounds the square of the summed masses from below by a positive fixed multiple, and the remaining terms there are of cubic or higher order in the masses. For $\beta=0$, Theorem 28.1 identifies the tracial $s=3$ deficit with that at $s'=3/2$ under $X_{*,\mathcal I}\mapsto X_{*,\mathcal I}^2$. The powered densities and sharp coefficients agree. Dividing the squared observable by its Gibbs mean is continuous at $I$, preserves the scalar ray in both directions and preserves the sign by homogeneity. The tracial case of Theorem 27.1 therefore supplies strict positivity. Thus $\Delta_{3,\beta,\mathcal I}(X_{*,\mathcal I})>0$ for all small nonzero $V$ at the fixed data.

Lift $X_{*,\mathcal I}$ to $X_*$ in the full system and put $Z=X-X_*$. It is centered and has no first chaos. In the embedded coordinates of §24 with spectator factor written first, set $S=D_{\mathrm S}^{1/3}$, $G=D^{1/6}$, and write $M_*=GX_*G=S\otimes B$ with $B=D_{\mathcal I}^{1/6}X_{*,\mathcal I}D_{\mathcal I}^{1/6}$. For the embedded generator $\mathcal T(M)=G L(G^{-1} M G^{-1})G$, spectator terms kill $S$ and their trace adjoints kill $S^2$ by Gibbs stationarity. Active parities fix both powers. Thus $\mathcal T(M_*)=S\otimes \mathcal T_{\mathcal I}(B)$ and $\mathcal T^\ast(M_*^2)=S^2\otimes\mathcal T_{\mathcal I}^\ast(B^2)$. The cubic energy gradient in $M$ has the factor $S^2$ by differentiating $(9/8)\operatorname{Tr}(M^2\mathcal T(M))$. The mass-corrected entropy multiplier is $I\otimes(3\log B-\log D_{\mathcal I}-(\log\operatorname{Tr}B^3)I)$, since $\operatorname{Tr}S^3=1$. Applying the trace-self-adjoint derivative of the cube to this multiplier also gives a gradient with factor $S^2$. Pairing both gradients with $GZG$ supplies the spectator weight $S^3=D_{\mathrm S}$. The values also reduce to their active values. This gives the cubic form of (26.4).

$$
\begin{aligned}
\Delta_{3,\beta}(X_*)&=\Delta_{3,\beta,\mathcal I}(X_{*,\mathcal I}),\\
\mathrm d\Delta_{3,\beta}(X_*)[Z]
 &=\mathrm d\Delta_{3,\beta,\mathcal I}(X_{*,\mathcal I})[\mathbb E_{\mathcal I} Z]=0 .
\end{aligned}
$$

Here $\mathbb E_{\mathcal I}$ is Gibbs partial trace. It kills off-diagonal spectator letters by off-diagonality and all remaining nonidentity spectator words by Gibbs centering of the occupation letters. Hence $\mathbb E_{\mathcal I}Z$ has centered active degrees at least two and the stationary equation applies.

Set $\tau=\max(\|X_*-I\|,\|X-I\|)$ and $A=D^{1/3}$. In the tensor-local case of Proposition 29.2 take

$$
\kappa=\exp\left(\frac{\sum_\ell b_\ell}{3}\right),\qquad
C=2(3+\kappa)\kappa^2,\qquad K_H=146+3C+8\sqrt{3\kappa}.
$$

The entropy remainder is at most $(1+K_H\tau)\operatorname{Ent}_3^{(2)}(Z)$ for $\tau\le1/8$ and $\tau\le1/(2C)$. Indeed $Q_A(GZG)=\operatorname{Ent}_3^{(2)}(Z)$ by centering. The energy remainder in (28.5) is at least $(1-a\tau)E_3^{(2)}(Z)$ with $a=1+2\sqrt{2k}$. Only the $k$ corrected lowering jumps of the representatives enter the commutator sum, each of norm one and with $\|[J_j,X_*-I]\|\le2\tau$. The adjoint and both actual rates are already included in each paired term in Proposition 28.5.

With $\eta=2/(1+e^{\beta/2})$, Theorem 24.1 bounds the deficit quadratic coefficient on each degree $d\ge2$ and absolute Bohr charge $v\le d\beta$ from below by $\eta(d-1)/d$ times its physical energy coefficient. Summing yields $\alpha_3(\beta)\operatorname{Ent}_3^{(2)}(Z)\le(1-\eta/2)E_3^{(2)}(Z)$. The stationary derivative and the two remainder estimates give

$$
\begin{aligned}
\Delta_{3,\beta}(X)
&\ge \Delta_{3,\beta,\mathcal I}(X_{*,\mathcal I})
  + \bigl[\eta/2-(a+K_H)\tau\bigr] E_3^{(2)}(Z),\\
\tau_*&=\min\left\{\tfrac18,\tfrac1{2C},\frac{\eta}{4(a+K_H)}\right\}.
\end{aligned}
\tag{30.1}
$$

Choose a positive fixed $r$ such that for $\|V\|\le r$ the active branch is faithful, has the strict inequality for $V\ne0$, and $\|W_*(V)\|\le\|V\|$. The normalized radius $\rho=\min\{r/k,\tau_* /(2k)\}$ ensures $\tau\le\tau_*$ by the compression norm bound. In (30.1) the transverse coefficient is then at least $\eta/4$. The physical quadratic energy (24.2) is positive for every nonzero $Z$ of degree at least two. Hence equality forces $V=0$ and $Z=0$, which gives $X=I$ after normalization and the stated ray before normalization. $\square$

### 30.1. Proof sources and outstanding scope

The ordinary proof is from `wu-cubic-fixed-car-quotient-proof.txt` at SHA-256 `9d1cf9bd26ceead359e38bbc054c9e4598f2906362287f6bf46a37f83a22c0d9`. The class rotation is from `wu-car-quotient-uniform-gibbs-proof.txt` as in §27. The signed quartic and the exact localization use `wu-parity-orbit/signed-spin-local-quartic-factorization.txt` and the signed order change in `wu-parity-orbit/signed-wick-conjugation.txt`. The three full-system estimates are the tensor-local entropy remainder of `wu-cubic-radial-resolvent-uniform-neighborhood-proof.txt` in Proposition 29.2, the cubic energy remainder of `wu-cubic-entropy-hessian-relative-obstruction-proof.txt` in Proposition 28.5, and the physical Bohr gap of `wu-bohr-uniform-weighted-gap-proof.txt` in Theorem 24.1. [Wu v1, Conjecture 3.14 and (3.54)–(3.55)][wu]

The independent approval is recorded in `consensus-rnd/sshx/wu-cubic-bounded-bohr-and-car-quotient-01a1da1d-20261201/attempt-1/result.json` at SHA-256 `ba251ae66e949e63258a4ecd55f803769c5fc86ca26c0a28417b76cbdd4fc218`. The review verified the complex Hermitian argument, including exact mass and derivative localization, and replayed a five-mode case with mixed cross-signs at both unequal and tracial odds.

A radius uniform as the quotient size grows and the cubic inequality for general signed systems remain outstanding. The inequality beyond the established neighborhood and formal coverage of Theorem 30.1 also remain outstanding.

## 追加锚（本行以下为增补区）

## 31. Uniform cubic Gibbs neighborhoods with bounded first-chaos support

**Theorem 31.1 (bounded first-chaos support at exponent three).** Fix a finite cap $\beta\ge0$ and an integer $k\ge1$. In any finite physical signed-spin system of §24, allow arbitrary exchange signs and arbitrary actual log odds $b_i\in[0,\beta]$. Write the full Wick degree-one projection of $X-I$ as $\sum_i(z_iU_i+\overline{z_i}U_i^\ast)$ in the physical normalized Wick letters. Suppose at most $k$ of the physical modes have $z_i\ne0$. There exists $\delta(\beta,k)>0$ such that every complex Hermitian $X$ with $\operatorname{Tr}(DX)=1$ and $\|X-I\|_{\rm op}\le\delta(\beta,k)$ satisfies

$$
\Delta_{3,\beta}(X)=E_3(X)-\alpha_3(\beta)\operatorname{Ent}_3(X)\ge0,
$$

with equality exactly at $I$. Here $\alpha_3(\beta)$ is the original coefficient (3.55), evaluated at the cap even when all actual odds are strictly below it. The radius is independent of the total mode count, the signs and the actual odds. Every higher Wick degree and every Bohr charge are allowed. For every finite $B\ge0$ one radius works for all $0\le\beta\le B$, with the same $k$ and each system's own cap coefficient. The support hypothesis may also be met after conjugating by a unitary $U$ with $UDU^\ast=D$ and $\operatorname{Ad}_U L=L\operatorname{Ad}_U$. [Wu v1, (3.54)–(3.55)][wu]

Proof. Use the physical chart and energy of §24, with $\|\cdot\|$ the operator norm. A real signed occupation permutation puts a chosen active set $\mathcal I$ last. It multiplies the ordinary occupation permutation by $(-1)^{\sum n_i n_j}$, with the sum over inverted negative-sign pairs and $n_i$ the occupation bits. Flipping bit $i$ changes exactly the factors in the string whose relative order changed. Use the later-string convention for the literal Wick letters $U_i$, obtained from the earlier-string convention by reversing the order or by the real diagonal sign conjugation of the signed Wick representation. If $P_i=I-2N_i$, the corrected lowering jump is $J_i=U_i\prod_{h\ne i,\,\varepsilon_{hi}=-1}P_h$. Its string lies on earlier modes. Thus the literal active algebra is $I_{\rm S}\otimes M_{2^{|\mathcal I|}}$. The corrected spectator jumps act on the spectator factor alone. Each corrected active jump is its intrinsic active jump times a diagonal spectator parity, which commutes with all spectator Gibbs powers. This reordering transports the physical $L$ and $D$ with the modes.

Write $D=D_{\rm S}\otimes D_{\mathcal I}$. The Gibbs marginal $\mathbb E_{\mathcal I}=(\operatorname{Tr}(D_{\rm S}\,\cdot)\otimes\mathrm{id})$ kills each Wick word with a nonidentity spectator letter. An off-diagonal spectator letter flips its bit and all sign strings are diagonal. When the spectator letters are diagonal, a nonidentity letter is centered and the product spectator Gibbs expectation vanishes. Words with all spectator letters trivial retain their degree. Applying this argument with one mode last, the odd part of its marginal, $(Y-P_iYP_i)/2$, extracts exactly $V_i=z_iU_i+\overline{z_i}U_i^\ast$ after embedding. The Gibbs marginal and the odd projection are operator-norm contractions on Hermitian inputs. Hence $\|V_i\|\le\|X-I\|$ and the full first part $V$ with at most $k$ terms satisfies $\|V\|\le k\|X-I\|$.

We use the exact localization of both value and derivative. Set $G=D^{1/6}$ and $\mathcal T(M)=G L(G^{-1}MG^{-1})G$. At an observable $X_0=I_{\rm S}\otimes X_{\mathcal I}$, the embedded matrix is $M_0=S\otimes B_0$, where $S=D_{\rm S}^{1/3}$ and $B_0=D_{\mathcal I}^{1/6}X_{\mathcal I}D_{\mathcal I}^{1/6}$. Spectator terms kill $S$, their trace adjoints kill $S^2$ by Gibbs stationarity, and the diagonal spectator signs fix both powers. Consequently

$$
\begin{aligned}
\mathcal T(M_0)&=S\otimes\mathcal T_{\mathcal I}(B_0),&
\mathcal T^\ast(M_0^2)&=S^2\otimes\mathcal T_{\mathcal I}^\ast(B_0^2).
\end{aligned}
$$

The gradient of $(9/8)\operatorname{Tr}(M^2\mathcal T(M))$ in embedded coordinates has spectator factor $S^2$ by these identities and differentiation of $M^2$. For entropy the multiplier before applying the trace-self-adjoint derivative of the cube is $I_{\rm S}\otimes(3\log B_0-\log D_{\mathcal I}-(\log\operatorname{Tr}B_0^3)I)$, since $\operatorname{Tr}S^3=1$. That derivative likewise gives a gradient with spectator factor $S^2$. Pairing the gradients with $GZG$ gives the spectator weight $S^3=D_{\rm S}$. The values reduce as well, by $\operatorname{Tr}S^3=1$ and cancellation of the spectator logarithm. Thus for every Hermitian $Z$,

$$
\begin{aligned}
\Delta_{3,\beta}(X_0)&=\Delta_{3,\beta,\mathcal I}(X_{\mathcal I}),\\
\mathrm d\Delta_{3,\beta}(X_0)[Z]
 &=\mathrm d\Delta_{3,\beta,\mathcal I}(X_{\mathcal I})[\mathbb E_{\mathcal I} Z].
\end{aligned}
\tag{31.1}
$$

The same cap is used on both sides. This identity also applies to any subset of modes of the active system.

Now fix $j=|\mathcal I|$ with $1\le j\le k$ and an active sign matrix. On the compact parameter set $\mathcal P_j=\{(\beta,b_1,\ldots,b_j):0\le b_i\le\beta\le B\}$, write $m=(\beta,b_1,\ldots,b_j)$ and

$$
F_m(V,W)=\Delta_{3,\beta,\mathcal I}(I+V+W),
$$

where $V$ is first chaos and $W$ ranges over centered Hermitian Wick degrees at least two. The ordered words in the normalized lowering and raising letters and the centered occupations give smooth real Hermitian coordinate frames, by taking real and imaginary Hermitian combinations of adjoint pairs. The frame is indexed by words and does not change when Bohr frequencies coincide. The active Gibbs root has spectrum bounded away from zero on $\mathcal P_j$. The coordinate, KMS and operator norms compare uniformly. Matrix powers and logarithms are smooth in the parameters and analytic in the matrix directions on a common small faithful neighborhood. The cap coefficient $1/(4g_3(\beta))$ has its smooth limiting value $1/2$ at zero. The finite formulas extend locally across the parameter boundary with positive Gibbs matrices.

At $(V,W)=(0,0)$ the full differential vanishes. The mixed Hessian block is zero by (24.1). Its transverse block $H_m=\partial_W^2 F_m(0,0)$ has uniformly bounded inverse by the transverse gap of Theorem 24.1 and the finite norm comparison. In fixed coordinates the map $W\mapsto W-H_m^{-1}\partial_W F_m(V,W)$ is a contraction of ratio at most $1/2$ on a common small closed ball after shrinking the two coordinate radii. This follows from the vanishing of its $W$ derivative at $(0,0)$ uniformly on the compact set. At $W=0$ its displacement is uniformly $O(\|V\|^2)$ by the vanishing mixed Hessian, so a further reduction of the $V$ radius makes the ball invariant. Its unique solution $W_m(V)$ satisfies $\partial_W F_m(V,W_m(V))=0$ and $\|W_m(V)\|\le C_*\|V\|^2$. The implicit function theorem on a smaller common ball gives continuous parameter dependence and bounded derivatives through order six in $V$. The transverse Hessian stays positive there.

Each independent occupation phase $\exp(i\theta N_i)$ preserves $D$ and $L$ and acts by a unit scalar on the corresponding first-letter coordinate. Uniqueness makes $W_m$ equivariant under these phases. The reduced deficit $f_m(V)=F_m(V,W_m(V))$ is phase invariant, in particular even by total occupation parity. It has the uniform expansion

$$
f_m(V)=Q_m(V)+R_m(V)+O(\|V\|^6),
\tag{31.2}
$$

with continuous quadratic and quartic coefficients. By (24.1), the degree-one cost in each mode is a positive weight times $1-g_3(b_i)/g_3(\beta)$. Strict increase of $g_3$ at positive frequency gives $Q_m\ge0$ and $\ker Q_m$ is precisely the cap-saturating first-letter plane, including every first letter when $\beta=0$.

For $\beta>0$, the reduced quartic on this kernel is the signed-spin quartic of the proof source below. We give its mode and pair reduction. The quadratic forcing of the transverse correction has no unsaturated first-letter component. A product of two saturated first-letter coordinates can have no character of an unsaturated occupation phase. Consequently allowing positive-Hessian unsaturated first-letter directions in the quadratic correction gives the same minimized coefficient. Second-order kernel corrections also leave the coefficient unchanged, by the zero Hessian on the kernel and the absence of a pure first-chaos cubic. Axis and two-mode restrictions of $R_m$ equal their subsystem optima by (31.1). In fact the subsystem stationary curve embeds as a stationary curve against all transverse directions, since the marginal preserves degree. The independent phases permit only the monomials $|z_i|^4$ and $|z_i|^2|z_h|^2$.

For the one-mode coefficient use Wu's qubit square $C(u)(z+B(u)/(2C(u)))^2+G(u)$ in (3.8)–(3.14), where $z$ here is the density Bloch alignment and $h=\beta/2$. At the Gibbs point $(h,1)$ one has $C(h)>0$, $B(h)=-2C(h)$ and $G(h)=G'(h)=0$. Wu's (3.13) gives $G''(h)>0$ from

$$
hV'(h)-V(h)=\int_0^h uV''(u)\,du>0
$$

in his scalar notation. At $s=3$ the $R$ term of that scalar $V$ has strictly positive second derivative for $u>0$, and the other terms are convex with nonnegative coefficients. For a nonzero tangent coherence the Bloch direction tilts at first order, so $z=1-dt^2+o(t^2)$ with $d>0$ fixed by the coherence. A quadratic population correction can change $u=h+u_2t^2+o(t^2)$ but leaves $d$ fixed. The resulting quartic, up to a positive normalization, is

$$
C(h)\left(-d+\left(\frac{B}{2C}\right)'(h)u_2\right)^2
   +\tfrac12 G''(h)u_2^2 .
$$

It has strictly positive minimum over $u_2\in\mathbb R$. The density coordinate is $\rho=M^3/\operatorname{Tr}M^3$. Its analytic inverse on the mean-one section takes a positive cubic root, unpacks the Gibbs sandwich and divides by Gibbs mean. The derivative on a saturated observable coherence multiplies its local coordinate by $\sqrt{xy}(x^2+xy+y^2)$, where $x,y$ are the two local eigenvalues of $D_i^{1/3}$, and supplies the spectator density. Indeed the off-diagonal cube derivative has the multiplier $x^2+xy+y^2$, the sandwich gives $\sqrt{xy}$, and the mass derivative is zero on the coherence. Since the mass is one at Gibbs, the Hessian vanishes on the tangent kernel, and all quadratic transverse corrections are transported by the invertible chart, the minimized quartic is multiplied by the fourth power of that common positive tangent factor when expressed in observable coherence. [Wu v1, qubit square (3.8)–(3.14)](https://arxiv.org/html/2610.33686v1#S3.E8)

On a negative-sign pair, equal cap odds give the passive $U(2)$ CAR rotation symmetry of §26. Transitivity on the sphere of coherences gives the one-mode coefficient times $(|z_i|^2+|z_h|^2)^2$. On a positive-sign pair, the two-mode generator is a product sum. At a product embedded point $B_1\otimes B_2$, differentiating the energy and the mass-normalized entropy gives the full gradient $\nabla\Delta_1(B_1)\otimes B_2^2+B_1^2\otimes\nabla\Delta_2(B_2)$ in embedded coordinates. For the entropy this uses $\log(\operatorname{Tr}(B_1\otimes B_2)^3)=\log\operatorname{Tr}B_1^3+\log\operatorname{Tr}B_2^3$. Each one-mode stationary curve has gradient $O(t^3)$ in all directions, by transverse stationarity, the reduced quartic and cubic scale homogeneity. Their product therefore solves the order-two stationary equation for the pair and gives the minimized quartic by positive transverse Hessian. Its value is additive to order four because the product deficit is $\operatorname{Tr}B_2^3\,\Delta_1(B_1)+\operatorname{Tr}B_1^3\,\Delta_2(B_2)$ and the masses tend to one. The mixed coefficient on a positive-sign pair is zero. Thus, on cap-saturating indices only, the observable quartic is

$$
R_m(V)=c_\beta\left(\sum_i|z_i|^4+
   2\sum_{i<h,\,\varepsilon_{ih}=-1}|z_i|^2|z_h|^2\right),\qquad c_\beta>0 .
\tag{31.3}
$$

At $\beta=0$ use normalized trace $\operatorname{tr}$ and $\alpha_3(0)=1/2$. Write $K=\sum_i K_i$ for the Hermitian first chaos, $q=\operatorname{tr}K^2$, and $K_2=K^2-qI$ in degree two. For centered $H$ with $X=I+H$, expand $E_3=(9/8)\operatorname{tr}((I+H)^2 L(H))$ and the entropy $\operatorname{tr}(3(I+H)^3\log(I+H))-T\log T$, where $T=\operatorname{tr}(I+H)^3$. In the scalar series $3(1+h)^3\log(1+h)$ the coefficients through degree four are $3,15/2,11/2,3/4$ starting at degree one. With $\mathrm{Id}$ the identity map, the deficit through order four is

$$
\tfrac94\operatorname{tr}H(L-\mathrm{Id})H+
\tfrac98\operatorname{tr}H^2(L-2\mathrm{Id})H
 -\tfrac38\operatorname{tr}H^4+\tfrac94(\operatorname{tr}H^2)^2 .
$$

For $H=tK+t^2W$, the terms depending on $W$ at order four are $(9/4)(\operatorname{tr}W(L-\mathrm{Id})W-\operatorname{tr}K_2 W)$. Since $L(K_2)=2K_2$, their minimum occurs at $W=K_2/2$. Set $u_i=\operatorname{tr}K_i^2$ so that $K_i^2=u_iI$. The negative-sign pairs cancel in $K^2$, and the positive-sign pair products are trace orthogonal by their Wick supports. This gives $\operatorname{tr}K^4=q^2+4\sum_{i<h,\,\varepsilon_{ih}=1}u_i u_h$. The minimized quartic is

$$
R_m(K)=\tfrac{15}{16}(3q^2-\operatorname{tr}K^4)
 =\tfrac{15}{8}\left(\sum_i u_i^2+
        2\sum_{i<h,\,\varepsilon_{ih}=-1}u_i u_h\right)
 \ge \tfrac{15}{8j}q^2 .
\tag{31.4}
$$

Equations (31.3) and (31.4) give strict positivity of $R_m$ on nonzero kernel vectors. To get a uniform bound $f_m(V)\ge c\|V\|^4$ on a common small ball, use a fixed coordinate norm, uniformly equivalent to the operator norm. If such a bound fails there are $m_l\to m_*$ and $V_l=t_l u_l$ with $t_l\downarrow0$, $u_l\to u_*$ of norm one, and $f_{m_l}(V_l)/t_l^4\le1/l$ after subselection. Dividing (31.2) by $t_l^2$ forces $Q_{m_*}(u_*)=0$. Continuity then gives $R_{m_l}(u_l)$ bounded below by a positive constant, contradicting the bound after division by $t_l^4$ since $Q_{m_l}\ge0$ and the remainder goes to zero. This argument covers changing saturation sets and strictly subcap tuples. Finitely many $j\le k$ and active sign matrices give common $c,C_*$ and a common closed operator-norm radius $r>0$ inside the stationary neighborhood. For $V=0$ use the comparison $I$ directly, including the empty active set.

Lift $I+V+W_m(V)$ from the active system to $X_*$ on the full system and put $Z=X-X_*$. The Gibbs mean and the entire first chaos of $Z$ vanish. By (31.1), $\Delta_{3,\beta}(X_*)=f_m(V)$ and $\mathrm d\Delta_{3,\beta}(X_*)[Z]=0$, since $\mathbb E_{\mathcal I}Z$ is in the active transverse space. The remaining estimates apply on the full system. Put $\tau=\max(\|X-I\|,\|X_*-I\|)$, $A=D^{1/3}$, and $Y=GZG$, so $\operatorname{Tr}A^2Y=\operatorname{Tr}DZ=0$.

For the energy, use the exact paired term of Proposition 28.5. With $M=GXG$, $c_i=e^{b_i/3}$, $p_i=(1+c_i^3)^{-1}$ and $V_i(M)=J_iM-c_iMJ_i$, the term is

$$
\tfrac98\,2p_i\,\operatorname{Tr}\bigl(V_i(M)^\ast(c_i M V_i(M)+V_i(M)M)\bigr).
$$

It includes both physical rates $2p_i$ and $2p_ic_i^3$. Subtracting the first derivative leaves the quadratic term in $J_iY-c_iYJ_i$ at $M\ge(1-\tau)A$ and the cross terms with $V_i(M_*)=\sqrt{c_i}\,G[J_i,X_*-I]G$. The Cauchy–Schwarz estimate (28.5) bounds the cross loss by $\sqrt{2\sum_i\|[J_i,X_*-I]\|^2}\,E_3^{(2)}(Z)$, using $2\operatorname{Tr}AY^2\le (4/9)E_3^{(2)}(Z)$ on transverse directions. The spectator commutators vanish and each active jump has norm one, so the energy remainder is at least $(1-(1+2\sqrt{2k})\tau)E_3^{(2)}(Z)$.

For entropy, $A=S\otimes D_{\mathcal I}^{1/3}$ and $M_*=S\otimes B_0$ share the spectator Gibbs root $S$. The active condition number is $\kappa=\exp(\sum_{i\in\mathcal I} b_i/3)\le\kappa_0=\exp(k\beta/3)$. The tensor-local case of Proposition 29.2 bounds the mass-normalized entropy remainder by $(1+H_0\tau)\operatorname{Ent}_3^{(2)}(Z)$, with $C_0=2(3+\kappa_0)\kappa_0^2$ and $H_0=146+3C_0+8\sqrt{3\kappa_0}$. Here $Q_A(Y)=\operatorname{Ent}_3^{(2)}(Z)$ by centering. The estimate allows all complex Hermitian $Y$ with the stated trace condition, including every transverse Bohr frequency.

Set $\eta=2/(1+e^{\beta/2})$. Theorem 24.1 gives $\alpha_3(\beta)\operatorname{Ent}_3^{(2)}(Z)\le(1-\eta/2)E_3^{(2)}(Z)$ by summing the degree-$d\ge2$ gap $\eta(d-1)/d$ relative to energy. Thus

$$
\Delta_{3,\beta}(X)\ge f_m(V)+
       \bigl[\eta/2-(1+2\sqrt{2k}+H_0)\tau\bigr] E_3^{(2)}(Z).
\tag{31.5}
$$

Choose

$$
\tau_0=\min\left\{\tfrac18,\ \tfrac1{2C_0},\
         \frac{\eta}{4(1+2\sqrt{2k}+H_0)}\right\},\qquad
\delta=\min\left\{\frac r k,\frac{\tau_0}{k(1+C_*r)}\right\}.
$$

The norm bound on $V$ and the quadratic correction give $\|V\|\le r$ and $\tau\le\tau_0$. The coefficient in (31.5) is at least $\eta/4$. Equation (24.2) is strictly positive for nonzero transverse $Z$. The reduced bound is strict for $V\ne0$, and when both $V$ and $Z$ vanish one has $X_*=X=I$. For the uniform cap interval, use the common active constants constructed on $\mathcal P_j$ and evaluate the lower bound for $\eta$ and the upper bound for $\kappa_0$ at $B$. Each deficit retains its actual cap coefficient.

For the symmetry clause, the unitary preserves the Gibbs slice, the operator norm and the deficit. The degree-one projection is the spectral projection of $L$ onto eigenvalue one, so it transforms equivariantly. Apply the same estimate after conjugation. $\square$

### 31.1. Proof provenance and remaining scope

The ordinary proof is from `wu-cubic-sparse-first-chaos-proof.txt` at SHA-256 `05ec211351d28d5535939e02a885476135ef3f1577bc245cf7c6f0c7b977e508`. The independent approval and clarifications are in `consensus-rnd/sshx/wu-cubic-sparse-first-chaos-review-01a1da1d-20261201/attempt-1/result.json` at SHA-256 `363c77392d301ea2ec54290bc6da16e2320912935a2373f3834499168b5de916`. The review checked the signed permutation on three-mode lowering entries and verified the marginal, generator and adjoint factorization and paired cubic energy identity in exact complex arithmetic at unequal odds. It also derived the tracial coefficient on the observable slice.

The signed reordering and quartic use `wu-parity-orbit/signed-wick-conjugation.txt` and `wu-parity-orbit/signed-spin-local-quartic-factorization.txt`. The full-system estimates use `wu-bohr-uniform-weighted-gap-proof.txt`, `wu-cubic-entropy-hessian-relative-obstruction-proof.txt` and `wu-cubic-radial-resolvent-uniform-neighborhood-proof.txt`, in Theorem 24.1 and Propositions 28.5 and 29.2. Section 30 and its source `wu-cubic-fixed-car-quotient-proof.txt` supply the earlier fixed-quotient comparison. The bounded-support argument allows all spectator odds and cross signs independently of the active data. [Wu v1, Remark 3.15][wu]

In the commuting model a first-chaos sum of Pauli $X$ operators on $n$ distinct factors with coefficients $2^i$ has $2^n$ distinct eigenvalues. First chaos on at most $k$ commuting factors has at most $2^k$. Unitary conjugation preserves spectrum, so the symmetry clause does not yield a fixed support bound for all systems and observables.

Theorem 31.1 has an independently reviewed mathematical proof. Its Lean coverage remains outstanding. A mode-count-independent radius for unrestricted first-chaos support and the global inequality in Wu v1 (3.54) remain outstanding in the general signed system, as does the unrestricted conjecture. The radius here is local at $s=3$ for finite caps and the stated support bound.

## 追加锚（本行以下为增补区）

## 32. Uniform cubic Gibbs neighborhoods with bounded Lovász theta or first-chaos norm ratio

The support bound in Theorem 31.1 can be replaced by a bound on the Lovász theta of the active anticommutation graph or on the norm ratio of the actual first chaos. The comparison uses a degree-two observable with the same first chaos as the given perturbation. Its fourth-order deficit and its derivative in higher degrees can both be controlled when the active odds differ.

### 32.1. The cubic chart and quadratic detuning

Use the physical signed-spin realization of §24 at $s=3$. For the actual log odds $0\le b_i\le\beta$, write $p_i=(1+e^{b_i})^{-1}$, $q_i=1-p_i$ and $D=\bigotimes_i\operatorname{diag}(p_i,q_i)$. Put $A=D^{1/3}$, $G=A^{1/2}$, $M=GXG$ and $T=\operatorname{Tr}M^3$. With $L$ the positive Wick degree generator, the deficit in this section is

$$
\begin{aligned}
E_3(X)&=\tfrac98\operatorname{Tr}(M^2G L(X)G),\\
\operatorname{Ent}_3(X)&=3\operatorname{Tr}M^3(\log M-\log A)-T\log T,\\
\Delta_{3,\beta}(X)&=E_3(X)-\alpha_3(\beta)\operatorname{Ent}_3(X),\\
g_3(b)&=\tfrac{b}{18}\bigl(\coth(b/6)+\coth(b/3)\bigr),
\qquad \alpha_3(\beta)=\tfrac1{4g_3(\beta)},\qquad g_3(0)=\tfrac12 .
\end{aligned}
\tag{32.1}
$$

The coefficient uses the cap $\beta$ even if all actual log odds are below it. Write $E_2$ and $\operatorname{Ent}_2$ for the coefficients of $h^2$ in the energy and entropy at $I+hZ$. Let $Q_b,T_b,R_b$ be the symmetric Taylor forms of orders two through four for the deficit in the actual chart, with factorials included and the cap suppressed in the notation. The value and first derivative at $I$ vanish. We use $D\Delta_{3,\beta}(X)[Z]$ for the differential in direction $Z$. The transverse space consists of the Hermitian Wick degrees at least two. The norm $\|\cdot\|$ is the operator norm, and $\|Z\|_D=\|D^{1/4}ZD^{1/4}\|_2$ is the Gibbs KMS norm. By (24.2), the multiplier of $E_2$ on degree $d$ and absolute $\log D$ charge $v$ is $(9/4)d\cosh(v/6)$ in squared KMS norm. [Wu v1, (3.54)–(3.55)][wu]

Use the normalized lowering letters $C_i$ of §24 (there denoted $U_i$), with $`N_i=C_i^\ast C_i`$. For a first chaos $V$, set

$$
V_i=v_i C_i^\ast+\overline{v_i}C_i,\qquad
V=\sum_i V_i,\qquad P=\sum_i v_i C_i^\ast,\qquad
w_i=|v_i|^2,\qquad m=\operatorname{Tr}DV^2=\sum_i w_i.
\tag{32.2}
$$

The active modes are the indices with $w_i>0$. Write $\varepsilon_{ij}$ for the exchange sign of two distinct modes. The graph $G_V$ has the active modes as vertices and an edge for each negative exchange sign.

The value and derivative localization from §31 apply at every odds vector. In the signed occupation realization a reordering carries a diagonal factor $(-1)^{\sum n_i n_j}$ over the inverted negative pairs. This puts the chosen literal subsystem in its own tensor factor, and the Gibbs marginal keeps exactly the Wick words supported there. For an embedded base in that subsystem, the values of the energy and entropy reduce to the subsystem values. In their first differentials the spectator root eigenvalue $a$ on each diagonal spectator block contributes $a^3$. For the energy this follows from the embedded generator and its adjoint factorization in (31.1). For entropy, the differential of the cube is paired with $3(\log M-\log A)-(\log T)I$, in which the spectator logarithms cancel. The weights $a^3$ give the Gibbs marginal of the arbitrary direction. Differentiating this identity at equilibrium and polarizing localizes Taylor forms with one arbitrary direction. Lifting a subsystem direction also preserves its $E_2$ norm. Independent occupation phases preserve the deficit, the degree and the Gibbs pairings.

**Lemma 32.1 (one-mode detuning penalty).** For any actual odds vector and first chaos $V$,

$$
Q_b(V,V)=\sum_i e_2(b_i)\left(1-\frac{g_3(b_i)}{g_3(\beta)}\right)w_i,\qquad
e_2(b)=\tfrac94\frac{e^{b/3}(1+e^{b/3})}{1+e^b}.
\tag{32.3}
$$

For $\beta>0$, put $d_i=\beta-b_i$ and $D_*=\sum_i d_iw_i$. There are $0<c_\beta\le C_\beta<\infty$ with $c_\beta D_*\le Q_b(V,V)\le C_\beta D_*$. These two bounds can be chosen jointly on every cap interval $[\beta_0,B]$ with $0<\beta_0\le B<\infty$. The coefficient is zero at $\beta=0$ and nonnegative throughout $0\le\beta<\infty$.

Proof. Formula (24.1) separates the first letters and gives the factor $1-g_3(b_i)/g_3(\beta)$. Locally $A_i=\operatorname{diag}(a_0,a_1)$ with $(a_0,a_1)=(p_i^{1/3},q_i^{1/3})$ and $L(V_i)=V_i$. Hence $(9/8)\operatorname{Tr}(A_iY+YA_i)Y=(9/4)a_0a_1(a_0+a_1)w_i$ for $Y=A_i^{1/2}V_i A_i^{1/2}$. This is $e_2(b_i)w_i$ and lifts with unit spectator mass. For $x>0$, the derivative of $x\coth x$ is positive since $\sinh x\cosh x>x$. Thus $g_3$ increases strictly and $g_3'(\beta)>0$ at positive caps. For $b\le\beta$ the quotient of the mode coefficient by $\beta-b$ extends as

$$
\frac{e_2(b)}{g_3(\beta)}
   \int_0^1 g_3'\bigl(b+\lambda(\beta-b)\bigr)\,d\lambda .
$$

It is continuous and strictly positive on $0\le b\le\beta$ for positive caps, including at $b=\beta$. Compactness gives the claimed bounds. At $\beta=0$ all $b_i=0$. $\square$

### 32.2. The saturated correction and the two bounds on its quartic

**Lemma 32.2 (stationary correction at the cap).** Let $\beta>0$ and suppose that every active log odds parameter of $V$ equals $\beta$. On the transverse space the unique minimizer of

$$
Q_b(W,W)+3T_b(V,V,W)+R_b(V,V,V,V)
$$

and the corresponding minimum are

$$
\begin{aligned}
W_{\rm cap}(V)&=\tfrac12(V^2-mI)
   +\kappa_\beta\bigl(\tfrac12[P,P^\ast]+(\tfrac12-q_\beta)mI\bigr),
\qquad q_\beta=\frac{e^\beta}{1+e^\beta},\\
a_\beta\Phi(V)&=a_\beta\left(\sum_i w_i^2+
                     2\!\sum_{i<j:\,\varepsilon_{ij}=-1} w_iw_j\right).
\end{aligned}
\tag{32.4}
$$

Here $\kappa_\beta$ and $a_\beta>0$ are continuous on $0<\beta<\infty$. The stationarity identity $2Q_b(W_{\rm cap}(V),Z)+3T_b(V,V,Z)=0$ holds for every transverse $Z$, with all actual spectator odds and signs.

Proof. The transverse gap of Theorem 24.1 gives a positive definite quadratic form in $W$. Localization and the independent phase flips restrict $T_b(V_i,V_i,Z)$ to the centered occupation line at $i$, and $T_b(V_i,V_j,Z)$ for $i\ne j$ to the sector with one flip at each of $i,j$. The transverse quadratic form separates these sectors by Wick orthogonality, including at coincident charges. Thus the one-mode and two-mode minimizers determine the correction. Independent phases allow only $w_i^2$ and $w_iw_j$ in the resulting quartic, whose coefficients also come from those subsystems.

For the saturated one-mode computation, put $c=e^{\beta/3}$, $B_c=(c-1)(c^2-1)$ and $k_c=(9/4)/(1+c^3)$. Divide the two eigenvalues of the embedded observable by the smaller eigenvalue, so that they are $1,y$. Let $z$ be the empty-state probability of the eigenvector for $y$ and let $u=y-c$. In this scale the energy and mass-normalized entropy are

$$
\begin{aligned}
&k_c\bigl[z(1-z)(1+y^3)B_c+(1-z)^2(y^2-c^2)(y-c)
       +z^2(c^2y^2-1)(cy-1)\bigr],\\
&(1+y^3)D_{\rm Bern}\bigl(y^3/(1+y^3)\,\|\,c^3/(1+c^3)\bigr)
        +\beta z(y^3-1),
\end{aligned}
$$

where $D_{\rm Bern}$ is the relative entropy of Bernoulli probability vectors. These follow by evaluating the paired cubic energy of §28 in the two eigenvectors and by taking the trace of the log reference at the corresponding occupations. The Gibbs point has $(u,z)=(0,0)$. The linear term in $u$ vanishes at equilibrium and the linear term in $z$ cancels at $\alpha_3(\beta)=k_c(1+c^3)B_c/[\beta(c^3-1)]$. The quadratic part in $(u,z)$ is $d_2u^2+d_1uz+c_2z^2$, with

$$
d_2=k_c c\left(2-\frac{3B_c}{2\log(c)(c^3-1)}\right),
\qquad d_1=-\frac{6k_c c^2B_c}{c^3-1},
\qquad c_2=k_c B_c(c+c^2).
$$

To see positivity, put $x=\log(c)/2$, $s_j=\sinh(jx)$ for $j=1,2,3$. Then $B_c/(c^3-1)=2s_1s_2/s_3$ and $s_1s_2/s_3=1/(\coth x+\coth(2x))<2x/3$. This gives $d_2>0$. Substitution shows $c_2>d_1^2/(4d_2)$ is equivalent to

$$
2>\frac{3s_1s_2}{2xs_3}+\frac{9s_1s_2}{2s_3^2\cosh x}.
$$

The first term is less than one by the coth bound. The increase of $\sinh y/y$ for $y>0$ gives both $s_3>3s_1$ and $s_3>(3/2)s_2$, making the second term strictly less than one as well. For the path $I+tV_i+t^2\kappa w_i(N_i-q_\beta I)$ the $t^2$ coefficients of $z$ and $u$ are $cw_i/(c-1)^2$ and $cw_i(\kappa+(1+c)/(c-1))$. In the root Gibbs scale $\operatorname{diag}(1,c)$, the off-diagonal entry is $t\sqrt c\,v_i$ up to conjugation. Its eigenvalue shifts are $\mp cw_i/(c-1)$ at order two before the occupation shift. Taking the eigenvalue ratio gives the stated coefficient of $u$. Undoing the rescaling in the cubic deficit multiplies its fourth coefficient by $1/(1+c^3)$. Completing the square gives

$$
\kappa_\beta=-\frac{1+c}{c-1}-\frac{d_1}{2d_2(c-1)^2},
\qquad
a_\beta=\frac{1}{1+c^3}\left(\frac{c}{(c-1)^2}\right)^2
           \left(c_2-\frac{d_1^2}{4d_2}\right)>0 .
\tag{32.5}
$$

For a positive-sign pair, the product of the two one-mode corrected curves solves the second-order stationary equation. Each one-mode differential vanishes through order two on the occupation line by (32.5), on the coherence plane by cap nullity and phase parity, and on the scalar line by cubic homogeneity. The full product derivative identity from §31 therefore gives stationarity at order two against all pair directions. The order-two cross term is $V_iV_j$. The product deficit is the sum of each individual deficit times the other factor's cubic mass, so its fourth coefficient is $a_\beta(w_i^2+w_j^2)$. The higher terms of the product path leave this coefficient unchanged since $Q_b(V,\cdot)=0$ on centered directions at saturation.

For a negative-sign pair the passive $U(2)$ action preserves the equal-cap Gibbs state and $L$, as in §26. In the two-mode algebra the corrected jumps are the literal jumps times minus the total parity, so the equal-rate jump sums are invariant under this action. Rotation to one letter gives the quartic $a_\beta(w_i+w_j)^2$. Rotating the occupation correction back supplies the exchange term $`\kappa_\beta(v_i\overline{v_j}C_i^\ast C_j+v_j\overline{v_i}C_j^\ast C_i)`$. The square in (32.4) supplies the positive-sign products and the commutator supplies the negative-sign exchange and the diagonal occupations. The sum is centered and of degree two. This proves the formula and its stationarity after lifting to the full system. $\square$

**Lemma 32.3 (graph and directionwise quartic bounds).** For $m>0$ use the Lovász theta convention

$$
\vartheta(G)=\max\left\{\sum_{i,j}Z_{ij}\ \middle|\ 
 Z=Z^{\mathsf T}\succeq0,\ \operatorname{Tr}Z=1,\ Z_{ij}=0\ \text{on edges}\right\}.
$$

Then $\|V\|^2\le\vartheta(G_V)m$ and $\Phi(V)\ge m^2/\vartheta(G_V)$. Alternatively, given $K\ge1$ and $\|V\|\le K\sqrt m$, choose an integer $r\ge2$ with $(2r-1)!!>2K^{2r}$. Then

$$
\Phi(V)\ge\frac{m^2}{4\binom{r}{2}}.
\tag{32.6}
$$

Both bounds concern the actual signed letters and complex amplitudes and are independent of the odds.

Proof. Each active $F_i=V_i/\sqrt{w_i}$ is a Hermitian involution. For any unit vector $\psi$, the real Gram matrix of $F_i\psi$ has diagonal one and vanishes at negative edges. Weighting by $\operatorname{diag}(\sqrt{w_i/m})$ on both sides gives a feasible matrix with objective $\|V\psi\|^2/m$. For $x_i=w_i/m$, the quartic divided by $m^2$ is $1-2\sum_{i<j:\,\varepsilon_{ij}=1}x_ix_j$. The maximum of the commuting edge sum on the probability simplex is $(1-1/k)/2$ for the largest commuting clique size $k$. Indeed, a maximizer of minimum support cannot assign positive mass to two nonadjacent vertices in the commuting graph, since redistribution of their joint mass is affine and a maximizing endpoint reduces the support. On a clique the formula follows from Cauchy–Schwarz, with equality for uniform mass on a largest clique. That clique is independent in $G_V$ and its uniform rank-one SDP witness gives $k\le\vartheta(G_V)$.

For the directionwise bound normalize $m=1$ and write $\sigma=\Phi(V)$. Two independent draws with law $(w_i)$ repeat a label or anticommute with probability $\sigma$. For each pairing of $2r$ positions, put an independently drawn label in both positions of each pair. By the union bound, the weight of assignments with distinct pairwise commuting labels is at least $1-\binom r2\sigma$. Such a word in the $F_i$ has ordinary normalized trace one and is counted in a unique pairing. Words with odd multiplicity of any label flip that occupation bit and have trace zero. Other words reduce by exchanges to $\pm I$ and have a compatible pairing. The sum of bad assignment weights over pairings bounds the absolute negative contribution. The ordinary normalized trace $\operatorname{tr}$ therefore satisfies

$$
K^{2r}\ge\operatorname{tr}V^{2r}
\ge (2r-1)!!\left(1-2\binom r2\sigma\right).
$$

The choice of $r$ gives (32.6), and homogeneity gives the claim for general $m$. $\square$

### 32.3. Bounded-Bohr similarity and the analytic comparison path

**Lemma 32.4 (Bohr-band similarity at arbitrary frequencies).** Let $A>0$ be a finite matrix and let $R$ be any complex matrix with entries supported on $|\log a_i-\log a_j|\le B_0$ in an $A$-eigenbasis. Then for real $s$,

$$
\|A^sRA^{-s}\|\le e^{B_0|s|}\|R\|.
\tag{32.7}
$$

Proof. For unit vectors $\xi,\zeta$, the matrix coefficient $f(z)=\langle \xi,A^{iz} R A^{-iz}\zeta\rangle$ is a finite sum of $e^{i\omega z}$ with $|\omega|\le B_0$. Its real-axis modulus is at most $\|R\|$. In the upper half-plane $e^{iB_0z}f(z)$ has only nonnegative frequencies and is bounded there by the sum of the absolute coefficients of the finite sum. For $\epsilon>0$, divide this shifted sum by $1-i\epsilon z$. On the real axis the denominator has modulus at least one, and on upper semicircles its modulus is at least $\epsilon|z|$, since $|1-i\epsilon z|^2=1+2\epsilon\operatorname{Im}z+\epsilon^2|z|^2$. Apply the maximum principle on these half-disks, let the radius tend to infinity and then let $\epsilon$ tend to zero. This gives $|f(z)|\le e^{B_0\operatorname{Im}z}\|R\|$ for $\operatorname{Im}z\ge0$. In the lower half-plane use $e^{-iB_0z}$ and $1+i\epsilon z$. Evaluate at $z=-is$ and take the supremum over the vectors. The norm bound is independent of the number and spacing of frequencies. This extends the similarity step used in Theorem 28.2 to complex matrices on the analytic path. $\square$

For general actual odds and any real $\kappa$ use the homogeneous degree-two correction in the first-chaos amplitudes

$$
W_{b,\kappa}(V)=\tfrac12(V^2-mI)
   +\kappa\left(\tfrac12[P,P^\ast]+\sum_i(\tfrac12-q_i)w_i I\right).
\tag{32.8}
$$

When $\kappa=\kappa_\beta$ this reduces to (32.4) at saturation. When $\kappa=0$ it gives the correction that will be used for small caps. At the actual odds the occupation part is $\kappa\sum_i w_i(N_i-q_iI)$. The other terms are $V_iV_j$ at positive signs and the exchange term of Lemma 32.2 with $\kappa$ at negative signs. Each has degree two and Gibbs mean zero. The log $D$ charges of $V_i$ are $\pm b_i$. The products on positive pairs have charges $\pm b_i\pm b_j$, those on negative pairs have charges $\pm(b_i-b_j)$, and the occupations have charge zero. Thus the comparison path and its image under $L$ have absolute $\log A$ charges at most $B_0=2\beta/3$ in (32.7).

For $m>0$ set $t=\sqrt m$, $U=V/t$, $u_i=v_i/t$, $W=W_{b,\kappa}(U)$ and $H(z)=zU+z^2W$. If $\|U\|\le K$, the common occupation phase at $\pi/2$ takes $U$ to $U'=iP_U-iP_U^\ast$, where $`P_U=\sum_i u_i C_i^\ast=(U-iU')/2`$. Thus $\|P_U\|\le K$ and

$$
\|W\|\le C_W:=\tfrac12(K^2+1)+|\kappa|(K^2+\tfrac12).
\tag{32.9}
$$

The actual corrected jumps are $J_j=C_j\prod_{i:\,\varepsilon_{ij}=-1}(I-2N_i)$. Each $J_j$ commutes with the letters of the other modes. The commutator with its own creation letter is a unitary parity product. In particular $\|[J_j,U]\|=\|[J_j,P_U]\|=|u_j|$ and $`[J_j,P_U^\ast]=0`$. The commutator product rule in (32.8) gives $\|[J_j,W]\|\le(1+|\kappa|)K|u_j|$. For Hermitian $H_0$ write

$$
\Gamma(H_0)=\sum_j\bigl(p_j[J_j,H_0]^\ast[J_j,H_0]
                     +q_j[J_j^\ast,H_0]^\ast[J_j^\ast,H_0]\bigr).
$$

For real $t$, the adjoint jumps have the same commutator norms on $H(t)$ as the lowering jumps. Since $\sum_j|u_j|^2=1$ and $p_j+q_j=1$,

$$
\|H(t)\|\le K|t|+C_Wt^2,\qquad
\|\Gamma(H(t))\|^{1/2}\le |t|+(1+|\kappa|)Kt^2.
\tag{32.10}
$$

In addition the scalar sum $\sum_j\|[J_j,H(t)]\|^2$ is at most the square of the right side of (32.10).

**Lemma 32.5 (uniform analytic value and transverse derivative).** Let $f(z)$ and $h(z;Z)$ denote the analytic continuations along $I+H(z)$ of $\Delta_{3,\beta}$ and its derivative against a fixed Hermitian transverse $Z$. They are holomorphic on a common disk $|z|<r_0$, with bounds $C$ and $C\sqrt{E_2(Z)}$ there. The radius and constants can be chosen with only bounds on $\beta$, $K$ and $|\kappa|$. Define

$$
\begin{aligned}
G_b(U)&=Q_b(W,W)+3T_b(U,U,W)+R_b(U,U,U,U),\\
F_b(Z)&=2Q_b(W,Z)+3T_b(U,U,Z).
\end{aligned}
$$

Then for $|t|\le r_0/2$,

$$
\begin{aligned}
\Delta_{3,\beta}(I+H(t))
 &=t^2Q_b(U,U)+t^4G_b(U)+O(|t|^6),\\
D\Delta_{3,\beta}(I+H(t))[Z]
 &=t^2F_b(Z)+O(|t|^3\sqrt{E_2(Z)}).
\end{aligned}
\tag{32.11}
$$

Proof. Write $R_{[a]}=A^aRA^{-a}$ for real $a$. Choose $r_0>0$ with $e^{B_0}(Kr_0+2C_W r_0^2)\le1/16$. By Lemma 32.4, $H(z)_{[a]}$ and $(LH(z))_{[a]}$ have norm at most $1/16$ for $|a|\le1$, since $LH(z)=zU+2z^2W$. For $s\ge0$ put $R_s=(A+sI)^{-1}$, $T_s=A^{1/2}R_s^{1/2}$ and $B_s=A^{1/2}R_s$. The log difference at $M(z)=G(I+H(z))G$ extends by

$$
\ell(z)=\sum_{j\ge1}(-1)^{j-1}\int_0^\infty
  B_s H(z)(T_s^2H(z))^{j-1}B_s\,ds .
\tag{32.12}
$$

For real $z$ this is the logarithmic resolvent identity expanded in a Neumann series. Conjugation replaces each $H(z)$ in the integrand by $H(z)_{[a]}$. For complex $z$ apply scalar Cauchy–Schwarz to the matrix coefficients in the integral. The middle product has norm at most $(1/16)^j$, $\|T_s\|\le1$, and $\int_0^\infty B_s^2ds=I$. The series therefore converges holomorphically with $\|\ell(z)_{[a]}\|\le1/15$ for $|a|\le1$.

Let $X_z=I+H(z)$ and $M=M(z)$. The cubic mass and energy obey the exact identities

$$
\begin{aligned}
A^{-3/2}M^3 A^{-3/2}&=(X_z)_{[-1]}X_z(X_z)_{[1]},\\
A^{-3/2}M^2G LH(z)G A^{-3/2}&=(X_z)_{[-1]}X_z(LH(z))_{[1]} .
\end{aligned}
$$

The mass product differs from $I$ in norm by at most $(17/16)^3-1<1/2$. Since $\operatorname{Tr}D=1$, $|T-1|<1/2$ and $\log T$ is given by its series about one. For any matrix $B$, $\|D^{1/2}B D^{1/2}\|_1\le\|B\|$. The identities therefore bound $\|M^3\|_1$ and the energy uniformly. They give the holomorphic scalar bound with the exact mass term of (32.1).

For derivatives put $Y=GZG$ and $K_z=3\ell(z)-(\log T)I$. The entropy differential on the real path is $\operatorname{Tr}(M^2Y+MYM+YM^2)K_z$. In differentiating the trace of the logarithm, the scalar mass derivative cancels the corresponding term from $T\log T$. Cycling $Y$ to the exterior gives the coefficient $D^{1/2}B D^{1/2}$ paired with $Z$, where

$$
B=(X_z)_{[-1/2]}(X_z)_{[1/2]}(K_z)_{[1]}
 +(X_z)_{[-1/2]}K_z(X_z)_{[1/2]}
 +(K_z)_{[-1]}(X_z)_{[-1/2]}(X_z)_{[1/2]}.
$$

For the energy differential, set $N_L=G LH(z)G$. Its two terms, before multiplication by $9/8$, are $\operatorname{Tr}Y(MN_L+N_LM)$ and $\operatorname{Tr}M^2G L(Z)G$. In the first trace the corresponding $B$ is $(X_z)_{[-1/2]}(LH(z))_{[1/2]}+(LH(z))_{[-1/2]}(X_z)_{[1/2]}$. In the second trace it is $(X_z)_{[-1/2]}(X_z)_{[1/2]}$ paired with $L(Z)$. All these coefficients are bounded in operator norm on the disk. For the scalar pairing, $|\operatorname{Tr}D^{1/2}B D^{1/2} Z|\le\|B\|_D\|Z\|_D$ and $\|B\|_D\le\|B\|$ by Schatten Hölder. The KMS-orthogonal Wick basis of §24 allows $L$ to be moved from $Z$ onto the last $B$. Modular conjugation preserves Wick degree, and the product of two words has degree at most the sum of their degrees, by reduction of the local letters. That $B$ has degrees at most four, so $\|L(B)\|_D\le4\|B\|_D$. This gives a uniform derivative bound by a multiple of $\|Z\|_D$, hence by a multiple of $\sqrt{E_2(Z)}$ since $E_2(Z)\ge(9/2)\|Z\|_D^2$. The argument applies to all transverse degrees and charges.

The common $\pi$ phase sends $U$ to $-U$ and fixes $W$, so the scalar function is even. Its constant term is zero and its second and fourth coefficients are those in (32.11). The derivative has zero constant coefficient and $2Q_b(U,Z)=0$ by Wick degree orthogonality. Its second coefficient is $F_b(Z)$. Cauchy's coefficient bounds and a geometric sum on the half-radius give the two remainders. $\square$

### 32.4. Local changes of coefficients and the tracial endpoint

**Lemma 32.6 (quartic and dual derivative under detuning).** Fix $\beta>0$, take $\kappa=\kappa_\beta$ in (32.8), and put $x_i=|u_i|^2$ and $\delta_b=\sum_i(\beta-b_i)x_i$ for normalized $U$ with $\sum_i x_i=1$. Then

$$
|G_b(U)-a_\beta\Phi(U)|\le C\delta_b,\qquad
|F_b(Z)|\le C\sqrt{\delta_b}\sqrt{E_2(Z)}
\tag{32.13}
$$

for every transverse $Z$. The constants can be chosen jointly on $0<\beta_0\le\beta\le B<\infty$.

Proof. By phases, $G_b$ is a homogeneous quartic with monomials $x_i^2$ and $x_ix_j$. On setting all other amplitudes to zero, (32.8) reduces to the corresponding subsystem correction, with its own Gibbs centering. Localization gives the one-mode coefficient from that mode and the pair coefficient from the two-mode quartic after subtracting its two one-mode terms. The local matrix dimension is at most four. The Gibbs roots stay uniformly positive on the odds intervals or squares. In these local systems the Gibbs matrices and the centered occupation coordinates depend smoothly on the odds, and the positive matrix logarithm and scalar mass logarithm are smooth in a common neighborhood of equilibrium. This follows from the resolvent formula for the matrix logarithm, including when eigenvalues coincide. The Taylor coefficients have bounded first odds derivatives on these compact sets. The same bounds are joint in the cap on $[\beta_0,B]$ by (32.5), with a maximum over the two pair signs. Comparing to the active cap for the same signed amplitudes, the one-mode error is bounded by $C d_i x_i^2$ and the pair error by $C(d_i+d_j)x_ix_j$, where $d_i=\beta-b_i$. Their sum is $C\delta_b$.

The functional $F_b$ is supported on the centered occupation line at each mode and on the two-flip sector of each pair. For the $Q_b$ term this follows from (32.8) and quadratic Wick orthogonality. For $T_b$, localization with both first inputs on the same mode leaves its occupation line by that mode's $\pi$ phase. For distinct input modes the two independent $\pi$ phases require one flip on each. This includes both the double-creation and exchange orientations and their adjoints. These sectors are orthogonal for $E_2$, by the Wick basis underlying (24.2), even with coincident charges.

Use the centered occupations $N_i-q_iI$ and real Hermitian combinations of the literal pair orientations as local coordinates at both the actual and cap odds. The local $E_2$ matrices have uniform positive lower and finite upper eigenvalue bounds on the compact sets, because (24.2) controls the KMS norm and the local Gibbs matrices are uniformly positive. The subsystem energy norm is preserved by lifting. In these coordinates each local coefficient list of $F_b$ is smooth and vanishes at saturation by Lemma 32.2. Bounded first odds derivatives and the quadratic dependence on the first-chaos amplitudes bound the local actual dual energy norms by $Cd_ix_i$ and $C(d_i+d_j)\sqrt{x_ix_j}$. The square of the full dual norm is bounded by

$$
C^2\left[\sum_i d_i^2 x_i^2+
              \sum_{i<j}(d_i+d_j)^2 x_ix_j\right]\le 2\beta C^2\delta_b .
$$

Here $\sum_i d_i x_i^2+\sum_{i<j}(d_i+d_j)x_ix_j=\delta_b$. This gives (32.13) with uniform constants on the stated interval. $\square$

**Lemma 32.7 (tracial correction and small-cap comparison).** At $\beta=0$, the transverse quartic minimization of Lemma 32.2 has the unique correction $W_{b,0}(V)=(V^2-mI)/2$. The minimum is $(15/8)\Phi(V)$, and the order-two transverse derivative at that correction vanishes. For $0\le b_i\le\beta$ near zero, use $W_{b,0}(U)$ in the actual chart. For normalized $U$ and arbitrary transverse $Z$ the coefficients obey

$$
|G_b(U)-\tfrac{15}{8}\Phi(U)|\le C\beta,\qquad
|F_b(Z)|\le C\beta\sqrt{E_2(Z)}.
\tag{32.14}
$$

Proof. At the tracial cap write $\operatorname{tr}$ for normalized ordinary trace. The energy is $(9/8)\operatorname{tr}((2H+H^2)LH)$ on $X=I+H$, since $\operatorname{tr}LH=0$. Through degree four the mass-normalized entropy on the centered slice has terms

$$
\tfrac92\operatorname{tr}H^2+\tfrac92\operatorname{tr}H^3
+\tfrac34\operatorname{tr}H^4-\tfrac92(\operatorname{tr}H^2)^2 .
$$

Indeed, the coefficients of $3(1+x)^3\log(1+x)$ from degree one through four are $3,15/2,11/2,3/4$, and the mass is $T=1+3\operatorname{tr}H^2+\operatorname{tr}H^3$. Subtracting $T\log T$ gives the displayed terms. With $\alpha_3(0)=1/2$, the quadratic deficit is $(9/4)\operatorname{tr}H(L-\mathrm{Id})H$. Its cubic term is $(9/8)\operatorname{tr}H^2(L-2\mathrm{Id})H$, where $\mathrm{Id}$ is the identity map. Put $V_{(2)}=V^2-mI$, which has degree two. For $H=tV+t^2W$, trace symmetry of $L$ gives the quartic terms containing $W$ as

$$
\tfrac94\bigl(\operatorname{tr}W(L-\mathrm{Id})W-\operatorname{tr}V_{(2)}W\bigr).
$$

The other terms are $-(3/8)\operatorname{tr}V^4+(9/4)m^2$. Completing the square in degree two and using the strict quadratic cost in higher degrees gives the unique correction $V_{(2)}/2$. It lowers the coefficient by $(9/16)(\operatorname{tr}V^4-m^2)$ and leaves

$$
\tfrac{15}{16}(3m^2-\operatorname{tr}V^4)=\tfrac{15}{8}\Phi(V).
$$

To obtain the last equality, $V_i^2=w_iI$ and words with any odd flip count have zero trace. For each pair the six words with two copies of each letter contribute $(4+2\varepsilon_{ij})w_iw_j$. The minimizing equation gives the claimed vanishing of the transverse derivative coefficient. This calculation uses the same tracial quartic as §31.

For the comparison at small caps, $W_{b,0}(U)$ is still centered in the actual Gibbs state by (32.2). In the one- and two-mode calculations of Lemma 32.6 the cap coefficient $\alpha_3(\beta)$ depends smoothly on $\beta$ at zero by (32.1), and the actual coordinates and local energies stay uniformly controlled. Comparing the parameters $(\beta,b_i,b_j)$ to zero gives a $C\beta$ bound on each quartic coefficient difference. In the same occupation and two-flip coordinates the dual coefficients are bounded by $C\beta x_i$ and $C\beta\sqrt{x_ix_j}$. Summing the quartic errors and the squared dual bounds uses $\sum_i x_i^2+\sum_{i<j}x_ix_j\le1$. This proves (32.14). $\square$

### 32.5. The physical comparison and the uniform neighborhood

The bounded-Bohr clause of Proposition 29.2 supplies the entropy remainder at the real base $X_*=I+H(t)$. Its weighted estimates use (32.7) with band $B_0$ on $H(t)$ and with band $jB_0$ on the $j$-th log term of (32.12), since the resolvent factors have charge zero and matrix multiplication adds charges. The similarity factors at exponent $1/2$ are $k=e^{B_0/2}$ and $k^j$. In particular, that clause applies with $B_0=2\beta/3$, including zero, and with arbitrary $\log D$ charges for the direction. The logarithmic-band companion also gives an alternative entropy comparison and transverse remainder. Its unit-width bands of $\log A$ have block displacement $|d|\le\lceil B_0\rceil+1$ on this base, so its square-root weighted sum is bounded by

$$
\|H(t)\|\sum_{|d|\le\lceil B_0\rceil+1}\sqrt{1+|d|}.
$$

The commutator sum in its Corollary 3.1 is controlled by (32.10). We use Proposition 29.2 for the explicit bounded-Bohr coefficient below. [Cubic logarithmic-band companion, Theorem 1.2 and Corollary 3.1](WU_CUBIC_LOGARITHMIC_BANDS.md) · [PR #141](https://github.com/the-omega-institute/trureturing-source-theories/pull/141)

For $X=I+H$ on the Gibbs-mean-one slice use $V$ equal to the whole first chaos of $H$ and $X_*=I+V+W_{b,\kappa}(V)$. Write $e=\|H\|$, $H_*=X_*-I$, $Z=X-X_*$ and $\tau=\max(\|H_*\|,\|H\|)$. The difference $Z$ is transverse. Wick orthogonality in the Gibbs trace gives $m\le\operatorname{Tr}DH^2\le e^2$, so $t=\sqrt m\le e$. For $e\le1$, (32.10) gives $\tau\le (1+K+C_W)e$ and $\|\Gamma(H_*)\|^{1/2}\le (1+(1+|\kappa|)K)e$. At $V=0$ set $X_*=I$. All endpoints are positive when $e$ is small enough.

For a functional $F$ write $R_F(X,X_*)=F(X)-F(X_*)-DF(X_*)[Z]$. Proposition 29.2 gives $R_{\operatorname{Ent}_3}\le[1+(174+18k)\tau]\operatorname{Ent}_2(Z)$ for $\tau\le\min(1/8,1/(4k))$. Here $\operatorname{Tr}A^2 GZG=\operatorname{Tr}DZ=0$, so the quadratic form there is exactly the centered mass-normalized coefficient.

In the paired cubic energy proof of Proposition 28.5, keep the commutator squares inside the trace. In its notation put $Y=GZG$, $B_j=[J_j,H_*]$, $c_j=e^{b_j/3}$ and $k_j=(9/4)p_j$. The pure quadratic term is bounded below by $(1-\tau)E_2(Z)$. For the cross term apply Cauchy–Schwarz before taking norms of $B_j$. The first squared sum is $E_2(Z)$ as in Proposition 28.5. The other squared sum is

$$
\sum_j k_j\bigl(c_j^3\|B_j^\ast GY\|_2^2+\|B_j GY\|_2^2\bigr)
=\tfrac94\operatorname{Tr}YG\Gamma(H_*)GY
\le\tfrac94\|\Gamma(H_*)\|\operatorname{Tr}AY^2 .
$$

The equality uses $p_j c_j^3=q_j$ and $[J_j^\ast,H_*]=-B_j^\ast$, each at the actual odds. The transverse degree bound in (24.2) gives $E_2(Z)\ge(9/2)\operatorname{Tr}AY^2$. The twice-real cross term therefore costs at most $\sqrt{2\|\Gamma(H_*)\|}E_2(Z)$. Finally Theorem 24.1 gives $\alpha_3(\beta)\operatorname{Ent}_2(Z)\le(1-\eta/2)E_2(Z)$ with $\eta=2/(1+e^{\beta/2})$, since degree $d\ge2$ has relative gap at least $\eta(d-1)/d$. Combining the two remainders gives

$$
\begin{aligned}
\Delta_{3,\beta}(X)\ \ge\ &\Delta_{3,\beta}(X_*)+
 D\Delta_{3,\beta}(X_*)[Z]\\
&+\bigl[\eta/2-(175+18k)\tau-\sqrt{2\|\Gamma(H_*)\|}\bigr]E_2(Z).
\end{aligned}
\tag{32.15}
$$

By (32.10), in a sufficiently small relative ball the bracket is at least $\eta/4$. The size of this ball, and the bounds in Lemma 32.5, can be chosen jointly under bounds on $\beta,K,|\kappa|$.

**Theorem 32.8 (cubic neighborhood for arbitrary signed multiplicities and actual odds).** Fix a finite $B\ge0$ and either a Lovász theta bound $\Theta\ge1$ or an operator norm ratio bound $K\ge1$. There exists $0<\rho<1$, depending only on $B$ and the chosen bound, with the following property. Take any cap $0\le\beta\le B$, any finite signed-spin system of §24, arbitrary exchange signs, and arbitrary actual log odds $b_i\in[0,\beta]$ on every mode. Let $X=I+H$ be complex Hermitian with $\operatorname{Tr}(DX)=1$ and let $V$ be the whole first Wick chaos of $H$. In the graph version assume $\vartheta(G_V)\le\Theta$ when $V\ne0$. In the norm version assume

$$
\frac{\|V\|}{(\operatorname{Tr}DV^2)^{1/2}}\le K
\qquad(V\ne0).
$$

Both versions allow $V=0$. If $\|H\|\le\rho$, the actual deficit (32.1) satisfies $\Delta_{3,\beta}(X)\ge0$, with equality exactly at $X=I$. The radius allows arbitrary finite numbers of active and spectator modes and arbitrary higher-degree components and Bohr charges of $H$. In particular it includes the tracial cap and uses each system's own cap coefficient throughout the interval. [Wu v1, (3.54)–(3.55)][wu]

Proof. For the graph hypothesis use the norm control $K=\sqrt{\Theta}$ from Lemma 32.3 and put $\lambda=1/\Theta$. For the ratio hypothesis use the given $K$ and let $\lambda=1/(4\binom r2)$ with $r$ as in that lemma. In either case $\Phi(U)\ge\lambda$ for $m>0$ and normalized $U=V/\sqrt m$. The estimates that follow give a quantitative lower bound by the sum of a positive multiple of $m^2+E_2(Z)$ and $Q_b(V,V)/2$.

First fix an interval $\beta_0\le\beta\le B$ with $\beta_0>0$ and use $\kappa=\kappa_\beta$. Lemmas 32.5 and 32.6 give, with constants uniform on this interval,

$$
\begin{aligned}
\Delta_{3,\beta}(X_*)&\ge t^2 Q_b(U,U)
   + a_\beta\lambda t^4-Ct^4\delta_b-Ct^6,\\
|D\Delta_{3,\beta}(X_*)[Z]|&\le
C(t^2\sqrt{\delta_b}+t^3)\sqrt{E_2(Z)} .
\end{aligned}
$$

Use Young's inequality to absorb the derivative in (32.15) at a cost of $\eta E_2(Z)/8+C'(t^4\delta_b+t^6)$, where $C'$ is uniform since $\eta\ge2/(1+e^{B/2})$. By Lemma 32.1, $t^2 Q_b(U,U)\ge c_\beta t^2\delta_b$ with a positive uniform lower bound on $c_\beta$. By (32.5), $a_\beta$ also has a positive uniform lower bound. Taking $\rho$ smaller makes the $t^4\delta_b$ cost at most half the degree-one quadratic deficit and the $t^6$ cost at most half the quartic lower bound, using $t\le e$. This leaves

$$
\Delta_{3,\beta}(X)\ge
\tfrac12 Q_b(V,V)+\tfrac12 a_\beta\lambda m^2+\tfrac{\eta}{8}E_2(Z).
\tag{32.16}
$$

At any positive cap in this interval the first term is at least $(c_\beta/2)D_*$.

For the interval near zero use $\kappa=0$. The norm bounds, the analytic remainders, and (32.15) are uniform there, with the lower bound on $\eta$ from the finite upper cap. By (32.11) and (32.14) the comparison value is at least $t^2Q_b(U,U)+t^4((15/8)\lambda-C\beta)-Ct^6$. The derivative has modulus at most $C(t^2\beta+t^3)\sqrt{E_2(Z)}$. Young's inequality now costs $\eta E_2(Z)/8+C'(t^4\beta^2+t^6)$. The one-mode coefficient $Q_b$ is nonnegative by Lemma 32.1. Choose a positive threshold $\beta_0$ small enough that $C\beta+C'\beta^2\le(15/32)\lambda$ for $0\le\beta\le\beta_0$. Shrink the radius so the $t^6$ terms cost at most a further $(15/32)\lambda t^4$. This gives

$$
\Delta_{3,\beta}(X)\ge Q_b(V,V)+\tfrac{15}{16}\lambda m^2+\tfrac{\eta}{8}E_2(Z)
\qquad(0\le\beta\le\min(\beta_0,B)).
\tag{32.17}
$$

Combine the radii for the nonempty cap ranges. For $V=0$ the value and derivative at $X_*=I$ vanish and (32.15) directly gives a positive multiple of $E_2(H)$, which is strictly positive for nonzero transverse $H$ by (24.2). For $V\ne0$ the quartic lower term is strictly positive. The equilibrium has zero deficit by (32.1). $\square$

### 32.6. Proof provenance and remaining scope

The unequal-odds argument is from `wu-bounded-theta-cubic-unequal-odds.txt` at SHA-256 `36d7357d8baef21bfda17032d0a53f2f52cf6ae54f7026b11b4997ab1465cb99` and `wu-bounded-theta-unequal-odds-audit-20261201/audit.txt` at `4940c433292ab9c8bea561ea3642e581b8c30b799360447013665655708367ea`. The audit supplied the arbitrary-frequency transport for complex comparison paths, confirmed its use in the real entropy remainder, and verified the tracial endpoint and the joint finite-cap radius. The saturated correction, graph and norm estimates, and analytic coefficient argument use `wu-bounded-theta-cubic-theory-20261201/proof.txt` at `772a3416f0ce43a7127f13e53cd1542ab171e6af042fede09369229508315806`, independently checked in `wu-bounded-theta-audit-20261201/audit.txt` at `9c466ab8c85718951375fc5401c1c5bda65c4fc072c243ad67e2f67f1f037edb`. The weighted cross-term estimate in §32.5 uses §1 of `wu-cubic-physical-gamma-bregman-reverse-poincare-proof.txt`. Wu v1 supplies the physical setup, deficit and cap coefficient. Theorem 32.8 and its lemmas are ordinary mathematical proofs. [Wu v1][wu] · [Cubic logarithmic-band companion](WU_CUBIC_LOGARITHMIC_BANDS.md)

**Open problem 32.9 (unrestricted first chaos and the full Wu inequality).** A dimension-independent cubic radius for the general signed-spin system with unrestricted first chaos remains open. Theorem 32.8 concerns the relative neighborhood of equilibrium under either of its first-chaos bounds. The unrestricted global inequality (3.54) with coefficient (3.55), the full exact-time conjecture, and formal coverage of the results of §32 remain outstanding. [Wu v1, Conjecture 3.14 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E53)

## 追加锚（本行以下为增补区）

## 33. Wu’s equal-odds cubic inequality for two CAR modes at all temperatures

For two CAR modes at equal odds with both caps attained, a finite rational certificate joins the low- and high-temperature sectors across the remaining band. The relative neighborhoods of §§29–32 apply near Gibbs, and §§3–23 treat tracial-spectator regimes. The reference volume already treats two-level spectra, exponents near two, and tracial-spectator spectra with repeated middle roots. Theorem 33.1 supplies the all-spectrum conclusion at exponent three and equal attained odds. [Reference and control, §§32B–32D](017_032_REFERENCE_AND_CONTROL.md) · [Cubic logarithmic-band companion](WU_CUBIC_LOGARITHMIC_BANDS.md)

### 33.1. The physical inequality

**Theorem 33.1 (two equal-odds CAR modes).** Fix a finite $\beta\ge0$, set $r=e^{\beta/3}$, and let $a=(1+r^3)^{-1}$ and $b=r^3a$. Use the occupation order $00,01,10,11$ and zero-based matrix units $E_{ij}$. Put

$$
\begin{aligned}
D &= \operatorname{diag}(a,b)\otimes\operatorname{diag}(a,b),
& G &= D^{1/6}, & M &= GXG,\\
J_1 &= E_{01}-E_{23},
& J_2 &= E_{02}+E_{13},\\
K_J(X)&=\tfrac12\{J^\ast J,X\}-J^\ast XJ,
& L_\beta &= \sum_{j=1}^{2}\left(2aK_{J_j}+2bK_{J_j^\ast}\right).
\end{aligned}
\tag{33.1}
$$

For every complex Hermitian $X\succeq0$ in $M_4(\mathbb C)$, with $T=\operatorname{Tr}M^3$ and ordinary trace, the deficit

$$
\begin{aligned}
\Delta_r(X)&=\tfrac98\operatorname{Tr}\bigl(M^2G L_\beta(X)G\bigr)
    -\alpha(r)\left[\operatorname{Tr}(M^3\log M^3)
           -T\log T-\operatorname{Tr}(M^3\log D)\right],\\
\alpha(r)&=
\begin{cases}
\dfrac{3(r^2-1)}{4(r^2+r+1)\log r},&r>1,\\[4pt]
\tfrac12,&r=1
\end{cases}
\end{aligned}
\tag{33.2}
$$

is nonnegative, and it is zero exactly at $X=cI$ for real $c\ge0$. The entropy uses the continuous extension $0\log0=0$, including when $T=0$. Every nonzero singular input has strictly positive deficit.

Proof. The symmetric embedding in Wu v1 (2.4) at $s=3$, $s'=3/2$ gives $G=D^{1/6}$ and the prefactor $ss'/4=9/8$. Equation (3.21) gives the displayed density at $\mu_1^4=\mu_2^4=e^\beta$. In the positive-generator convention $\Phi_\tau=e^{-\tau L_\beta}$, differentiation of (3.26) gives rate $1$ on off-diagonal entries and the diagonal generator entries $2b(X_{00}-X_{11})$ and $2a(X_{11}-X_{00})$ on one mode. The preceding mode is conjugated by the parity sign in (3.25)–(3.27), taking $E_{01}+E_{23}$ to $E_{01}-E_{23}$. These are the two summands of (33.1). At $\beta>0$, the source coefficient (3.55) specializes to

$$
\alpha_3^\ast(\beta)
 =\frac{(9/2)\sinh(\beta/6)\sinh(\beta/3)}{\beta\sinh(\beta/2)}
 =\frac{3\sinh u}{2u(1+2\cosh u)},\qquad u=\log r .
\tag{33.3}
$$

The last expression is (33.2), with limit $1/2$ at $u=0$. Comparing the power series of $3\sinh u$ and $u(1+2\cosh u)$ gives $\alpha(r)\le1/2$ on $r\ge1$. Wu’s entropy in (2.1) gives the bracket of (33.2). [Wu v1, (2.1) and (2.4)](https://arxiv.org/html/2610.33686v1#S2.E1) · [Wu v1, Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54)

Positive scaling of $X$ scales $\Delta_r$ cubically. The two logarithms involving the scaling of $M^3$ and its mass cancel. For $X\ne0$ let $\lambda=\lambda_{\max}(M)$, and write $x=(m,n,q,1)$ for the increasing spectrum of $M/\lambda$ in any complex orthonormal eigenframe. Put $\delta=\Delta_r(X)/\lambda^3$ and $g=(r^{-2},r^{-1},r^{-1},1)$.

The hot theorem covers every input for $1\le r\le\exp(29/600)$, or $0\le\beta\le29/200$. The cold continuation and its predecessor cover every input for $r\ge6/5$, with the predecessor starting at $7/5$. Both give scalar-only equality. Since $1+29/600+(29/600)^2/2-1049/1000=361/720000>0$, it suffices to fill the closed band $[1049/1000,6/5]$.

On the larger closed band $[26/25,7/5]$, the lower spectral theorem covers $m\le r^{-2}$ in every complex frame, with strict positivity off the scalar ray. This includes $m=0$ and the common wall. The far-upper theorem gives $\delta>10^{-5}$ for $m\ge r^{-2}+1/256$ or for $m\ge r^{-2}$ with either $n\le r^{-1}-1/128$ or $q\ge r^{-1}+1/128$. The remaining upper spectra satisfy

$$
0\le m-r^{-2}<1/256,\qquad r^{-1}-1/128<n\le q<r^{-1}+1/128 .
\tag{33.4}
$$

For $d=\|x-g\|_\infty>0$, write $x=g+dh$. Then $0<d\le1/128$, $h_0\ge0$, $h_1\le h_2$, $h_3=0$ and $\|h\|_\infty=1$. Lemma 33.2 gives strict positivity there.

At $d=0$ on the intermediate band the occupation value is zero. In (33.9) below the Gibbs values are $L_0=G_0=G_2=B_1=0$ and $P_i=A_i/2>0$ for $i=0,2$. The singleton squares force $t_0=t_3=0$ at equality. The retained charge terms force $z_0=1$ and $z_3=-1$ because $B_0,B_2>0$. Hence the bottom and top eigenlines are the $00$ and $11$ occupation lines, respectively, and the repeated middle eigenspace is the odd plane. This places $M/\lambda$ at $D^{1/3}/\lambda_{\max}(D^{1/3})$ and makes $X$ scalar. At $\beta=0$ the hot theorem applies, $D=I/4$, and the flat Gibbs spectrum already forces $X$ to be scalar. The scalar ray attains equality since $L_\beta(I)=0$ and $M^3=c^3D$ there. At $c=0$ all terms vanish by the continuous convention. $\square$

### 33.2. The complex frame estimate on the upper cone

**Lemma 33.2 (upper Gibbs cone).** Under (33.1)–(33.2) let $1049/1000\le r\le6/5$. Suppose the sorted spectrum $x$ of $M/\lambda$ is $g+dh$, with $0<d\le1/128$, $\|h\|_\infty=1$, $h_0\ge0$, $h_1\le h_2$, and $h_3=0$. Then $\delta>0$ for every complex orthonormal eigenframe.

Proof. With eigenvectors $\psi_i$, use the directed weights $W_{ij}=\sum_\ell|\langle\psi_i,J_\ell\psi_j\rangle|^2$ in target-source order. Put $F_{\rm occ}=\operatorname{diag}(1,0,0,-1)$, $z_i=\langle\psi_i,F_{\rm occ}\psi_i\rangle$, $\gamma=9/[4(1+r^3)]$ and $T_x=\sum_i x_i^3$. Using $GJ_\ell G^{-1}=r^{-1/2}J_\ell$ in (33.1) gives normalized energy $\gamma\sum_{ij}W_{ij}(r x_i-x_j)^2(r x_i+x_j)$. The row-plus-column weight is $2$ at each index and the row-minus-column weight is $2z_i$. Using $\log D=\log(ab)I-3(\log r)F_{\rm occ}$ gives the centered representation

$$
\begin{aligned}
\delta&=H_c T_x+\alpha(r)\bigl[T_x\log(T_x/4)-\sum_i x_i^3\log x_i^3\bigr]
        +\sum_{ij}W_{ij} f(x_i,x_j),\\
f(v,w)&=\tfrac12 B_c(v^3-w^3)+c_r(v-w)^2(v+w)+e_r(v-w)^3,\\
H_c&=\gamma(r-1)^2(r+1)+\alpha(r)\log(4ab),\\
c_r&=\gamma r(r+1)/2,\qquad e_r=\gamma r(r-1)/6,\qquad
B_c=\frac{2\gamma r(r-1)(r^2+4r+1)}{3(r^2+r+1)} .
\end{aligned}
\tag{33.5}
$$

Let $d_i=x_{i+1}-x_i$ and $s_i=x_{i+1}+x_i$ for $0\le i\le2$. For $i\le j$, let $U_{ij}$ be the sum of $W_{ab}$ over $a>j$, $b\le i$, and $D_{ij}$ the sum in both directions across those cuts. Write $R_i=\sum_{k>i}z_k$ and

$$
\begin{aligned}
A_i&=c_r d_i^2 s_i,\qquad B_i=B_c(x_{i+1}^3-x_i^3)+2e_r d_i^3,\\
E'_{ij}&=3e_r d_i d_j\bigl(d_i+d_j+2d_1\,\mathbf1_{(i,j)=(0,2)}\bigr),\\
Z_{ij}&=c_r d_i d_j(s_i+s_j)-E'_{ij}\qquad(i<j).
\end{aligned}
\tag{33.6}
$$

Expanding the differences in $f$ over crossed increments gives the frame sum $\sum_i(A_iD_{ii}+B_iR_i)+\sum_{i<j}(Z_{ij}D_{ij}+2E'_{ij}U_{ij})$. The signed crossing mass is $2R_i$ for a single cut and $2U_{ij}-D_{ij}$ for the mixed terms. The coefficients $Z_{ij}$ are nonnegative because the sum of the two level sums dominates the assigned sum of increments and $c_r\ge3e_r$. In the ordered occupation frame all four nonzero weights are forward edges $(0,1),(0,2),(1,3),(2,3)$. Its frame sum is $2\sum_i A_i-\sum_i B_i+Z_{01}+Z_{12}$.

Let $t_i$ be the squared norm of the projection of $\psi_i$ on the odd plane. Set $y_0=1-2t_0$, $y_3=1-2t_3$, $u=t_0+t_1-1$, $v=|R_1|$ and $w=1-v$. The singleton cuts have $D_{00}=(3+y_0^2)/2$ and $D_{22}=(3+y_3^2)/2$ by incidence and $W_{ii}=t_i(1-t_i)$. For $H=2\sum_{k>1}|\psi_k\rangle\langle\psi_k|-I$, $D_{11}=\operatorname{Tr}(H L_0^{\rm tr}(H))/4$, where $L_0^{\rm tr}$ is (33.1) at $\beta=0$. Write the even and odd diagonal blocks of $H$ as $uI+A$ and $-uI+C$ with $A,C$ traceless. The equation $H^2=I$ gives $\operatorname{Tr}A^2=\operatorname{Tr}C^2$. The tracial generator weights these two traceless blocks by $2$, the scalar parity part by $4$, and the off-diagonal blocks by at least $1$. Since $\operatorname{Tr}H^2/4=1$, the energy gives $D_{11}\ge1+(\operatorname{Tr}A^2+\operatorname{Tr}C^2)/4+3u^2$. The charge $v=|\operatorname{Tr}(F_{\rm occ}H)|/2$ satisfies $v^2\le\operatorname{Tr}A^2/2$, giving $D_{11}\ge1+v^2+3u^2$. The adjacent identities are $D_{01}=D_{11}/2-y_0u-u^2$ and $D_{12}=D_{11}/2+y_3u-u^2$. The singleton bounds $D_{01}\ge(1+y_0^2)/2$ and $D_{12}\ge(1+y_3^2)/2$ follow since each mutual edge is at most $1$. For a unit vector $\eta$ the four Hermitian CAR quadratures applied to $\eta$ are real-orthonormal. Apply real Bessel to the other unit vector $\xi$ and to $\mathrm i\xi$ and add. The resulting sum of four squared complex amplitudes is twice the mutual edge weight for the two lines.

Put $a_0=2t_0$, $a_3=2t_3$, $S=a_0+a_3$ and $F=a_0-a_3$. Expanding the two literal jump amplitudes gives $D_{02}=W_{03}+W_{30}$ as $P^2+Q^2$ plus twice the real part of a product of the even and odd two-line determinants, where $P=\sqrt{(1-t_0)t_3}$ and $Q=\sqrt{t_0(1-t_3)}$. The absolute value of that product is at most $PQ$. Since $(P+Q)^2\le\min(1,S)$ and $P^2-Q^2=t_3-t_0$, we get $D_{02}\ge\max(1,1/S)F^2/4$ for $S>0$, also when $P=Q=0$.

Write $Z_0=Z_{01}$, $Z_2=Z_{12}$, $\kappa=Z_{02}/4$, and set

$$
L_0=B_1/2-A_1,\qquad
P_i=(A_i+Z_i-L_0)/2,\qquad G_i=B_i/2-2P_i\quad(i=0,2).
\tag{33.7}
$$

If $0\le L_0\le\min(Z_0,Z_2)$, mix each adjacent identity with its singleton lower bound using fraction $L_0/Z_i$ on the identity. At $q=n$ both adjacent coefficients, $A_1$, $B_1$ and $L_0$ vanish, so the mixture fractions can be set to zero. The admissibility comparison uses the polynomial factors after extracting $q-n$, including

$$
B_1=(q-n)\bigl[B_c(n^2+nq+q^2)+2e_r(q-n)^2\bigr].
\tag{33.8}
$$

Subtract the occupation frame value $\delta_{\rm occ}$ from the mixed bound. Dropping the nonnegative directed terms and using $R_1\ge-v$ gives

$$
\begin{aligned}
\delta-\delta_{\rm occ}\ \ge\
 & P_0a_0^2+P_2a_3^2+G_0a_0+G_2a_3+(B_1/2)w^2\\
 & +(3A_1+L_0)u^2+L_0Fu+Z_{02}D_{02}\\
 & +B_0(1-t_0-z_0)+B_2(1-t_3+z_3).
\end{aligned}
\tag{33.9}
$$

The last line is nonnegative by $|z_i|\le1-t_i$. Completing the $u$ square costs at most $L_0F^2/4$, with zero cost when $3A_1+L_0=0$. Thus for $S>0$ the angular correction is bounded below by

$$
P_0a_0^2+P_2a_3^2+G_0a_0+G_2a_3+
\bigl[\kappa\max(1,1/S)-L_0/4\bigr]F^2.
\tag{33.10}
$$

At $S=0$ the lower bound on the correction is zero. When $\kappa\ge L_0/4$ and $P_i>0$, the singleton terms are at least $\min(P_0,P_2)S^2/2+\min(0,G_0,G_2)S$. Choose $K\ge\max(1,-2\min(0,G_0/d,G_2/d)/\min(P_0,P_2))$. For $S\ge dK$ this gives $\delta\ge\delta_{\rm occ}$. For $0<S\le dK$, replace the long weight by $\kappa/(dK)$. Set

$$
\begin{aligned}
p&=P_0+P_2,\quad b_{\rm diff}=P_0-P_2,\quad
G_s=G_0+G_2,\quad G_{\rm diff}=G_0-G_2,\\
J&=\kappa/(dK)+p/4-L_0/4,\qquad H_F=J-b_{\rm diff}^2/(4p).
\end{aligned}
$$

The angular quadratic becomes $p S^2/4+G_s S/2+(b_{\rm diff} S+G_{\rm diff})F/2+JF^2$. If $p>0$ and $H_F>0$, completing the $S$ square and then the $F$ square gives

$$
\delta\ \ge\ \delta_{\rm occ}
 -\frac{G_s^2}{4p}-\frac{(G_{\rm diff}-b_{\rm diff}G_s/p)^2}{16H_F}.
\tag{33.11}
$$

Both subtractions are nonnegative, so (33.11) also applies at $S=0$ and $S\ge dK$. The test uses the scaled denominator $dK H_F$, which extends algebraically to $d=0$.

#### 33.2.1. Cancellation at Gibbs and the rational enclosure

The occupation energy divided by $d^2$ is exactly $\gamma\sum_{(i,j)}(rh_i-h_j)^2[2g_j+d(rh_i+h_j)]$ on the four forward edges because $rg_i=g_j$ there. Put $T_g=\sum_i g_i^3$. The occupation entropy is the sum of $\phi_{g_i}(x_i)=3x_i^3\log(x_i/g_i)-(x_i^3-g_i^3)$ minus $\psi(T_x)=T_x\log(T_x/T_g)-(T_x-T_g)$. It is nonnegative by relative entropy. Along the level segments the arguments are at least $1/2$. Since $\phi_g^{(4)}(v)=18/v$, the upper Taylor bound is $\tfrac92g(dh)^2+\tfrac92(dh)^3+\tfrac32(dh)^4$. Since $\psi^{(4)}(v)=2/v^3>0$, the lower Taylor bound on the mass term is $(T_x-T_g)^2/(2T_g)-(T_x-T_g)^3/(6T_g^2)$. Using $\alpha\le1/2$ gives the rational lower bound $O$ for $\delta_{\rm occ}/d^2$,

$$
\begin{aligned}
m_d&=3\sum_i g_i^2h_i+d\left(3\sum_i g_i h_i^2+d\sum_i h_i^3\right),\\
O&=\gamma\sum_{(i,j)}(rh_i-h_j)^2\bigl[2g_j+d(rh_i+h_j)\bigr]
  -\tfrac94\sum_i(g_i h_i^2+d h_i^3)-\tfrac34 d^2\sum_i h_i^4
  +\frac{m_d^2}{4T_g}-\frac{d\,m_d^3}{12T_g^2}.
\end{aligned}
\tag{33.12}
$$

Here $T_x-T_g=d m_d$. Write $O=O_0+dO_1(d)$ and $O_1(d)=O_1(0)+dO_2(d)$. In (33.7), $p=(A_0+A_2+Z_0+Z_2)/2+A_1-B_1/2$. Write $p=p_0+dp_1+d^2p_2(d)$ with $p_0=9(r-1)^2(r+1)^2/(16r^5)$. Relative to the charged lower-side calculation, the upper-cone replay subtracts $3B_c g_1^2(h_2-h_1)/2$ in $p_1$ and the remaining term of $B_1/2$ divided by $d^2$ in $p_2$. The latter includes $e_r d(h_2-h_1)^3$. The $G_i$ polynomials are the same.

The scaled $G_i/d$ extend polynomially to zero. Write $G_s/d=b_0+dG_1+d^2G_2^{\rm rem}$, where $b_0$ is the pairing with $h$ of the sum of the two Gibbs gradients. Those gradients are $C(1/r,0,-1/r^2)$ and $C(0,r,0)$ with $C=27(r-1)/[4(r^2-r+1)(r^2+r+1)]$. Grouping the common tilt in (33.11) before interval evaluation gives

$$
\begin{aligned}
4pO-(G_s/d)^2&=4p_0 Q_0+d C_3+d^2 C_4,\qquad Q_0=O_0-b_0^2/(4p_0),\\
C_3&=4p_0O_1(0)+4p_1O_0-2b_0G_1,\\
C_4&=4(p_0O_2+p_1O_1+p_2O)-(G_1+dG_2^{\rm rem})^2-2b_0G_2^{\rm rem}.
\end{aligned}
\tag{33.13}
$$

The $-B_1/2$ term enters the cubic $C_3$. The code recovers its ten coefficients by homogeneous interpolation in $(h_0,h_1-rh_0,h_2)$ using the unit vectors, their pairwise sums and differences, and $(1,1,1)$. Let $N(r)$ represent $Q_0-\|h\|_2^2/6-h_0(h_2-h_1)/2$ on the first three coordinates. The bilinear term restored to $Q_0$ is nonnegative on the ordered upper cone. Thus $Q_0\ge h^\mathsf{T}N(r)h+\|h\|_2^2/6$, with the last coordinate suppressed. For each leading principal minor of $N$, the replay takes its rational numerator and denominator and clears powers of $1+z$ under $r=(1+(6/5)z)/(1+z)$. The transformed coefficients and the endpoint values give positive minors on $[1,6/5]$, using the removable extension at $r=1$. The replay evaluates the exact $LDL^\mathsf{T}$ square decomposition.

The lower enclosure of $\delta/d^2$ uses (33.13) divided by $4p$ with this bound on $Q_0$. Its final subtraction is

$$
d\,\frac{K}{16(dK H_F)}
       \left[(G_{\rm diff}/d)-b_{\rm diff}(G_s/d)/p\right]^2 .
\tag{33.14}
$$

The scaled gradients and gap expressions are evaluated as polynomials. The comparison extends to $d=0$ and $q=n$ and divides only by verified positive denominators. The test at $d=0$ concerns the extended quotient. Equation (33.9) gives the equality analysis at the Gibbs spectrum.

#### 33.2.2. Exact rational cover

The faces $h_0=1$, $h_1=-1$, $h_2=1$ exhaust the ordered upper cone with $\|h\|_\infty=1$. In fact $h_1=1$ forces $h_2=1$ and $h_2=-1$ forces $h_1=-1$. Start on each closed face rectangle with $d\in[0,1/128]$, $h_0\in[0,1]$ and $h_1,h_2\in[-1,1]$ subject to its fixed coordinate. The first gap is at least $(49/1000)/(6/5)^2-1/64>0$ and the last at least $1-1000/1049-1/128>0$. Only the strict order violation $\inf h_1>\sup h_2$ is pruned. On the other boxes the divided middle gap can be intersected with the nonnegative half-line.

The replay encloses rational operations outwards on the $2^{-48}$ lattice. It checks the gap-cancelled mixture inequalities, positivity of $P_0,P_2,p,dK H_F$, the long-weight bound $\kappa\ge L_0/4$, and a strictly positive lower endpoint for (33.13)–(33.14). On failure it bisects the widest scaled axis into two closed children, using weights $(20,250,1,1,1)$ in $(r,d,h_0,h_1,h_2)$. Each terminal box is certified or disjoint. The number of processed boxes plus the number of roots equals twice the number of terminal boxes.

| Closed $r$ slab | Radius | Certified leaves | Disjoint leaves | Maximum depth |
| --- | ---: | ---: | ---: | ---: |
| $[1049/1000,53/50]$ | $1/128$ | 37,748 | 178 | 18 |
| $[53/50,11/10]$ | $1/128$ | 27,218 | 200 | 19 |
| $[11/10,23/20]$ | $1/128$ | 4,720 | 66 | 16 |
| $[23/20,6/5]$ | $1/128$ | 2,330 | 26 | 13 |
| All four slabs | $1/128$ | 72,016 | 470 | 19 |

Closed children preserve the slab joins and face boundaries, including $h_1=h_2$. On the physical cone with $d>0$, positivity of the quotient gives $\delta>0$. $\square$

### 33.3. Replay and provenance

Use Python 3.12.13 with SymPy 1.14.0 and assertions enabled. From the directory of the original proof and its wrapper, with the sibling lower-proof directory in place, run

~~~sh
python3.12 -Bu normalized_upper.py --matched --cone 1049/1000 53/50 1/128
python3.12 -Bu normalized_upper.py --matched --cone 53/50 11/10 1/128
python3.12 -Bu normalized_upper.py --matched --cone 11/10 23/20 1/128
python3.12 -Bu normalized_upper.py --matched --cone 23/20 6/5 1/128
~~~

The wrapper has SHA-256 78c667cd199fdcbef2fa93bdcdff8e393b1819d5ba37f5732c0edf0e438f7a64. It applies the matched and cone changes in memory to the byte-pinned lower calculation. Its immediate dependencies are normalized_check.py and local_check.py in the sibling lower-proof directory. The original all-temperature proof has SHA-256 53e1f196edac07e78f1ad4859b89a6e6b8970de6047ac25507dc17c8dce191fb. Audit 6b08672efa7b56eafa807b09, attempt 1, independently checked the source bridge, the square completions, the polynomial changes and all four upper-cone replays.

The lower-half approval 6b0866a17243d5c867d3a3a3 supplies the result on $m\le r^{-2}$. The far-upper approval 6b0853597ac259ffb10b3117 supplies the two strict predicates. The hot sector uses assertion (i) of the residual spectral-shape proof and its independent receipt. The cold sector uses continuation review 6b08640f3c5796331c6c6185, initial join review 6b085d9feec8b7ed661eabab, and the approved $[7/5,\infty)$ predecessor. The continuation receipt records the counts from the reviewed code after the charge refinement. The pinned cold proof also preserves the earlier counts. The companion dependency-receipt.txt gives the individual hashes and the extent of replay for each sector. The replay-materials.zip archive contains the source tree and approval receipts used by exact-replay.txt.

This is an independently reviewed ordinary proof with a rational certificate. Its quantifiers are two anticommuting CAR modes, a common attained cap and exponent $3$. The sufficient family of Remark 3.15 at general exponents, mode counts, odds and signs, and the general exact-time equivalence of Conjecture 3.14 remain beyond this theorem. [Wu v1, Conjecture 3.14 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E53)

## 追加锚（本行以下为增补区）

## 34. Physical parity optimization and two unequal-odds regions for Wu’s cubic inequality

For two CAR modes at finite unequal odds, the deficit at exponent three has an attained minimum over the physical orientations of each fixed spectral parity projection. The minimum uses a two-by-two Hermitian eigenvalue, an odd-plane projection and a determinant phase. An explicit finite-detuning box of embedded spectra has a uniform positive deficit in every complex frame. Along each finite band of the cold tracial-spectator edge there is an all-matrix strip of positive width, with exactly scalar equality. The published equal-odds Theorem 33.1 also gives a compact near-diagonal continuation. [Published §33][wu34-33]

### 34.1. Physical normalization and directed energy

Use ordinary trace and natural logarithms. Let $1\le r\le R<\infty$, put $t_1=R$ and $t_2=r$, and write $a_t=(1+t^3)^{-1}$, $b_t=t^3a_t$ and $d_t=\operatorname{diag}(a_t,b_t)$. In occupation order $00,01,10,11$, use zero-based matrix units and set

$$
\begin{aligned}
D&=d_r\otimes d_R,\qquad G=D^{1/6},\qquad M=GXG,\qquad T=\operatorname{Tr}M^3,\\
J_1&=E_{01}-E_{23}=Z\otimes e,\qquad
J_2=E_{02}+E_{13}=e\otimes I,\qquad
Z=\operatorname{diag}(1,-1),\quad e=|0\rangle\langle1|,\\
K_J(Y)&=\tfrac12\{J^\ast J,Y\}-J^\ast YJ,\qquad
L=L_1+L_2,\qquad L_j=2a_{t_j}K_{J_j}+2b_{t_j}K_{J_j^\ast}.
\end{aligned}
\tag{34.1}
$$

For complex Hermitian $X\succeq0$ define

$$
\begin{aligned}
\mathcal E_j(M)&=\tfrac98\operatorname{Tr}\bigl(M^2G L_j(X)G\bigr),\\
H_D(M)&=\operatorname{Tr}(M^3\log M^3)-T\log T-\operatorname{Tr}(M^3\log D),\\
\Delta_{r,R}(X)&=\mathcal E_1(M)+\mathcal E_2(M)-\alpha(R)H_D(M),\\
\alpha(R)&=\frac{3(R^2-1)}{4(R^2+R+1)\log R}\quad(R>1),\qquad \alpha(1)=\tfrac12 .
\end{aligned}
\tag{34.2}
$$

The convention $0\log0=0$ extends the formula continuously to singular inputs, including $X=0$. Wu v1 (2.1), (2.4) and (3.54) give the entropy, symmetric embedding and prefactor $3(3/2)/4=9/8$. In (3.20)–(3.27), the last mode occupies the left tensor factor. Differentiating the one-qubit channel with stationary state $d_t$ in the positive-generator convention gives the entries $2b_t(Y_{00}-Y_{11})$, $2a_t(Y_{11}-Y_{00})$ on the diagonal and off-diagonal rate one. The right channel is conjugated by $\operatorname{diag}(I,Z)$, giving the sign of $J_1$. The unitary fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ exchanges the jumps and the Gibbs factors. [Wu v1, embedding, signed-spin generator and cap][wu34-wu]

The actual log odds are $3\log t_j$ and the cap is $\beta=3\log R$. At $s=3$, the coefficient in (3.55) is $(9/2)\sinh(\beta/6)\sinh(\beta/3)/[\beta\sinh(\beta/2)]$, which gives (34.2) and agrees with (33.3). Its reciprocal is $4g_3(\beta)$, where $g_3(b)=b[\coth(b/6)+\coth(b/3)]/18$ and $g_3(0)=1/2$. Since the derivative of $v\coth v$ is positive for $v>0$ by $\sinh(2v)>2v$, one has $0<\alpha(R)\le\alpha(t)\le1/2$ for $1\le t\le R$, with strict decrease away from the tracial endpoint. For $T>0$ let $\rho=M^3/T$. Then $H_D(M)=T D_{\rm rel}(\rho\Vert D)$, where $D_{\rm rel}$ is quantum relative entropy. Its nonnegativity makes the actual cap the strongest admissible finite cap for fixed odds. Every proved nonnegative or strict sign also holds at any larger finite cap for the same odds and inputs. [Wu v1, Remark 3.15][wu34-cap]

Congruence by $G$ bijects the complex positive semidefinite cone onto itself and preserves rank. Every density $\rho$ is realized by $M=\rho^{1/3}$, and every labelled spectrum and complex orthonormal frame is physical through $X=G^{-1}M G^{-1}$. In (34.2) the logarithms of the scale cancel, so scaling $X$ by a nonnegative constant scales the deficit cubically. At $X=cI$ one has $L(cI)=0$ and $M^3=c^3D$. For $X\ne0$, the condition $\rho=D$ is equivalent to $X=cI$ with $c>0$.

Write $M=U\Lambda U^\ast$, $\Lambda=\operatorname{diag}(x_i)_{i=0}^3$ and $w^{(j)}_{ik}=|(U^\ast J_jU)_{ik}|^2$, with $i$ the target and $k$ the source. For one mode $t=t_j$, set $J=J_j$, $N=J^\ast J$ and $P_J=JJ^\ast=I-N$. From $GJG^{-1}=t^{-1/2}J$ and its adjoint relations,

$$
G L_j(X)G
=a_t\{N,M\}+b_t\{P_J,M\}-2a_t t J^\ast M J-2b_t t^{-1}J M J^\ast .
\tag{34.3}
$$

The column sums of $w^{(j)}$ are $n_i^{(j)}=(U^\ast N U)_{ii}$ and the row sums are $1-n_i^{(j)}$. Taking the trace against $(9/8)M^2$ in (34.3) gives

$$
\mathcal E_j(M)=\sum_{i,k}\gamma_t(t x_i-x_k)^2(t x_i+x_k)w^{(j)}_{ik},
\qquad \gamma_t=\frac{9}{4(1+t^3)} .
\tag{34.4}
$$

Indeed the two losses contribute $\gamma_t(t^3x_i^3+x_k^3)$ per cell and the two gains contribute $-\gamma_t(t^2 x_i^2x_k+t x_i x_k^2)$. The calculation applies at zero and repeated roots. Put $p_i=x_i^3$ and use $\log D=\log(a_ra_R)I+\sum_j3\log(t_j)J_j^\ast J_j$. The deficit is $F-\mathcal R$, where

$$
\begin{aligned}
A_t&=\gamma_t t^2,\qquad B_t=\gamma_t t,\qquad q_t=\gamma_t(t^3-1)-3\alpha(R)\log t,\\
F&=\bigl[\gamma_R R^3+\gamma_r r^3+\alpha(R)\log(a_Ra_r)\bigr]T
      +\alpha(R)\sum_{p_i>0} p_i\log(T/p_i),\\
\mathcal R&=\sum_{j=1}^2\sum_{i,k}
\bigl(A_{t_j}x_i^2x_k+B_{t_j}x_ix_k^2+q_{t_j}p_k\bigr)w^{(j)}_{ik}.
\end{aligned}
\tag{34.5}
$$

The pure cells in (34.4) contribute $\gamma_t t^3 T-\gamma_t(t^3-1)\sum_i n_i^{(j)}p_i$. The Gibbs occupation field adds $3\alpha(R)\log t\sum_i n_i^{(j)}p_i$, giving the sign of $q_t$ in (34.5).

### 34.2. Exact minimum over the physical parity orientations

**Theorem 34.1 (unequal-odds parity minimum).** Fix a nonnegative labelled diagonal $\Lambda$ and a rank-two orthogonal projection $P$ in spectral coordinates. Let $P_{\rm e}$ be the physical projection onto the $00,11$ plane. Take orthonormal row bases $E,O$ of $P,I-P$, respectively, meaning that $E^\ast E=P$ and $O^\ast O=I-P$. For $j=1,2,3$ put $E_j=E\Lambda^j E^\ast$, $O_j=O\Lambda^j O^\ast$ and $C_j=O\Lambda^j E^\ast$. For each rank-one orthogonal projection $Q$ on the reference odd plane put

$$
\begin{aligned}
D_A&=A_r I+(A_R-A_r)Q,\qquad D_A^{\rm op}=(A_R+A_r)I-D_A,\\
D_B&=B_r I+(B_R-B_r)Q,\qquad D_B^{\rm op}=(B_R+B_r)I-D_B,\\
D_q&=q_r I+(q_R-q_r)Q,\\
K(Q)&=\operatorname{Tr}(E_1)\operatorname{Tr}(D_A^{\rm op} O_2)
      +\operatorname{Tr}(E_2)\operatorname{Tr}(D_B^{\rm op} O_1)
      +\operatorname{Tr}(D_q O_3)+(q_R+q_r)\operatorname{Tr}(E_3),\\
L(Q)&=\operatorname{Tr}\bigl((D_B-D_A^{\rm op}) O_2\bigr)E_1
      +\operatorname{Tr}\bigl((D_A-D_B^{\rm op}) O_1\bigr)E_2-(q_R+q_r)E_3,\\
H_B(Q)&=\operatorname{adj}(C_1)D_B C_2,\qquad
V(Q)=\operatorname{adj}(D_A C_1)C_2+\operatorname{Tr}\bigl(H_B(Q)\bigr)I-H_B(Q).
\end{aligned}
\tag{34.6}
$$

Then the minimum of the physical deficit over $U\in U(4)$ with $U^\ast P_{\rm e}U=P$ is

$$
F-\max_{\substack{Q=Q^\ast=Q^2,\ \operatorname{Tr}Q=1\\ |z|=1}}
\left[K(Q)+\lambda_{\max}\bigl(L(Q)+zV(Q)+\bar z V(Q)^\ast\bigr)\right].
\tag{34.7}
$$

Every maximizer of the right-hand reward is realized by a physical frame. The formula includes ties and zero roots, and a corresponding relabelling of $\Lambda$ and $P$ leaves the value invariant. Minimizing (34.7) also over $P$ gives the full spectral-orbit minimum.

Proof. The even rows of $U$, in order $00,11$, are the rows of $WE$, and its odd rows, in order $01,10$, are the rows of $SO$, with $W,S\in U(2)$. All such choices give unitary frames and exhaust the fiber. Denote the even rows by $f,g$ and the odd rows by $h,k$. The two jump entries from spectral column $\ell$ to $i$ are $\overline{f_i}h_\ell-\overline{k_i}g_\ell$ and $\overline{f_i}k_\ell+\overline{h_i}g_\ell$. Let $e_0,e_1$ be the coordinate vectors of a row plane and put $Q=S^\ast e_0e_0^\ast S$, $w=W^\ast e_0$. In the sum of squared individual terms, the odd weights for even target $f$ are $D_A$ and $D_B$ in the reference odd plane. They are switched to $D_A^{\rm op}$ and $D_B^{\rm op}$ for even source $g$. Thus the $A$ part uses $(WE_2W^\ast)_{00}\operatorname{Tr}(D_A O_1)$ and $(WE_1W^\ast)_{11}\operatorname{Tr}(D_A^{\rm op} O_2)$. The $B$ part uses $(WE_1W^\ast)_{00}\operatorname{Tr}(D_B O_2)$ and $(WE_2W^\ast)_{11}\operatorname{Tr}(D_B^{\rm op} O_1)$. The occupation part is $\operatorname{Tr}(D_q O_3)+(q_R+q_r)(WE_3W^\ast)_{11}$. Replacing the second even diagonal entry by the trace minus the first gives $K(Q)+w^\ast L(Q)w$.

For the interference put $C'_j=SC_jW^\ast$. The signed entries give twice the real part of the two determinants

$$
\det\bigl(C'_2 e_0,\operatorname{diag}(A_R,A_r)C'_1 e_1\bigr),
\qquad
\det\bigl(C'_1 e_0,\operatorname{diag}(B_R,B_r)C'_2 e_1\bigr).
\tag{34.8}
$$

For instance the first determinant is $A_r(C'_2)_{00}(C'_1)_{11}-A_R(C'_2)_{10}(C'_1)_{01}$. In (34.8) remove $S$ from the odd columns, then set $z=\det(S)\overline{\det(W)}$. For two square matrices $A,B$ of order two the determinants with columns $(Be_0,Ae_1)$ and $(Ae_0,Be_1)$ are the $00$ and $11$ entries of $\operatorname{adj}(A)B$, respectively. Applying this identity and $\operatorname{adj}(AB)=\operatorname{adj}(B)\operatorname{adj}(A)$ gives $z$ times the $00$ entry of $W\operatorname{adj}(D_A C_1)C_2W^\ast$ and $z$ times the $11$ entry of $WH_B(Q)W^\ast$. These are polynomial identities, including for singular blocks. Again replacing the second diagonal by trace minus first gives $2\operatorname{Re}(z\,w^\ast V(Q)w)$.

Choose $S$ for any $Q$ and complete any unit $w$ to the first column of $W^\ast$. Multiplying $S$ on the left by $\operatorname{diag}(\zeta,1)$ preserves $Q$ while multiplying $z$ by the arbitrary phase $\zeta$. Hence $Q,w,z$ are independently realizable. Rayleigh's principle maximizes over $w$ and compactness gives attainment over $Q,z$, including multiple top eigenvalues. The jumps retain the same rotations and phase throughout. $\square$

At equal odds the $Q$ dependence vanishes. For $H=\operatorname{adj}(C_1)C_2$ the phase matrix becomes $B_R\operatorname{Tr}(H)I+(A_R-B_R)H$, as in the earlier equal-odds parity reduction. For any fixed $Q$, an upper bound on the largest eigenvalue in (34.7) is equivalent to nonnegative trace and determinant of the bound times $I$ minus the displayed Hermitian matrix for all $|z|=1$. Substituting $z=(1+\mathrm i u)/(1-\mathrm i u)$ and clearing the positive denominators gives real polynomial inequalities of degrees at most two and four, respectively, with $z=-1$ checked separately. For fixed $w,z$, the reward is affine in $Q$ since the two-by-two adjugate is linear. Writing it as a constant plus the trace of $Q$ against a Hermitian matrix gives another two-by-two largest-eigenvalue reduction if the odd variable is eliminated first.

### 34.3. A rephasing-invariant complex orbit

**Proposition 34.2 (a separated complex example).** At $(r,R)=(2,16)$ use the labelled roots $(1/256,1/2,1/128,1)$, so the embedded condition number is $256$. There is a parity projection $P$ with $\operatorname{Im}(P_{01}P_{12}P_{20})\ne0$ for which every frame has $\Delta_{2,16}>44/100000$. In one such frame the warmer energy is strictly below the conditional entropy bound, in the scale

$$
\mathcal E_2(M)<\alpha(R)T D_{\rm rel}\bigl(\rho\Vert d_r\otimes\tau\bigr),
\qquad \tau=\operatorname{Tr}_{\rm left}\rho .
\tag{34.9}
$$

The orbit sign and the shortfall for a continuing choice of frame persist in a neighborhood of the two odds, the labelled roots and the cut.

Proof. Start at $P_0=\operatorname{diag}(1,0,0,1)$. The blocks $C_1,C_2$ vanish and $E_j,O_j$ are diagonal. In (34.6) the reward is separately affine in $Q_{00}$ and $|w_0|^2$, each in $[0,1]$. Its maximum is attained at a corner, corresponding to the independently swapped even and odd coordinate assignments. The exact enclosures in §34.7 give every corner deficit greater than $46/100000$.

Put $a=a_{16}$, $p_i=x_i^3$ and $m=(aT-p_0-p_2)/(p_3-p_0)$. The rational value satisfies $0<m<1$. Let $F_0$ act on the physical even rows by the unitary with diagonal $\sqrt{1-m}$ and both off-diagonal entries $\mathrm i\sqrt m$, and as the identity on the odd rows. In this frame the cold marginal is exactly $d_{16}$. Its zero-bit mass increases by $m(p_3-p_0)$ before division by $T$, and the $00,11$ coherence has zero partial trace. The two energies interpolate linearly between the original and even-swapped assignments, with weights $1-m,m$. The entropy increases by $m(p_3-p_0)\log(D_{33}/D_{00})$. The replay gives

$$
\alpha(R)H_D(M)-\mathcal E_2(M)>1/10000,\qquad
\mathcal E_2(M)+\mathcal E_1(M)-\alpha(R)H_D(M)>95/100000 .
\tag{34.10}
$$

At this frame $H_D(M)=T D_{\rm rel}(\rho\Vert d_r\otimes\tau)$. The strict shortfall in (34.10) thus has the same fixed-marginal mechanism as the earlier conditional example. The full deficit includes the physical colder energy.

For the new cut take $\nu=10^{-8}$, $c=(1-\nu^2)/(1+\nu^2)$ and $s=2\nu/(1+\nu^2)$. Let $V$ be the product, from left to right, of the Givens rotations in ordered planes $(0,1),(0,2),(3,1),(3,2)$, with respective phases $1,1,1,\mathrm i$. The block of phase $\xi$ on its ordered plane is $\left(\begin{smallmatrix}c&-\bar\xi s\\ \xi s&c\end{smallmatrix}\right)$. Put $P=V^\ast P_0 V$. The two even rows of $V$ are

$$
\begin{pmatrix}
c^2&-cs&-c^2s-\mathrm i s^3&-(1+\mathrm i)cs^2\\
0&-s&\mathrm i cs&c^2
\end{pmatrix}.
\tag{34.11}
$$

Their Gram matrix gives $P_{01}=-c^3s$, $P_{12}=c^3s^2(1-\mathrm i)$ and $P_{20}=-c^4 s+\mathrm i c^2s^3$, using $c^2+s^2=1$. Consequently

$$
\operatorname{Im}(P_{01}P_{12}P_{20})=-c^8 s^4\ne0 .
\tag{34.12}
$$

Diagonal rephasing multiplies the three factors by phases whose product is one. Thus no rephasing of these distinct eigenlines can make $P$ real. A real eigenframe would give a real $U^\ast P_{\rm e}U$, so every frame realizing the cut requires complex eigenvectors even after rephasing.

Each rotation differs from the identity in operator norm by $2\nu/\sqrt{1+\nu^2}$, hence $\delta_V=\|V-I\|\le8\nu<2/10^7$. Every frame for $P$ is $U_0V$ with $U_0$ a frame for $P_0$. For $J'=U_0^\ast J_jU_0$, Cauchy–Schwarz for the change of squared moduli gives

$$
\sum_{i,k}\bigl|| (V^\ast J'V)_{ik}|^2-|J'_{ik}|^2\bigr|
\le 2\sqrt2\|V^\ast J'V-J'\|_2\le8\delta_V ,
\tag{34.13}
$$

where $\|\cdot\|_2$ is the Hilbert–Schmidt norm and $\|J'\|_2=\sqrt2$. For $x_i\le1$, the energy cell is in $[0,9/4]$ by $(u-v)^2(u+v)\le\max(u,v)^3$ for $u,v\ge0$. The orientation-dependent Gibbs coefficient $3\alpha(R)\log(t_j)p_k$ also belongs to $[0,9/4]$. Their sum bounds the absolute coefficient for each cell by $9/2$. Thus (34.13) bounds the change in $\Delta_{2,16}$ over these two fibers by $72\delta_V$. It gives the same bound for the change in $\alpha(R)H_D(M)-\mathcal E_2(M)$. The first claim follows from $46/100000-72(2/10^7)>44/100000$.

For $U=F_0V$ the density changes by at most $2\delta_V$ in trace norm, since the trace-one diagonal density is unitarily conjugated by $V$. The same bound holds for the cold marginal by contractivity of partial trace. Along the segment from $d_{16}$ to $\tau$, every smallest eigenvalue is at least $a_{16}/2$, using $2\delta_V\le 4/10^7<a_{16}/2$. The trace derivative of $D_{\rm rel}(\cdot\Vert d_{16})$ there pairs the direction with $\log\tau-\log d_{16}+I$, of operator norm at most $2\log(2/a_{16})+1<25$. The product logarithm and partial trace give

$$
T D_{\rm rel}(\rho\Vert d_r\otimes\tau)
=H_D(M)-T D_{\rm rel}(\tau\Vert d_{16}) .
\tag{34.14}
$$

The subtracted term in the scaled shortfall costs at most $\alpha(R)T\cdot25\cdot2\delta_V\le100\delta_V$, since $T\le4$ and $\alpha(R)\le1/2$. The shortfall therefore stays positive by $1/10000-172(2/10^7)>0$. Nearby projections admit continuous row bases, for instance by projecting each reference basis and applying inverse square-root orthonormalization. The deficit is continuous in both odds, the roots and these bases, with a compact parameter space $U(2)\times U(2)$ for the orientations. This preserves the uniform sign on nearby fibers. Taking the same rotations in the chosen bases preserves (34.9) for the continuing frame. $\square$

### 34.4. A uniform bound on an independently varying spectral box

**Theorem 34.3 (all frames near a one-distinguished-root spectrum).** For any $1\le r\le R<\infty$ and nonzero $X$, write the ordered spectrum of $M$ as $h(u,y,x,1)$, where $h>0$ is its largest eigenvalue. Put $p=u^3$, $f(v)=v\log v$ with $f(0)=0$, and

$$
I(p)=f(p)+f(3+p)-2f(1+p)-4\log2,\qquad d=(1-y^3)+(1-x^3).
$$

If $y>0$, then

$$
\frac{\Delta_{r,R}(X)}{h^3}
\ \ge\ \alpha(R) I(p)-\left[\frac92+\alpha(R)\log\frac{3+p}{y^3}\right]d .
\tag{34.15}
$$

In particular the entire closed box

$$
\frac32\le r\le\frac52,\qquad 12\le R\le20,\qquad
0\le u\le\frac12,\qquad
\frac{999}{1000}\le y\le x\le1
\tag{34.16}
$$

satisfies $\Delta_{r,R}(X)>(33852889/10^9)h^3>h^3/40$ for every complex frame. This includes rank three, all openings of its zero root through the box, repeated-root walls and faithful four-level spectra.

Proof. By homogeneity take $h=1$. At the anchor roots $(u,1,1,1)$, write $M=I+(u-1)vv^\ast$ with $\|v\|=1$, so that $T_0=3+p$. For one jump $J$ let $n=\langle v,J^\ast Jv\rangle$. The pure terms of the energy depend on $v$ only through $n$. In each of $\operatorname{Tr}(M^2J^\ast M J)$ and $\operatorname{Tr}(M^2J M J^\ast)$ expand $M^\ell=I+(u^\ell-1)vv^\ast$. The terms containing one $vv^\ast$ depend on $n$ or $1-n$. The two-projection term is $(1-u)(1-u^2)|\langle v,Jv\rangle|^2$ in both traces and enters the energy with negative sign by (34.3). Cauchy–Schwarz on the range and source planes gives $|\langle v,Jv\rangle|^2\le n(1-n)$.

In the tensor representation for this individual mode, conjugate by $\operatorname{diag}(I,Z)$ for $J_1$ and use the identity for $J_2$. The conjugation commutes with $D$ and the occupation projectors and puts the jump on a single qubit. In these coordinates a mode vector of occupation $n$ tensored with a unit spectator vector attains $n(1-n)$. Replacing $v$ by this auxiliary vector leaves the spectrum and mode Gibbs field fixed and can only decrease this mode's energy. Apply this comparison individually to the two modes on the original $v$.

In the normalized auxiliary density the spectator decomposes into its chosen line and its orthogonal line, of masses $(1+p)/T_0$ and $2/T_0$. The conditional mode densities have eigenvalues $(p,1)/(1+p)$ and $(1,1)/2$. The powers $1/3$ and $2/3$ in the energy give a factor equal to the block mass, so the normalized mode energy is a mass-weighted sum of its two conditional energies. Wu's one-qubit theorem at parameter $3\log t/2$ gives each conditional energy at least $\alpha(t)$ times its relative entropy to $d_t$. We may use $\alpha(R)\le\alpha(t)$ by nonnegative relative entropy. At $p=0$ use continuity of the one-qubit formula. The two conditional entropies averaged over the spectator combine to the contribution $-S_{\rm joint}+S_{\rm sp}$ and the expectation of the negative mode Gibbs logarithm. Here $S_{\rm joint}$ is the entropy of $(p,1,1,1)/T_0$ and $S_{\rm sp}$ that of $((1+p),2)/T_0$. The Gibbs terms are the original ones by the preserved occupation. After summing the two mode bounds and subtracting the full entropy in (34.2), the remaining bound is $\alpha(R)T_0(2S_{\rm sp}-S_{\rm joint})=\alpha(R)I(p)$. The entropy difference is the classical mutual information of the mass table $\left(\begin{smallmatrix}p&1\\1&1\end{smallmatrix}\right)/T_0$. [Wu v1, one-qubit theorem][wu34-wu]

Return to the original frame and lower two of the three unit roots to $y,x$, holding the smallest root $u$ fixed. The pure energy coefficient of a decreased cubed root is $\gamma_t[t^3(1-n_i^{(j)})+n_i^{(j)}]\le9/4$ per jump. Every mixed monomial is nondecreasing in each root before its negative coefficient, so lowering roots only improves the mixed contribution. The energy loss is therefore at most $(9/2)d$. The entropy derivative in a diminished mass $p_i$ is $\log(p_i/T)-\langle v_i,\log D\,v_i\rangle$, with $v_i$ its fixed eigenvector. Since $\log D\preceq0$, $p_i\ge y^3$ and $T\le3+p$ along the path, it is bounded below by $-\log((3+p)/y^3)$. The entropy increase from decreasing those masses is at most $d\log((3+p)/y^3)$. This calculation also applies with the fixed root $u=0$. It proves (34.15).

For (34.16), $I'(p)=\log[p(3+p)/(1+p)^2]<0$ on $0<p<1$, with continuous extension of $I$ at zero. The logarithm in (34.15) increases with $p$ and decreases with $y$, and $d$ is at most $d_* = 2[1-(999/1000)^3]=2997001/500000000$. Put $L_*=\log[(25/8)/(999/1000)^3]$. The rational enclosures in §34.7 give $I(1/8)-d_*L_*>0$. Thus the right side of (34.15) on the full box is at least

$$
\alpha(20)[I(1/8)-d_*L_*]-\tfrac92 d_*
>\frac{33852889}{10^9}.
\tag{34.17}
$$

The minimum of that sufficient lower bound is taken at $R=20$, $p=1/8$, $y=x=999/1000$, by monotonicity of $\alpha$ and the stated bounds. $\square$

At $(r,R)=(2,16)$ the roots $(1/2,999/1000,1999/2000,1)$ give $\lambda_{\max}(\rho)\le[1+2(999/1000)^3]^{-1}<1/2$ and $\langle11|D|11\rangle>7/8$. The projection onto $|11\rangle$ in the variational formula yields $\|\rho-D\|_1>1/2$ in every frame. The earlier sufficient marginal criterion requires $\tau=\operatorname{Tr}_{\rm left}\rho$ faithful and $2\alpha(R)c(1/m)\le1$, where $m=a_r\lambda_{\min}(\tau)$ and $c(v)=(v\log v-v+1)/(\sqrt v-1)^2$ with $c(1)=2$. In (34.16), $m\le4/35$. The function $c$ is increasing for $v\ge1$ because with $z=\sqrt v$ its derivative has the sign of $(z^2-1-2z\log z)/(z-1)^3$, and the numerator increases from zero at $z=1$. The rational bound $(35/4)\log(35/4)-35/4+1>10$ and $(\sqrt{35/4}-1)^2<4$ give $c(35/4)>5/2$. Moreover $\alpha(R)>9/40$ on $[12,20]$, using $\log20<3$ and the increasing ratio $(R^2-1)/(R^2+R+1)\ge143/157>9/10$. Hence $2\alpha(R)c(1/m)>9/8$ whenever $m>0$ on this box. At $m=0$ the criterion's faithfulness hypothesis fails.

### 34.5. Kernel opening and the normalized minimizer floor

**Proposition 34.4 (support opening).** Fix finite odds and a nonzero singular $X$. In a fixed eigenframe of $M$ open a nonempty subset $A$ of its zero roots to a common $\varepsilon>0$. Write $S$ for the original positive-root labels and set

$$
c_1=\sum_j\left[
\sum_{i\in S,\,k\in A} A_{t_j}x_i^2 w^{(j)}_{ik}
+\sum_{i\in A,\,k\in S} B_{t_j}x_k^2 w^{(j)}_{ik}\right].
\tag{34.18}
$$

If $c_1>0$, the deficit and its ratio to the mass decrease for sufficiently small $\varepsilon$. If $c_1=0$, they increase for sufficiently small $\varepsilon$. Opening the whole kernel always has $c_1>0$. In particular faithful nonnegativity at fixed odds implies strict positivity at every nonzero singular input.

Proof. The linear change from (34.4) is $-c_1\varepsilon$, and the entropy change is $|A|\varepsilon^3\log(\varepsilon^3)+O(\varepsilon^3)$ since the initial mass $T$ is positive. If $c_1>0$ the deficit change is $-c_1\varepsilon+O(\varepsilon^2)$. If $c_1=0$, all directed crossings between $A$ and $S$ vanish, so the energy change is $O(\varepsilon^3)$ and the leading deficit change is $-\alpha(R)|A|\varepsilon^3\log(\varepsilon^3)$. Dividing by the new mass $T+|A|\varepsilon^3$ preserves both leading signs. For example, opening only $|00\rangle$ from support $|11\rangle$ has no one-jump crossing. Opening the whole kernel in that example also opens the one-jump neighbors.

For a whole-kernel opening, zero crossing would make the support projection commute with both jumps and their adjoints. The second jump and its adjoint generate the left matrix factor. This factor supplies $Z\otimes I$, whose product with $J_1$ yields the ordinary right lowering matrix, hence the generated algebra is $M_4(\mathbb C)$. Its commutant is scalar, which rules out a nonzero proper support with zero crossing. A negative singular deficit gives negative faithful deficits by continuity, and a zero singular deficit gives them by the strictly improving opening. $\square$

**Corollary 34.5 (positive smallest-root floor).** At any finite odds let $\Phi=\Delta_{r,R}/T$ on nonzero inputs. Every global minimizer on trace-one densities is faithful. On scaling its largest embedded root to one, its smallest root satisfies

$$
x_0\ge\left(\frac{3}{224R^2}\right)^7 .
\tag{34.19}
$$

Proof. Compactness and continuity on trace-one densities give a minimum, which is at most zero by the scalar input. Proposition 34.4 shows faithfulness. Normalize the roots at such a minimum as $0<x_0\le x_1\le x_2\le x_3=1$. In a fixed eigenframe, all four positive roots may vary independently when differentiating the homogeneous ratio. Ordering is used only to choose a cut at the minimizer, so ties pose no differentiability condition on an eigenbasis.

Let $S_\rho=-\sum_i(p_i/T)\log(p_i/T)$ and use (34.5) to write $\Phi=\mathrm{constant}+\alpha(R)S_\rho-\mathcal R/T$. For $1\le t\le R$,

$$
0\le \frac94\left[\frac{t^3-1}{1+t^3}-\frac{t^2-1}{t^2+t+1}\right]
\le q_t\le\gamma_t(t^3-1) .
\tag{34.20}
$$

The middle bound uses $\alpha(R)\le\alpha(t)$, with the tracial term interpreted by continuity. The difference in brackets has numerator $t(t-1)(t^2+3t+1)$ over $(1+t^3)(t^2+t+1)$. Weighted AM–GM bounds $x_i^2x_k$ by $(2p_i+p_k)/3$ and $x_ix_k^2$ by $(p_i+2p_k)/3$. Using the row and column sums then bounds each mode's reward per unit mass by

$$
\max\left\{\frac{2A_t+B_t}{3},\,\frac{A_t+2B_t}{3}+q_t\right\}\le3.
\tag{34.21}
$$

For the first entry use $A_t+B_t\le9/4$, since $1+t^3-t^2-t=(t-1)^2(t+1)$. For the second use the upper bound in (34.20). The resulting comparison reduces to $t^3-t^2-2t+7\ge0$, since the upper bound is $3(3t^3+t^2+2t-3)/[4(1+t^3)]$. At $t=1+z$ the polynomial is $z^3+2z^2-z+5>0$ because $2z^2-z\ge-1/8$. Thus $\mathcal R/T\le6$.

Differentiation of the normalized deficit at positive roots gives the exact stationarity comparison

$$
T\,\partial_{x_i}\Phi
=3x_i^2\left[\frac{\mathcal R}{T}+\alpha(R)(\log(T/p_i)-S_\rho)\right]
-\partial_{x_i}\mathcal R=0.
\tag{34.22}
$$

Indeed the entropy derivative with respect to $p_i$ is $(\log(T/p_i)-S_\rho)/T$, and the quotient derivative of the reward supplies the term $\mathcal R/T$ in brackets. Here $T\le4$, $S_\rho\ge0$ and $\alpha(R)\le1/2$. The term preceding $-\partial_{x_i}\mathcal R$ is at most $3x_i^2[6+\tfrac12\log(4/x_i^3)]\le21x_i$. For the last estimate use $\log4<2$ and $v\log(1/v)\le1-v$ on $0<v\le1$, giving an upper bound $x_i[21x_i+\tfrac92(1-x_i)]$.

Sum (34.22) over the first $k$ roots for $k=1,2,3$. All reward derivatives are nonnegative by (34.20). For every crossing cell the derivative in its small root is at least $B_{\min}x_k^2$ times its weight, where $B_{\min}=\min(B_R,B_r)$. This follows from the $A_t x_i^2x_\ell$ term if the source $\ell$ is small and from the $B_t x_ix_\ell^2$ term if the target $i$ is small, using $A_t\ge B_t$.

For the physical rank-$k$ cut projection $P_k$, the sum of both directed crossing weights is $\operatorname{Tr}(P_k L^0(P_k))$, with $L^0=\sum_j(K_{J_j}+K_{J_j^\ast})$. Indeed each jump contributes $k-2\operatorname{Tr}(P_k J_jP_k J_j^\ast)$. The four Hermitian Majoranas $J_j+J_j^\ast,\mathrm i(J_j-J_j^\ast)$ anticommute and square to $I$. Write them as $m_a$, $1\le a\le4$. One has $L^0=2\,\mathrm{Id}-\tfrac12\sum_a\operatorname{Ad}_{m_a}$, where $\operatorname{Ad}_{m_a}(Y)=m_aYm_a$. On a word of length $\ell$, conjugation has sign $(-1)^{\ell-1}$ for the $\ell$ letters in the word and $(-1)^\ell$ for the other $4-\ell$. Thus $L^0$ has eigenvalue $\ell$ for even $\ell$ and $4-\ell$ for odd $\ell$. Every nonempty word has trace zero, by conjugation by some letter with negative sign. Distinct words are orthogonal by the same trace argument applied to their product with adjoint, so the words are a basis and the traceless gap is one. This gives $\operatorname{Tr}(P_k L^0(P_k))\ge\operatorname{Tr}[(P_k-kI/4)^2]=k(4-k)/4$.

Combining the crossing estimate with (34.22) yields $21k x_{k-1}\ge B_{\min}x_k^2 k(4-k)/4$. Since $B_t\ge9/(8t^2)$ for $t\ge1$, it follows that $x_{k-1}\ge[3/(224R^2)]x_k^2$. Iterating from $x_3=1$ proves (34.19). The bound localizes global minimizers to a compact domain of faithful spectra. $\square$

### 34.6. Continuation from two full-matrix edges

**Theorem 34.6 (cold tracial-spectator strip).** Let $R_0=\exp(10^{21})$. For every finite $B>R_0$ there is an $\varepsilon_B\in(0,\log 2)$ such that (34.2) is nonnegative for every complex Hermitian $X\succeq0$ if $R_0\le R\le B$ and $0\le\log r\le\varepsilon_B$. Equality holds exactly at $X=cI$ with $c\ge0$.

Proof. Use the norm version of Theorem 32.8 on the cap interval $[0,3\log B]$. Its first-chaos ratio is automatically one for two CAR modes. In the Wick realization the lowering letters are $I\otimes e$ and $e\otimes Z$. Their four normalized Hermitian components anticommute and square to $I$, so every Hermitian first-chaos component $V$ has $V^2$ equal to a nonnegative scalar times $I$. Hence $\|V\|^2=\operatorname{Tr}DV^2$. This holds for both modes with their actual rates, and Theorem 32.8 includes $V=0$. For example, the degree-one quadratic coefficient in the squared Gibbs KMS norm for mode log odds $b$ is $(9/4)\cosh(b/6)[1-g_3(b)/g_3(3\log R)]$ by (24.1)–(24.2). It vanishes for the colder mode and for both modes on the diagonal. Theorem 32.8 supplies strictness with its quartic term also in these cases. It gives a single operator-norm radius $\varrho$ on the complex centered chart $\operatorname{Tr}(DX)=1$ throughout the finite cap interval.

Work on the compact slice $\mathcal S=\{X\succeq0:\operatorname{Tr}X=4\}$. If $\|X-I\|\le s<1$, then $|\operatorname{Tr}(DX)-1|\le s$ and

$$
\left\|\frac{X}{\operatorname{Tr}(DX)}-I\right\|\le\frac{2s}{1-s}.
\tag{34.23}
$$

Choose $s>0$ with $2s/(1-s)<\varrho$. The centered theorem and homogeneity give strict positivity throughout this part of the slice except at $I$. Put $\mathcal K=\{X\in\mathcal S:\|X-I\|\ge s\}$. On $\mathcal K\times[R_0,B]$ Corollary 23.2 and Theorem 21.1 give $\Delta_{1,R}(X)>0$, including the singular boundary. Thus its minimum $m_B$ on this set is positive. On $\mathcal K\times[1,2]\times[R_0,B]$ the energy and entropy in (34.2) are jointly continuous, since $D$ stays faithful and $v\log v$ is continuous at zero. Uniform continuity makes the change from $r=1$ less than $m_B/2$ on the entire compact set with $0\le\log r\le\varepsilon_B$, for a common $\varepsilon_B\in(0,\log2)$. The reference coefficient stays $\alpha(R)$ for this comparison. The two parts of the slice cover every nonzero input by positive scaling. The scalar ray has equality as in §34.1. $\square$

**Corollary 34.7 (near-diagonal continuation of Theorem 33.1).** For every finite $B\ge1$ there is $\eta_B>0$ such that at $1\le r\le R\le B$ and $0\le\log(R/r)\le\eta_B$, the deficit is nonnegative for every complex positive semidefinite $X$, with equality precisely on the scalar ray.

Proof. Use the same $\mathcal S,\mathcal K$ and radius for the interval $[0,3\log B]$. On $\mathcal K\times[1,B]$ Theorem 33.1 gives a positive minimum of $\Delta_{R,R}$, with singular inputs included. Joint continuity on the compact domain $X\in\mathcal K$, $1\le r\le R\le B$ yields a uniform positive width by comparing $r$ to $R$, since $|R-r|\le B\log(R/r)$. The scalar neighborhood and homogeneity complete the proof. This continuation uses the published all-temperature equal-odds theorem, including the tracial endpoint. [Theorem 33.1][wu34-33] $\square$

The width in Theorem 34.6 is existential for each finite band. Theorem 34.3 gives explicit independent odds and spectral intervals. The all-matrix inequality for unrestricted separated unequal odds remains open.

### 34.7. Exact replay and provenance

This section is an append payload for *Wu’s cubic inequality near the tracial-spectator rank-two orbit*. The base is the volume through §33 as published by Theory PR #161, with SHA-256 `ef9c5355a135f88303d5477fc8429511fedb7997eb410a6abe6e499dbe2a3a84`. Its final 18,759 bytes are the pinned `../wu-cubic-join-cold-band/manuscript.txt` with SHA-256 `3b3e2e676e4c4a3e22e4bcff51ee784403fa8c75ecae62765ffb2ff47a4a7275`. Theorem 33.1 supplies the all-temperature equal-odds comparison in Corollary 34.7. Corollary 23.2 and Theorem 21.1 supply the cold edge, and Theorem 32.8 supplies the uniform actual-odds local radius. The pinned volume records the proofs and replay provenance for these inputs. [Pinned volume and §33][wu34-33] · [Cold cutoff][wu34-cold] · [Uniform neighborhood][wu34-local] · [Theory PR #161][wu34-pr]

Wu v1 is the literature source for the two-mode generator, entropy, embedding and coefficient, and for the one-mode bound. Its retained verbatim source record is `../nontracial-ou-primary-source-check-20261117/source-evidence.json` and pins the archive member `Arakiv2_copy.tex` at SHA-256 `c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c`. [Wu v1][wu34-wu] · [Source archive](https://arxiv.org/src/2610.33686v1)

The repository-derived arguments build on the equal-odds parity calculation in `../wu-full-four-spectrum-hot-middle-20261201/proof.txt` and its independent audit, the one-distinguished-level comparison in `../wu-signed-one-distinguished-level.txt`, and the earlier conditional comparison and marginal floor in `../wu-cubic-unequal-near-diagonal/full-temperature-decisive-result.txt`. The near-diagonal continuation uses the compact-slice argument of `../wu-cubic-unequal-near-diagonal/proof.txt` with the uniform local radius and the published diagonal theorem. The present source is `proof.txt`, with `audit.txt` recording the independent review of the physical quantifiers, both sign arguments and the parity formula. The audit supplies the normalized differentiation (34.22), which directly compares the crossing reward to the positive bracket at stationarity, and the rephasing-invariant replacement (34.11)–(34.12). The original example's single imaginary edge checks coordinate nonreality. The three-edge product proves the stronger invariant used here.

| Local input | SHA-256 |
| --- | --- |
| `proof.txt` | `b43e7f31c29b57e5e038baaa9c3c9533c33ccd63dc87fcf9ea2dd9022dccc6ed` |
| `audit.txt` | `b691d7ca4c910151b14b87fef870f4ed593dc4a9558eb3b3a6e75a59d192ba1a` |
| `replay.py` | `f6588fde4d1f4bd96911f41ddd6e1f5522738a9e91f3cf9da270796086ced4f4` |

From the directory holding these files, run the two certificates with assertions enabled. Both commands exited zero under Python 3.9.6 and SymPy 1.14.0. The second program uses only the standard library.

~~~sh
python3 -B replay.py
awk '/^BEGIN PYTHON$/{p=1;next}/^END PYTHON$/{p=0}p' audit.txt | python3 -B -
~~~

Both programs reduce a positive rational logarithm argument by powers of two to $1\le w\le2$. With $z=(w-1)/(w+1)$, the lower endpoint uses $2\sum_{j=0}^{N-1}z^{2j+1}/(2j+1)$ and the upper endpoint adds $2z^{2N+1}/[(2N+1)(1-z^2)]$. This tail follows by replacing each omitted denominator by $2N+1$ and summing the geometric series. The original replay uses $N=24$, while the independent interval computation uses $N=16$. Binary shifts use the same enclosure of $\log2$ with the corresponding signed multiplier. All endpoints and comparison margins below are rational.

| Quantity | Open interval in units of $10^{-9}$ |
| --- | ---: |
| $I(1/8)$ | $(263201389,263201390)$ |
| $L_*$ | $(1142435784,1142435785)$ |
| Lower-bound expression in (34.17) | $(33852889,33852890)$ |
| Coordinate deficit, neither plane swapped | $(463746,463747)$ |
| Coordinate deficit, odd plane swapped | $(321880209,321880210)$ |
| Coordinate deficit, even plane swapped | $(1791076484,1791076485)$ |
| Coordinate deficit, both planes swapped | $(1111489104,1111489105)$ |
| Warm shortfall at $F_0$ | $(174161,174162)$ |
| Total deficit at $F_0$ | $(954472,954473)$ |

The original replay checks the box at the coarser $h^3/40$ margin, the four coordinate deficits and the conditional comparison before rotation. It also checks the signed reward identity on complex even and odd rotations at unequal and equal odds, including tied and zero roots, the two support-opening energy orders, and the physical sandwich against the directed cells on a singular complex input. The independent numerical replay produces the table and checks the stronger Weyl comparison $4/10^7<a_{16}/2$, the log derivative bound and the final perturbation margins. The audit separately checked the six-coefficient reward identity on independent Gaussian-rational frames and the 16 tracial generator eigenwords.

The following supplement reproduces the audit's exact phase and gap checks and verifies the polynomial reduction used in the normalized derivative bound. Run the block as written with the same Python and SymPy. It computes the phase identity symbolically before substituting the rational parameter. The gap check uses exactly the physical jumps (34.1).

~~~sh
python3 -B - <<'PY'
from itertools import combinations
from sympy import I, Rational, conjugate, diag, expand, eye, factor, symbols, zeros

nu = symbols("nu", real=True)
c = (1 - nu**2) / (1 + nu**2)
s = 2*nu / (1 + nu**2)

def rotation(i, j, phase=1):
    matrix = eye(4)
    matrix[i, i] = matrix[j, j] = c
    matrix[j, i] = phase*s
    matrix[i, j] = -conjugate(phase)*s
    return matrix

V = rotation(0, 1)*rotation(0, 2)*rotation(3, 1)*rotation(3, 2, I)
P = V.H*diag(1, 0, 0, 1)*V
triangle = expand(P[0, 1]*P[1, 2]*P[2, 0], complex=True)
imaginary_part = factor(triangle.as_real_imag()[1])
assert factor(imaginary_part + c**8*s**4) == 0
assert imaginary_part.subs(nu, Rational(1, 10**8)) < 0
assert 8*Rational(1, 10**8) < Rational(2, 10**7)

t, z = symbols("t z")
q_difference = (t**3-1)/(1+t**3) - (t**2-1)/(t**2+t+1)
denominator = (1+t**3)*(t**2+t+1)
assert factor(q_difference*denominator) == t*(t-1)*(t**2+3*t+1)
reward_polynomial = t**3-t**2-2*t+7
assert expand(reward_polynomial.subs(t, z+1)) == z**3+2*z**2-z+5
assert Rational(9, 8)/(4*21) == Rational(3, 224)

J1, J2 = zeros(4), zeros(4)
J1[0, 1], J1[2, 3] = 1, -1
J2[0, 2], J2[1, 3] = 1, 1
letters = [J1+J1.H, I*(J1-J1.H), J2+J2.H, I*(J2-J2.H)]

def dissipator(jump, word):
    occupation = jump.H*jump
    return (occupation*word + word*occupation)/2 - jump.H*word*jump

for degree in range(5):
    for selected in combinations(letters, degree):
        word = eye(4)
        for letter in selected:
            word = word*letter
        generator = sum((dissipator(jump, word)
                         for jump in (J1, J1.H, J2, J2.H)), zeros(4))
        eigenvalue = 4-degree if degree % 2 else degree
        assert generator == eigenvalue*word

print("Phase invariant, reward identities and all 16 CAR words verified.")
PY
~~~

The exact replays certify the displayed constants and algebraic checks. The optimization over all frames, the normalized minimizer floor and the compact continuations use the ordinary proofs above.

[wu34-wu]: https://arxiv.org/html/2610.33686v1
[wu34-cap]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu34-33]: https://github.com/the-omega-institute/trureturing-source-theories/blob/60427f11b0c0503c3dac604a5449f9d86d8c5877/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#33-wus-equal-odds-cubic-inequality-for-two-car-modes-at-all-temperatures
[wu34-cold]: https://github.com/the-omega-institute/trureturing-source-theories/blob/60427f11b0c0503c3dac604a5449f9d86d8c5877/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#23-a-sharper-weighted-hessian-bound-and-an-explicit-cold-cutoff
[wu34-local]: https://github.com/the-omega-institute/trureturing-source-theories/blob/60427f11b0c0503c3dac604a5449f9d86d8c5877/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#325-the-physical-comparison-and-the-uniform-neighborhood
[wu34-pr]: https://github.com/the-omega-institute/trureturing-source-theories/pull/161

## 追加锚（本行以下为增补区）

## 35. Wu’s cubic inequality for two CAR modes with a repeated middle weighted root

Theorem 35.4 covers all finite unequal odds and all complex frames at a repeated middle weighted root. It extends the one-distinguished-root comparison of Theorem 34.3 to two endpoint lines and uses the repeated-level expansion of §32D in the reference and control volume. The sharpness quantifier and the two commuting-jump obstructions are in §35.4. [Theory #171][wu35-pr] · [Reference and control, §32D][wu35-32d]

### 35.1. Physical normalization and the single-mode minimum

Use ordinary trace, natural logarithms and occupation order $00,01,10,11$. For each finite $t\ge1$ set $a_t=(1+t^3)^{-1}$, $b_t=t^3a_t$, $d_t=\operatorname{diag}(a_t,b_t)$ and $\gamma_t=9a_t/4$. For $1\le r\le R<\infty$ put $D=d_r\otimes d_R$, $G=D^{1/6}$ and $Y=GXG$. The lowering jumps in this convention are

$$
\begin{aligned}
e&=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),
\qquad W=\operatorname{diag}(1,1,1,-1),\\
J_r&=W(e\otimes I)W=e\otimes Z,\qquad J_R=I\otimes e.
\end{aligned}
\tag{35.1}
$$

The subscripts $r,R$ label the two distinct modes even when the ratios coincide. In these coordinates the Wick lowering letters, up to normalization, are $e\otimes I$ and $Z\otimes e$. Each dissipator commutes in its action with multiplication by the other mode's Wick letters. On its own single-mode basis $I$, the Wick letter, its adjoint and $N_t-b_t I$, it has rates $0,1,1,2$, where $N_t=J_t^\ast J_t$. Hence the sum has the Wick-degree rates of Wu's number generator. Equivalently, Wu's product channel (3.20)–(3.27) conjugates the first qubit channel by $W$ in this tensor order. Conjugation of both jumps by $W$ gives the warm jump $e\otimes I$ and the cold jump $Z\otimes e$ used in §34.1 and commutes with $D$. [Wu v1, two-mode channel][wu35-channel]

With $K_J(A)=\{J^\ast J,A\}/2-J^\ast A J$ use the positive Dirichlet-sign generator $L=\sum_{t=r,R}(2a_t K_{J_t}+2b_t K_{J_t^\ast})$, summing over modes. Let $f(u)=u\log u$ for $u>0$ and $f(0)=0$. At $s=3$ the physical forms at cap $\beta=3\log R$ are

$$
\begin{aligned}
T&=\operatorname{Tr}Y^3,\qquad
E_D(X)=\tfrac98\operatorname{Tr}(Y^2G L(X)G),\\
H_D(X)&=\operatorname{Tr} f(Y^3)-f(T)-\operatorname{Tr}(Y^3\log D),\\
\alpha(t)&=\frac{3(t^2-1)}{4(t^2+t+1)\log t}\quad(t>1),\qquad
\alpha(1)=\tfrac12,\qquad
\Delta_{r,R}(X)=E_D(X)-\alpha(R)H_D(X).
\end{aligned}
\tag{35.2}
$$

At $\beta=3\log t>0$, (3.55) gives $\alpha(t)^{-1}=(2\beta/9)[\coth(\beta/3)+\coth(\beta/6)]$. The function $u\coth u$ is strictly increasing for $u>0$ because $\sinh(2u)>2u$, and it tends to $1$ as $u$ decreases to zero. Thus $\alpha$ is positive, continuous and strictly decreasing on the finite ratios $t\ge1$. [Wu v1, (3.54)–(3.55)][wu35-deficit]

The modular identity $GJG^{-1}=t^{-1/2}J$ for $J=J_t$ gives gain terms $-2a_t tJ^\ast YJ$ and $-2b_t t^{-1}JYJ^\ast$ in the sandwiched generator. The anticommutator terms have projections $N=J^\ast J$ and $I-N=JJ^\ast$. After contracting against $(9/8)Y^2$ and cycling the trace, the mode energy is

$$
E_t(Y;J)=\gamma_t\operatorname{Tr}\bigl([t^3(I-N)+N]Y^3\bigr)
-\gamma_t\bigl[t^2\operatorname{Tr}(Y^2JYJ^\ast)+t\operatorname{Tr}(YJY^2J^\ast)\bigr].
\tag{35.3}
$$

The same formula defines $E_t(B;e)$ for a weighted qubit. In a complex orthonormal eigenbasis $(v_i)$ with roots $(x_i)$, the directed cost at target $x$ and source $y$ is $C_t(x,y)=\gamma_t(tx-y)^2(tx+y)$. The weights are $w_{ik}=|\langle v_i,Jv_k\rangle|^2$ with row and column sums $1-\langle v_i,Nv_i\rangle$ and $\langle v_k,Nv_k\rangle$, respectively. Summing $C_t(x_i,x_k)w_{ik}$ gives (35.3). The matrix elements use the signed jumps in (35.1).

**Lemma 35.1 (modewise minimum at fixed endpoint occupations).** Let $Y=nI+(m-n)P+(1-n)Q$ with $0\le m\le n\le1$ and complex orthogonal rank-one projections $P,Q$. Put $(P_-,P_+)=(P,Q)$ and $(x_-,x_+)=(m,1)$. For one physical jump $J=J_t$, set $\nu_i=\operatorname{Tr}(P_iN)$ and $w_{ik}=\operatorname{Tr}(P_iJP_kJ^\ast)$ for $i,k\in\{-,+\}$. Define

$$
\begin{aligned}
u_i&=(\sqrt{1-\nu_i},\sqrt{\nu_i})^{\mathsf T},\qquad
B_{t,i}=nI_2+(x_i-n)u_i u_i^\ast,\\
K_{ik}&=\gamma_t(x_i-n)(x_k-n)\bigl[t^2(x_i+n)+t(x_k+n)\bigr].
\end{aligned}
\tag{35.4}
$$

The comparison blocks have roots $(m,n)$ and $(n,1)$, and the following identity gives the minimum over all frames at the two prescribed occupations for this mode.

$$
\begin{aligned}
E_t(Y;J)&=E_t(B_{t,-};e)+E_t(B_{t,+};e)+L_t,\\
L_t&=\sum_i K_{ii}\bigl[\nu_i(1-\nu_i)-w_{ii}\bigr]
      +\sum_{i\ne k}(-K_{ik})w_{ik}\ \ge0 .
\end{aligned}
\tag{35.5}
$$

Proof. Subtract the separable cost $C_t(x,n)+C_t(n,y)-C_t(n,n)$ from each directed cost. Its weighted sum depends only on the roots and the two endpoint occupations, since the two lines at $n$ have total occupation $2-\nu_--\nu_+$. The remaining cost is zero if either root equals $n$ and is $-K_{ik}$ on the endpoint cells. The bracket in (35.4) is nonnegative, so $K_{ii}\ge0$ and $K_{ik}\le0$ for $i\ne k$. The jump maps the occupied plane isometrically onto the empty plane and vanishes on the empty plane. Cauchy–Schwarz applied to the two components of each endpoint gives $w_{ii}\le\nu_i(1-\nu_i)$.

Choose orthonormal $f_-,f_+$ in the empty plane. The planes spanned by $(f_i,J^\ast f_i)$ are mutually orthogonal and reduce $J$ and $J^\ast$. Place endpoint $i$ at $\sqrt{1-\nu_i}\,f_i+\sqrt{\nu_i}\,J^\ast f_i$ and use root $n$ on its orthogonal line within that plane. The jump is $e$ in each ordered basis and the weighted matrices are exactly $B_{t,i}$. This realizes both diagonal bounds and gives zero off-diagonal endpoint weights. The separable sum is preserved, so subtracting the achieved energy proves (35.5). The construction applies separately to each physical mode. Both equalities in (35.5) refer to the energy contributions of the same original $Y$, and the two auxiliary frames may differ. At a tie the corresponding centered coefficient vanishes. $\square$

### 35.2. The entropy identity and qubit equality

**Lemma 35.2 (entropy of the comparison blocks).** With the blocks of Lemma 35.1 define $H_t(B)=\operatorname{Tr}f(B^3)-f(\operatorname{Tr}B^3)-\operatorname{Tr}(B^3\log d_t)$. Set $T_-=m^3+n^3$, $T_+=n^3+1$, $T=T_-+T_+$ and $S_0=f(m^3)+2f(n^3)+f(1)$. Then

$$
\begin{aligned}
\sum_{t=r,R}\sum_{i\in\{-,+\}}H_t(B_{t,i})&=H_D(X)+I_\ast,\\
I_\ast&= S_0+f(T)-2f(T_-)-2f(T_+)\\
      &= T D_{\mathrm{rel}}(\pi\Vert\pi_{\mathrm{row}}\otimes\pi_{\mathrm{col}}),
\qquad
\pi=\frac1T\begin{pmatrix}m^3&n^3\\ n^3&1\end{pmatrix}.
\end{aligned}
\tag{35.6}
$$

Here $I_\ast\ge0$ with equality exactly for $m=n^2$, including the case $T_-=0$.

Proof. Each $H_t(B)$ is the mass $\operatorname{Tr}B^3$ times the relative entropy of the trace-one cube to $d_t$ when that mass is positive, and is zero at zero mass. It is nonnegative by Klein's inequality. For a fixed mode the preserved occupations and the cube expansion give the sum of the two qubit log-field terms as $\operatorname{Tr}(Y^3[(\log a_t)I+3(\log t)N_t])$. The two fields sum to $\log D$. Each mode contributes one $S_0$ and the two mass normalization terms $-f(T_-)-f(T_+)$. Subtracting the physical entropy gives the first expression for $I_\ast$. Both marginals of the classical block table are $(T_-,T_+)/T$, giving the second expression by expansion. Every occupied cell has positive product-marginal mass. Classical relative entropy vanishes precisely at the product distribution, which for this two-by-two table is equivalent to $m^3=n^6$, also when the first row and column vanish. The table encodes the comparison block masses and the common spectrum. $\square$

**Lemma 35.3 (strict cubic qubit bound).** For a finite $t\ge1$ and any positive semidefinite weighted qubit $B$, put $F_t(B)=E_t(B;e)-\alpha(t)H_t(B)$. Then $F_t(B)\ge0$, with equality exactly when $B^3=(\operatorname{Tr}B^3)d_t$.

Proof. The inequality is Wu v1, Theorem 3.1, at parameter magnitude $(3/2)\log t$, with the singular case by continuity. The following scalar calculation gives the equality condition. Write $a=a_t$, $b=b_t$, $\gamma=\gamma_t$ and $\alpha=\alpha(t)$, and put

$$
\begin{aligned}
c&=\gamma t(t+1)/2,\qquad e_0=\gamma t(t-1)/6,\\
d&=\frac{2\gamma t(t-1)(t^2+4t+1)}{3(t^2+t+1)},\qquad
h=\gamma(t-1)^2(t+1)+\alpha\log(4ab).
\end{aligned}
$$

Let $v\le w$ be the roots and $z=1-2\nu$ for occupation $\nu$ of the upper line. The two self weights are $(1-z^2)/4$, and the low/high and high/low weights are $(1-z)^2/4$ and $(1+z)^2/4$ in target/source order. Expanding (35.3) and the entropy field, whose linear coefficient in $z$ is $(3/2)\log(t)(w^3-v^3)$, gives

$$
\begin{aligned}
F_t(B)
&=\tfrac h2(v^3+w^3)
+\alpha\bigl[(v^3+w^3)\log((v^3+w^3)/2)-f(v^3)-f(w^3)\bigr]\\
&\quad+\tfrac12\bigl[c(w-v)^2(w+v)(1+z^2)
+(d(w^3-v^3)+2e_0(w-v)^3)z\bigr].
\end{aligned}
\tag{35.7}
$$

The linear term uses $d+2e_0=\gamma(t^3-1)-3\alpha\log t$. For $0<v<w$ use the ratio $q=w/v$, and define

$$
\begin{aligned}
A(q)&=c(q-1)^2(q+1),\qquad
N(q)=(d+2e_0)(q^2+1)+(d-4e_0)q,\\
Q(q)&=\log((1+q^3)/2)-\frac{3q^3\log q}{1+q^3},\\
g_t(q)&=\frac h2+\alpha Q(q)+\frac{A(q)}{2(1+q^3)}
-\frac{N(q)^2}{8c(q+1)(1+q^3)} .
\end{aligned}
$$

Completing the square in (35.7) gives

$$
\frac{F_t(B)}{v^3+w^3}
=g_t(q)+\frac{A(q)}{2(1+q^3)}
\left[z+\frac{N(q)}{2c(q-1)(q+1)}\right]^2 .
\tag{35.8}
$$

For $q>1$, differentiation gives

$$
\begin{aligned}
g_t'(q)&=\frac{q^2}{(1+q^3)^2}[D_0(\log q)-9\alpha\log q],\\
D_0(x)&=2p_0\sinh(2x)+2q_0\sinh x-k_0\tanh(x/2),\\
p_0&=\frac{(d-4e_0)^2+4(c-3e_0)(c+3e_0)}{8c},\\
q_0&=\frac{d^2+4de_0+2c^2+22e_0^2}{2c},\qquad
k_0=\frac{3(d+8e_0)^2}{8c}.
\end{aligned}
\tag{35.9}
$$

Indeed $Q'(q)=-9q^2\log(q)/(1+q^3)^2$, and the rational part of the derivative after multiplication by $(1+q^3)^2/q^2$ collects into $p_0(q^2-q^{-2})+q_0(q-q^{-1})-k_0(q-1)/(q+1)$. Since $c-3e_0=\gamma t>0$ and $d,e_0\ge0$, the coefficients $p_0,q_0$ are positive and $k_0\ge0$. Thus

$$
D_0''(x)=8p_0\sinh(2x)+2q_0\sinh(x)
+\tfrac{k_0}{2}\operatorname{sech}^2(x/2)\tanh(x/2)>0\qquad(x>0).
$$

As $D_0(0)=0$, its secant slope $D_0(x)/x$ strictly increases on $x>0$. For $t>1$, substitution of $\alpha\log t=3(t^2-1)/(4(t^2+t+1))$ gives $D_0(\log t)=9\alpha\log t$ and $N(t)=2c(t-1)(t+1)$. Hence $g_t$ has its unique minimum at $q=t$. There the square vanishes at $z=-1$, the Gibbs-aligned qubit, so $g_t(t)=0$ by vanishing of the energy and entropy. At $t=1$, $D_0'(0)=9\alpha(1)$ and $g_1(1)=0$ by substitution, so $g_1'(q)>0$ for $q>1$.

For $v=w>0$ the deficit per mass is $h/2\ge g_t(1)$, using the continuous rational formula at $q=1$. This is positive for $t>1$, and a flat qubit at $t=1$ is Gibbs. For $v=0<w$, $Q(q)$ tends to $-\log 2$ and the rational terms in $g_t$ have finite limits. Since $g_t$ strictly increases for $q>t$, $g_t(\infty)>0$. Continuity of (35.7) then gives $F_t(B)\ge w^3g_t(\infty)>0$. Finally $B=0$ has zero energy and entropy. These cases and (35.8) give the stated equality condition. [Wu v1, Theorem 3.1][wu35-qubit] $\square$

### 35.3. Strict inequality at unequal odds

**Theorem 35.4 (two-mode CAR cubic inequality at repeated middle weighted roots).** Let $1\le r\le R<\infty$ be cube roots of the two Gibbs odds, with $D=d_r\otimes d_R$, $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$, and cap $\beta=3\log R$. Use the physical CAR generator from (35.1)–(35.2) at exponent $s=3$. For every pair of complex orthogonal rank-one projections $P,Q$ and every $0\le m\le n\le1$, set

$$
Y=nI+(m-n)P+(1-n)Q,\qquad X=D^{-1/6}YD^{-1/6}.
$$

If $r<R$ then $E_D(X)-\alpha(R)H_D(X)>0$, including all tied and zero-root faces. On this normalization the deficit has a positive lower bound over all roots and frames for every nonempty compact subset of the finite unequal-odds domain. The strict inequality extends by homogeneity to every nonzero complex positive semidefinite $X$ with a repeated middle eigenvalue of $D^{1/6}XD^{1/6}$, equivalently of its cube. For $r=R$ the deficit is nonnegative on the same spectral family, with equality exactly at scalar physical inputs $X=cI$, $c\ge0$. At unequal odds the zero input gives equality on the unnormalized family.

Proof. Combine (35.5) and (35.6) with the qubit deficits of Lemma 35.3. This gives the exact decomposition

$$
\Delta_{r,R}(X)=\alpha(R)I_\ast+
\sum_{t=r,R}\left\{L_t+\sum_{i\in\{-,+\}}\left[
F_t(B_{t,i})+(\alpha(t)-\alpha(R))H_t(B_{t,i})
\right]\right\}.
\tag{35.10}
$$

All terms on the right are nonnegative by (35.5), (35.6), Lemma 35.3 and monotonicity of $\alpha$. Each qubit keeps its own Gibbs reference. The upper blocks have positive mass $1+n^3$ and roots $(n,1)$. Their two qubit deficits can vanish simultaneously only if $n=1/r=1/R$. More explicitly, the estimates for $g_t$ give

$$
\Delta_{r,R}(X)\ge\alpha(R)I_\ast
+(1+n^3)\bigl[g_r(1/n)+g_R(1/n)\bigr],
\tag{35.11}
$$

where $1/n=\infty$ at $n=0$, and the estimate at $n=1$ uses $h/2\ge g_t(1)$. The right side is positive at unequal odds. For $m=n=0$ the lower blocks have zero mass and $I_\ast=0$, while both upper blocks are rank one and give strictness. At $m=0<n$ one has $I_\ast>0$. The formulas also cover $m=n$ and $n=1$.

At equal ratio $t$ equality forces $m=n^2$ by (35.6) and $n=1/t$ by the upper block equality. For $t>1$, both qubit spectra have distinct positive roots. Each lower endpoint must be empty and each upper endpoint occupied for each mode, by their Gibbs alignment. Thus $P$ projects onto $00$, $Q$ onto $11$, and $Y=\operatorname{diag}(t^{-2},t^{-1},t^{-1},1)$ is proportional to $D^{1/3}$. At $t=1$, $m=n=1$ and $Y=I$. A scalar physical input gives zero directly since $L(I)=0$ and its weighted cube is proportional to $D$.

For finite odds the reference is faithful and the energy and entropy are continuous in the roots and the complex frame, also on the singular faces by $f(0)=0$. The normalized root triangle and the space of orthogonal rank-one pairs are compact, giving the positive minimum on the asserted compact odds sets. Any nonzero input of the specified spectral type has weighted roots $(hm,hn,hn,h)$ with $h>0$. Scaling $Y$ and $X$ by $h$ multiplies the energy and entropy by $h^3$, since the entropy's two scalar logarithmic contributions cancel. This proves the unnormalized claim. $\square$

### 35.4. Sharpness of the cap and exact comparison obstructions

**Corollary 35.5 (sharp cap uniformly in the warm odds).** For each fixed finite $R>1$, $\alpha(R)$ is the largest coefficient valid on the repeated-middle family simultaneously for all $1\le r<R$. At each fixed unequal pair the coefficient admits a strict improvement on this family. The same $\alpha(R)$ is an upper bound for any coefficient on the full two-mode positive cone at any fixed pair $1\le r\le R$ with $R>1$.

Proof. Take a cold qubit $B_\theta$ with roots $(1/R,1)$, whose upper line is rotated from $|1\rangle$ by an angle $\theta$, so that $z=-1+2\sin^2\theta$. Its entropy is exactly $3\log R(1-R^{-3})\sin^2\theta$. At $q=R$ the square in (35.8) gives a positive constant times $\sin^4\theta$ for the deficit. It follows that $E_R(B_\theta;e)/H_R(B_\theta)\longrightarrow\alpha(R)$ as $\theta$ tends to zero through nonzero angles.

Put $A=\operatorname{diag}(1/r,1)$ and lift by $Y=W(A\otimes B_\theta)W$. Conjugating both jumps by $W$ puts them at $e\otimes I$ and $Z\otimes e$. The warm contribution vanishes because $A^3$ is proportional to $d_r$. Since $[A,Z]=0$, (35.3) multiplies the cold qubit energy by $\operatorname{Tr}A^3$. The product logarithm and the Gibbs alignment of $A$ give the same multiplier for $H_D$ relative to $H_R(B_\theta)$. This proves the coefficient upper bound on the full cone. At $r=R$ the lift has roots $(R^{-2},R^{-1},R^{-1},1)$. A coefficient valid uniformly over $1\le r<R$ at this fixed $R$ would extend to $r=R$ by continuity for each of these fixed weighted inputs, taking $X=D^{-1/6}YD^{-1/6}$ for each pair. The limiting ratio therefore proves sharpness with the asserted quantifier. At the fully tracial cap the whole-cone coefficient upper bound $1/2$ also follows by lifting the tracial qubit sharpness example of Wu v1.

At a fixed unequal pair Theorem 35.4 gives a positive minimum $\delta$ on the normalized family. There $H_D(X)\le T\log(1/\lambda_{\min}(D))\le4\log(1/\lambda_{\min}(D))$. Adding $\delta/[4\log(1/\lambda_{\min}(D))]$ to $\alpha(R)$ preserves the bound, first on the normalization and then by homogeneity. [Wu v1, one-qubit sharpness][wu35-qubit] $\square$

**Proposition 35.6 (two untwisting comparisons fail at $(r,R)=(2,4)$).** In (35.1)–(35.2) take $m=1/4$, $n=1/2$, $P=uu^\ast$ and $Q=vv^\ast$, with $u=(1,1,1,0)^{\mathsf T}/\sqrt3$ and $v=(0,-1,1,1)^{\mathsf T}/\sqrt3$. Replacing the warm jump by $e\otimes I$ produces commuting jumps. The physical energy on $Y$ is smaller than the commuting-jump energy on $Y$ by $1/12$ and smaller than the commuting-jump energy on $WYW$ by $9/260$. The physical deficit is greater than $1143/3640$.

Proof. The two vectors are orthonormal and give

$$
Y=\frac1{12}\begin{pmatrix}
5&-1&-1&0\\
-1&7&-3&-2\\
-1&-3&7&2\\
0&-2&2&8
\end{pmatrix},
\qquad D=\operatorname{diag}(1,64,8,512)/585 .
$$

For each jump $J$ apply the sandwiched linear map

$$
\mathcal A_t(Y;J)=
\frac{NY+YN+t^3[(I-N)Y+Y(I-N)]-2tJ^\ast YJ-2t^2JYJ^\ast}{1+t^3}
$$

with $N=J^\ast J$ and contract against $(9/8)Y^2$ for the given input. The two mode values and their sum are

$$
\begin{array}{c|ccc}
 &\text{warm}&\text{cold}&\text{sum}\\
\mathrm{CAR}\text{ on }Y &117/256&12663/16640&5067/4160\\
\text{commuting on }Y &415/768&12663/16640&16241/12480\\
\text{commuting on }WYW &117/256&13239/16640&5211/4160 .
\end{array}
$$

Thus the physical energy minus the respective comparison energies is $-1/12$ and $-9/260$. The fixed $D$ commutes with $W$, so both comparisons use the same entropy. The mass is $81/64$, and the diagonal of $Y^3$ is $(17,73,73,80)/192$. Inserting these entries and the four cubed roots into (35.2) gives $H_D=(81/64)\log(65/9)-(27/64)\log2$. Since $\alpha(4)=15/(56\log2)$ and $65/9<8$, it follows that $\alpha(4)H_D<405/448$ and hence the physical deficit exceeds $5067/4160-405/448=1143/3640$. $\square$

### 35.5. Direct equal-cap substitution

The independent audit also tests changing the warm reference directly to the cold reference while holding the weighted input fixed. Write $\Phi_{t,4}(Y)=\Delta_{t,4}(G^{-1}YG^{-1})$ with $G=(d_t\otimes d_4)^{1/6}$. For $Y_u=\operatorname{diag}(u^{-2},u^{-1},u^{-1},1)$, the warm energies at ratios $2,4$ are $(0,243/2080)$ at $u=2$ and $(195/2048,0)$ at $u=4$ by (35.3). The cold contributions cancel in the difference. The entropy change from $(4,4)$ to $(2,4)$ is $T\log(9/65)+3\log(2)\operatorname{Tr}(Y_u^3N_r)$. Consequently

$$
\begin{aligned}
(\Phi_{2,4}-\Phi_{4,4})(Y_2)
&=-\frac{243}{2080}+\frac{15}{56}\frac{81}{64}\left[\log_2(65/9)-\frac83\right]
<-\frac{891}{232960},\\
(\Phi_{2,4}-\Phi_{4,4})(Y_4)
&=\frac{195}{2048}-\frac{15}{56}\left(\frac{65}{64}\right)^2
\left[\frac{192}{65}-\log_2(65/9)\right]>\frac{65}{4096}.
\end{aligned}
$$

The rational estimates use $(65/9)^3>2^8$ and $65/9<2^3$. These opposite signs rule out a direct order between the two deficits on the repeated-middle family.

### 35.6. Sources, audit and outstanding scope

The literature-attested inputs are Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for $q$-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1, (2.3)–(2.5) for the forms and embedding, (3.20)–(3.27) for the two-mode channel, Theorem 3.1 for the qubit inequality and (3.54)–(3.55) for the target and coefficient in Remark 3.15. The two-endpoint comparison, entropy transfer, two-mode strictness, restricted sharpness quantifier and exact witness in this section are repo-derived. Lemma 35.3 uses the repository's one-mode cubic scalar calculation with the strict derivative signs retained and independently checked. The earlier supplies for the two-mode reduction are the repeated-root expansion in §32D of the reference and control volume and the one-distinguished-root comparison in §34.4 of this volume. [Wu v1][wu35-arxiv] · [Wu v1, (3.54)–(3.55)][wu35-deficit] · [Reference and control, §32D][wu35-32d] · [Theory #171][wu35-pr]

The author proof and independent audit were produced on 1 December 2026 in separate Codex sessions using the same gpt-6.2-sol model family. The audit followed the pinned terminal proof, re-derived the signed energy and entropy identities, checked the scalar convexity algebra symbolically and independently evaluated the witness and complex-frame tests in exact arithmetic. Its verdict passed without a substantive proof repair. This append uses the theory-volume-template and codex-theory-ingest conventions. The published prefix through §34 is from Theory #171, merge commit `4252488fa33ee1f90f52840b6747deb99696ad17`, SHA-256 `2a6354eded948d2fd6914f2081a915b65ba3ec2597ccd7e56422a72fd4acf8d8`.

- Author proof, `proof.txt`, SHA-256 `230980464ef83db053976101763551e1c3975b5ab039b157659071143c20c835`.
- Author exact replay, `replay.py`, SHA-256 `a915a609314af436a22712ccd29a6fff518ac69b646353be974ae2a62950f731`.
- Independent audit, `../wu-unequal-repeated-middle-audit-20261201/audit.txt`, SHA-256 `408bffcc2de68005434a88e9e86fcefc5464f248190a5ee5020499ad850f468a`.
- Independent audit result, `../wu-unequal-repeated-middle-audit-20261201/result.txt`, SHA-256 `046c69ac660ade2873abb5f5f18b8f8818c40622a72c9b4c969a3765abc4972f`.

The author replay runs as `python3 -B replay.py` with SymPy 1.14.0. It checks the three exact witness energies and the comparison identity on Gaussian-rational frames, including singular cases. The audit independently recovers the two signed gaps and positive deficit bound, and checks the scalar coefficient and derivative identities by rational-function cancellation. The ordinary arguments in §§35.1–35.4 establish the universal statements.

The inequality at arbitrary separated unequal odds with four distinct weighted roots remains outstanding outside the previously proved regions, including those of §34. Centering at a point between distinct middle roots can put two different roots on the same side and reverse the useful off-diagonal sign. For example, with $t=2$, roots $(1/8,1/4,1/2,1)$ and center $3/8$, the directed cell from $1/4$ to $1/8$ has centered cost $-13/512$ and weight one when these lines are $01$ and $00$ for $J=I\otimes e$. This shows the boundary of the sign argument. Wu's unrestricted conjecture retains its original quantifiers and remains outstanding here. [Wu v1, Conjecture 3.14 and Remark 3.15][wu35-deficit]

[wu35-arxiv]: https://arxiv.org/abs/2610.33686v1
[wu35-channel]: https://arxiv.org/html/2610.33686v1#S3.E20
[wu35-qubit]: https://arxiv.org/html/2610.33686v1#S3.Thmtheorem1
[wu35-deficit]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu35-pr]: https://github.com/the-omega-institute/trureturing-source-theories/pull/171
[wu35-32d]: https://github.com/the-omega-institute/trureturing-source-theories/blob/4252488fa33ee1f90f52840b6747deb99696ad17/docs/develop/theory/ContextualSpacetimeQuantum/017_032_REFERENCE_AND_CONTROL.md#32d-指数三下迹态旁观模与二重中间根的精确最小亏量

## 追加锚（本行以下为增补区）

## 36. Four-root thickening at unequal Gibbs odds

Use the occupation order $00,01,10,11$ and the conventions of (35.1)–(35.3). For $1\le r<R<\infty$ set $a_t=(1+t^3)^{-1}$, $b_t=t^3a_t$, $d_t=\operatorname{diag}(a_t,b_t)$, $\gamma_t=9a_t/4$, $D=d_r\otimes d_R$ and $G=D^{1/6}$. On the same physical input $X\ge0$ use $Y=GXG$, $J_r=e\otimes Z$ and $J_R=I\otimes e$, where $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. The convention of §34 is obtained by conjugating both jumps and the input by $W=\operatorname{diag}(1,1,1,-1)$, which commutes with $D$. With $K_J(X)=\{J^\ast J,X\}/2-J^\ast XJ$, the mode generator is $L_t=2a_tK_{J_t}+2b_tK_{J_t^\ast}$. Use ordinary trace, $f(s)=s\log s$ with $f(0)=0$, and $T=\operatorname{Tr}Y^3$. The deficit at exponent $s=3$ and cap $\beta=3\log R$ is

$$
\begin{aligned}
\Delta(Y)&=\sum_{t\in\{r,R\}}E_t(Y)-\alpha H_D(Y),&
E_t(Y)&=\tfrac98\operatorname{Tr}[Y^2 G L_t(X)G],\\
H_D(Y)&=\operatorname{Tr} f(Y^3)-f(T)-\operatorname{Tr}(Y^3\log D),&
\alpha&=\alpha(R),\qquad
\alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\qquad\alpha(1)=\tfrac12 .
\end{aligned}
\tag{36.1}
$$

**Theorem 36.1 (explicit middle cube-gap thickening).** Normalize nonzero $Y$ to ordered roots $(m,y,x,1)$ with $0\le m\le y\le x\le1$. Put $d=x^3-y^3$. For any $B\ge R$ finite and $\delta=\log(R/r)>0$, set

$$
K_B=\frac{3B^3}{2(B+1)(1+B^3)^3},
\qquad \mu=K_B\delta^2(\log r+\delta/4)^2 .
$$

For every complex eigenframe,

$$
\Delta(Y)\ge \mu-d\bigl[9/2+\alpha(R)\log(4\exp(1)/d)\bigr],
\tag{36.2}
$$

with zero cost at $d=0$. If $\delta\ge\delta_0>0$, set $\mu_0=\min\{1,K_B\delta_0^4/16\}$ and $d_0=\mu_0/[2(6+\log(1/\mu_0))]$. Then $d\le d_0$ gives $\Delta(Y)\ge\mu_0/4$. The root gap $x-y\le d_0/3$ suffices. At $m=y=0$ the exact width condition is $x^3\le d_0$, so it includes rank-two openings of rank one. The estimate also includes rank-three states, their faithful openings within the width, and the tied walls $m=y$ and $x=1$.

On the closed spectral cone $2\le r\le4$, $16\le R<\infty$, $x\ge3/4$ and $d\le1/500$, one has $\Delta(Y)>1/1000$ uniformly in $R$, $m$ and the frame. For weighted roots $(hm,hy,hx,h)$ all deficit bounds are multiplied by $h^3$. The zero input has deficit zero.

Proof. In a fixed eigenframe $(v_i)_{i=0}^3$ with roots $z_i$ let $\nu_i^{(t)}=\langle v_i,J_t^\ast J_tv_i\rangle$ and $w_{ik}^{(t)}=|\langle v_i,J_tv_k\rangle|^2$. The row and column sums are $1-\nu_i^{(t)}$ and $\nu_k^{(t)}$. By (35.3), which uses $GJ_tG^{-1}=t^{-1/2}J_t$, the directed target/source cost is $C_t(u,v)=\gamma_t(tu-v)^2(tu+v)$. Expand this cost and the field $(\log a_t)I+3\log(t)J_t^\ast J_t$ to get

$$
\begin{aligned}
\Delta(z)
&=\alpha[f(T)-\textstyle\sum_i f(z_i^3)]
+\sum_{t,i}z_i^3(k_t^0-q_t\nu_i^{(t)})-\sum_tP_t(z),\\
k_t^0&=\gamma_t t^3+\alpha\log a_t,\qquad
q_t=\gamma_t(t^3-1)-3\alpha\log t,\\
P_t(z)&=\sum_{i,k}w_{ik}^{(t)}\gamma_t(t^2z_i^2z_k+t z_i z_k^2).
\end{aligned}
\tag{36.3}
$$

The reciprocal coefficient at $\beta_t=3\log t$ is $(2\beta_t/9)[\coth(\beta_t/6)+\coth(\beta_t/3)]$. Since $u\coth u$ increases, $\alpha\le\alpha(t)\le1/2$. To see that $q_t\ge0$, replace $\alpha$ by $\alpha(t)$ to lower it and clear the positive denominator. The remaining sign is that of $(t^3-1)(t^2+t+1)-(t^2-1)(t^3+1)=t(t-1)(t^2+3t+1)$. Also $k_t^0\le9/4$.

In the upper anchor $z^+=(m,x,x,1)$ lower line $1$ from $x$ to $y$ in the same frame. With $b_+=1+m^3+x^3$, the spectral term drops by $\alpha J_+$, where

$$
J_+=f(b_++x^3)-f(b_++y^3)-f(x^3)+f(y^3)
=\int_{y^3}^{x^3}\log\!\left(\frac{b_++s}{s}\right)\,ds .
$$

The mixed rewards $P_t$ are coordinatewise nondecreasing on nonnegative roots. The exact change in (36.3) therefore gives

$$
\Delta(z)=\Delta(z^+)-\alpha J_+-d\sum_t(k_t^0-q_t\nu_1^{(t)})
+\sum_t[P_t(z^+)-P_t(z)]
\ \ge\ \Delta(z^+)-\alpha J_+-d\sum_t k_t^0 .
\tag{36.4}
$$

The integral is finite at $y=0$. Since $b_++s\le4$, shifting the decreasing majorant $\log(4/s)$ down to the interval from $0$ to $d$ gives $J_+\le d\log(4\exp(1)/d)$. At $y=0$ this loss is of order $x^3\log(1/x)$ as $x\downarrow0$. The favorable sign of the mixed reward in (36.4) avoids a linear root-gap loss even when opening the rank.

Apply (35.10) to $z^+$. It keeps the modewise nonnegative orientation losses and the nonnegative block-table mutual information. Its two upper blocks have roots $(x,1)$ and mass $1+x^3$. In particular $\Delta(z^+)\ge(1+x^3)[g_r(1/x)+g_R(1/x)]$ by (35.11), with the endpoint limits there. To quantify the scalar margin, write $l=\log s$, $\tau=\log t$ and $\psi_t(l)=D_0(l)/l$ for the $t$-dependent $D_0$ from (35.9), extended at zero by $D_0'(0)$. There $D_0''(l)\ge 8p_0\sinh(2l)\ge16p_0l$, and $\psi_t(\tau)=9\alpha(t)$, including $t=1$. Hence

$$
l^2\psi_t'(l)=\int_0^l uD_0''(u)\,du\ \ge\ (16p_0/3)l^3 .
$$

For $1\le s,t\le B$, the derivative of $g_t(\exp l)$ is $\exp(3l)l[\psi_t(l)-\psi_t(\tau)]/(1+\exp(3l))^2$. Its bracket has the sign of $l-\tau$ and absolute value at least $(8p_0/3)|l^2-\tau^2|$. The weight $\exp(3l)/(1+\exp(3l))^2$ is at least $B^3/(1+B^3)^2$. Integrating from the zero $g_t(t)=0$ yields

$$
g_t(s)\ge \frac{2p_0}{3}\frac{B^3}{(1+B^3)^2}
\bigl[(\log s)^2-(\log t)^2\bigr]^2,\qquad
p_0\ge\frac{\gamma_t t^2}{t+1}\ge\frac{9}{4(1+B^3)(B+1)} .
$$

The first bound on $p_0$ follows from $c-3e_0=\gamma_t t$ and $c+3e_0=\gamma_t t^2$ in (35.9). At $s_\ast=\sqrt{rR}$ the absolute squared-log difference for each mode is at least $\delta(\log r+\delta/4)$. For $s\ge s_\ast$, $g_r(s)\ge g_r(s_\ast)$ by monotonicity above $r$, including the limit at infinity. For $1\le s\le s_\ast$, $g_R(s)\ge g_R(s_\ast)$ by monotonicity below $R$. Both functions are nonnegative by (35.8)–(35.9). It follows that $\Delta(z^+)\ge\mu$, proving (36.2).

For the common width, $\mu\ge\mu_0$. With $\ell=\log(1/\mu_0)\ge0$, $\log(1/d_0)=\ell+\log(2(6+\ell))\le6+2\ell$. The cost in (36.2) increases on $0<d\le1$. Since $\log(4\exp(1))<3$ and $\alpha\le1/2$, its value at $d_0$ is at most $d_0(9+\ell)\le3\mu_0/4$. The root-gap condition follows from $x^3-y^3\le3(x-y)$. The argument applies in each chosen frame at ties and at zero roots by continuity. Scaling by $h$ multiplies the energy and entropy by $h^3$, since the $\log(h^3)$ terms in the entropy cancel.

For the cone with no upper cutoff on finite $R$, keep the warm upper block term $(\alpha(r)-\alpha(R))H_r$ in (35.10). Its entropy is bounded below by the Gibbs-aligned entropy, since alignment maximizes the log-Gibbs expectation at fixed roots. The mass is at least $91/64$, the aligned empty fraction is at least $27/91$, and $a_r\le1/9$. Binary relative entropy is at least twice the squared difference of the probabilities, by its second derivative lower bound $4$. Using $\alpha(4)-\alpha(16)=135/(1456\log2)$ and $\log2<7/10$ gives

$$
\Delta(z^+)\ \ge\
(\alpha(4)-\alpha(16))\frac{91}{32}
\left(\frac{27}{91}-\frac19\right)^2
>\frac{9025}{695604}>\frac1{80}.
$$

Also $y^3\ge27/64-1/500>2/5$, so $J_+\le(5/2)d$ on the closed cone, by $\log 10<5/2$ and $b_++s\le4$. The inequality for $J_+$ is strict for $d>0$ and is equality at $d=0$. The logarithm bounds follow by summing the first four terms of $\exp(7/10)$ and the first five of $\exp(5/2)$. Equation (36.4) now gives $\Delta(z)>1/80-(9/2+5/4)/500=1/1000$, also at $d=0$. For instance $x=3/4$, $y=749/1000$ and $0<m<y$ give four distinct positive roots in this cone. $\square$

**Proposition 36.2 (obstruction to exact Gibbs-field-preserving spectral pairing).** At $(r,R)=(1,2)$ take roots $(1/16,1/8,7/8,1)$ on the ordered lines

$$
(v_0,v_1,v_2,v_3)=
\left(\frac{|00\rangle+i|11\rangle}{\sqrt2},\,|01\rangle,\,|10\rangle,\,
\frac{i|00\rangle+|11\rangle}{\sqrt2}\right).
$$

No comparator on two orthogonal reducing planes of the cold jump with the same four roots preserves $\operatorname{Tr}(Y^3\log(I\otimes d_R))$ and has cold energy at most $E_R(Y)$. The physical input $X=G^{-1}YG^{-1}$ is faithful and $\Delta(Y)>46629/229376$.

Proof. The nonzero cold cells are $(0,1),(3,1),(2,0),(2,3)$, each of weight $1/2$. The cold occupied cubed mass is $M=4113/8192$ and (35.3) gives $E_R(Y)=58077/32768$ and $E_r(Y)=27837/32768$ with the signed jumps of (36.1). Preserving the cold field is equivalent to matching $M$ since the spectrum fixes $T$ and $\log R>0$. Each reducing plane has a one-dimensional occupied and a one-dimensional empty subspace, paired isometrically by the jump. A pair $(a,b)$ of indices with $a<b$ contributes occupied mass $z_a^3+(z_b^3-z_a^3)p$ for upper occupation $0\le p\le1$. The pairing $(0,1),(2,3)$ requires mass at least $2745/4096>M$.

For any other pairing $(a,b),(c,j)$ the second upper occupation must be $q=[M-z_a^3-z_c^3-(z_b^3-z_a^3)p]/(z_j^3-z_c^3)$. Put $C_{ik}=(2z_i-z_k)^2(2z_i+z_k)$. Four times the cold energy of the first pair is
$C_{ab}p^2+C_{ba}(1-p)^2+(C_{aa}+C_{bb})p(1-p)$, independently of phase. Add the same polynomial for $(c,j)$ with $q$ and minimize over real $p$ to obtain a lower bound on the physical interval. Substitution gives quadratics with positive leading coefficients. Subtracting the square of the linear coefficient divided by four times the leading coefficient from the constant gives

$$
\begin{array}{c|cc}
\text{pairing}&\text{minimum of four times energy}&\text{excess over }58077/8192\\ \hline
(0,2),(1,3)&20414997/2773784&768325257/2840354816\\
(0,3),(1,2)&10778841/1458176&441135/1458176
\end{array}
$$

Both excesses exceed $1/4$, so every field-matching comparator increases the cold energy by more than $1/16$. For the physical deficit, $D$ has minimum eigenvalue $1/18$, so $H_D(Y)\le T\log18$ with $T=6849/4096$. By $18^2<2^9$ and $\alpha(2)=9/(28\log2)$,
$\Delta(Y)>42957/16384-(81/56)(6849/4096)=46629/229376$. $\square$

### 36.3. Scope and provenance

The cone of Theorem 36.1 is a spectral certificate. The separate pinched-Gibbs benchmark at $(2,16)$ covers all positivity-allowed amplitudes over sufficiently near-Gibbs warm, cold or parity pinches on the cold-Gibbs marginal slice. At the Gibbs density itself the normalized roots are $(1/32,1/16,1/2,1)$ on $(|00\rangle,|10\rangle,|01\rangle,|11\rangle)$. The physical deficit there is zero. The comparison (36.4) drops a strictly positive cold reward difference $\gamma_R[R^2(x^2-y^2)+R(x-y)]$ from the cell $|11\rangle\to|10\rangle$. The resulting lower bound stays negative for sufficiently small faithful coherences between $|01\rangle$ and $|11\rangle$ added to $D$. Along that warm-pinched line the cold marginal stays Gibbs and the warm qubit inequality applied in each cold block gives $\Delta\ge(\alpha(2)-\alpha(16))H_D>0$, since the cold energy is nonnegative and the changed block is non-Gibbs. This exhibits a part of the benchmark outside the certificate.

The unrestricted four-root inequality at general separated finite odds remains open. The obstruction in Proposition 36.2 concerns preserving the cold field with an exact spectral pairing of nonincreasing mode energy. Theorem 36.1 establishes a region of the two-mode CAR case of Eq. (3.54) at exponent $3$ and retains the coefficient of (3.55). Wu's Conjecture 3.14 with its original quantifiers remains open. [Wu v1, (3.54)–(3.55) and Remark 3.15][wu35-deficit]

The transfer and witness are repo-derived from §35 and the author proof dated 1 December 2026. [Theory #180][wu36-pr] The independent Codex audit re-derived the physical identities and scalar margin, and checked the witness with exact two-by-two computations. Its closed-cone endpoint correction is incorporated above. The author SymPy replay checked the scalar derivative, split comparisons, cone constants and pairing energies in exact arithmetic.

- Author proof, $`proof.txt`$, SHA-256 $`dbad92b9b2e4d0379d80c666bd87b0e2c05e4ead208265c116e0b4c6520cff41`$.
- Independent audit, $`audit.txt`$, SHA-256 $`a09bc9fd03af8caa0c0200f00fb1f088f6870d96292b6ce8d7c601f4747879ab`$.
- Exact replay, $`replay.py`$, SHA-256 $`79ab0a59dbe4249808b47b906fd5ab466cbeaf238d2c5b6b585b19d27361a88a`$.

[wu36-pr]: https://github.com/the-omega-institute/trureturing-source-theories/pull/180

## 追加锚（本行以下为增补区）

## 37. Wu cubic inequality on the cold Gibbs marginal slice

In occupation order $00,01,10,11$, write $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$ and $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$. Use the physical jumps $J_2=e\otimes I$ and $J_{16}=Z\otimes e$, with $D=d_2\otimes d_{16}$, $G=D^{1/6}$ and $\alpha=255/(1456\log 2)$. For a trace-one density $\rho$, let $(x_i,v_i)$ be the eigenpairs of $\rho^{1/3}$ and put $E=E_2+E_{16}$, where

$$
E_t(\rho)=\gamma_t\sum_{i,j}(t x_i-x_j)^2(t x_i+x_j)
  |\langle v_i,J_t v_j\rangle|^2,\qquad
\gamma_t=\frac{9}{4(1+t^3)} .
\tag{37.1}
$$

The index $i$ is the target and $j$ the source. All logarithms are natural. Relative entropies use the continuous zero convention and take the second argument on the support of the first.

**Theorem 37.1 (cold Gibbs marginal at odds $(2,16)$).** Let $\rho$ be any complex positive semidefinite trace-one matrix with $\operatorname{Tr}_{\mathrm{warm}}\rho=d_{16}$. Write $P=\operatorname{diag}(A,B)$ for its warm occupation pinching, $C$ for the upper-right block of $\rho$, and $w_0=\operatorname{Tr}A$. Then

$$
E(\rho)-E_{16}(P)
\ \ge\
\alpha\left[D_{\mathrm{rel}}(\rho\Vert P)
+D_{\mathrm{KL}}\!\left((w_0,1-w_0)\middle\Vert(1/9,8/9)\right)\right].
\tag{37.2}
$$

Equality holds exactly at $\rho=D$. In particular, $E(\rho)\ge\alpha D_{\mathrm{rel}}(\rho\Vert D)$ with the same equality case. For a nonzero positive semidefinite physical observable $X$, set $Y=GXG$ and $\rho=Y^3/\operatorname{Tr}Y^3$. When $\rho$ has the stated marginal, Wu v1 Eq. (3.54) holds at exponent $3$ with coefficient $\alpha$ from Eq. (3.55). Its equality cases, including the zero observable, are exactly $X=cI$ with $c\ge0$. The theorem includes both possible nonzero ranks of $C$, all complex entries, every positivity-allowed amplitude, and singular states.

For $A,B>0$ write $C=A^{1/2}TB^{1/2}$, so positivity is equivalent to $\|T\|_{\mathrm{op}}\le1$. Let $K$ have upper-right block $C$, lower-left block $C^*$ and zero diagonal blocks, and let $\rho_s=P+sK$ for $0\le s\le1$. Define $g=[s^2]E(\rho_s)$ and

$$
W=E_2(P)-\alpha D_{\mathrm{KL}}\!\left((w_0,1-w_0)\middle\Vert(1/9,8/9)\right),
\qquad H(s)=D_{\mathrm{rel}}(\rho_s\Vert P).
$$

The proof gives $W+g\ge\alpha H(1)$, with equality only when $T=0$ and $P=D$. For $1/32\le w_0\le 3/7$ it gives the quantitative bounds

$$
\begin{aligned}
 W+g-\alpha H(1)&\ge \frac{\|T\|_F^2}{64\cdot4097},\\
 W+E(\rho_s)-E(P)-\alpha H(s)&\ge (1-s^2)W+\frac{s^2\|T\|_F^2}{64\cdot4097}.
\end{aligned}
\tag{37.3}
$$

**Proof.** Write $a_t=1/(1+t^3)$, $b_t=t^3a_t$ and $\mathcal K_J(X)=\{J^*J,X\}/2-J^*XJ$. In Wu's signed-spin convention the generator of mode $t$ is $2a_t\mathcal K_{J_t}+2b_t\mathcal K_{J_t^*}$. Here $GJ_tG^{-1}=t^{-1/2}J_t$ and the occupation projections commute with $G$. In the cubic energy $(9/8)\operatorname{Tr}(Y^2G\mathcal L_t(X)G)$ the pure terms are $(9/4)\operatorname{Tr}(Y^3[a_tJ_t^*J_t+b_tJ_tJ_t^*])$. The mixed terms are $-(9a_t/4)[t^2\operatorname{Tr}(Y^2J_tYJ_t^*)+t\operatorname{Tr}(YJ_tY^2J_t^*)]$. Entry by entry this gives (37.1) with the roots of $Y^3$. Wu's entropy equals $\operatorname{Tr}(Y^3)D_{\mathrm{rel}}(\rho\Vert D)$ and the energy scales by the same factor. At $\beta=3\log t$, Eq. (3.55) reads $\alpha(t)=3(t^2-1)/[4(t^2+t+1)\log t]$. In particular $\alpha(2)-\alpha(16)=213/(1456\log 2)>0$. [Wu v1, Theorem 3.1 and Eqs. (3.54)–(3.55)][wu37-wu]

### 37.1. Warm comparison and entropy integral

For $P$, the pure warm terms depend only on the two block traces. The two mixed traces $\operatorname{Tr}(A^{2/3}B^{1/3})$ and $\operatorname{Tr}(A^{1/3}B^{2/3})$ are bounded by the corresponding products of powers of those traces. For positive masses this follows by diagonalizing the normalized blocks in their own bases and applying $u^p v^{1-p}\le pu+(1-p)v$ with the squared overlaps as weights. Equality requires equal normalized eigenvalues on every pair with nonzero overlap. Each eigenvector therefore belongs to the matching eigenspace of the other block, including at zero eigenvalues. If a mass vanishes, the mixed terms vanish. Consequently

$$
E_2(P)\ge e(w_0)
=\tfrac14\big(2w_0^{1/3}-(1-w_0)^{1/3}\big)^2
            \big(2w_0^{1/3}+(1-w_0)^{1/3}\big).
$$

Wu's warm qubit inequality gives $W\ge(\alpha(2)-\alpha)D_{\mathrm{KL}}((w_0,1-w_0)\Vert(1/9,8/9))$. If $W=0$, then $w_0=1/9$ and the normalized blocks are equal. Since $A+B=d_{16}$, this is exactly $P=D$.

Take $P>0$. For $z>0$ put $A_z=A(A+zI)^{-1}$, $B_z=B(B+zI)^{-1}$ and $M_z=A_z^{1/2}TB_zT^*A_z^{1/2}$. The Schur complement gives

$$
\frac{\det(\rho_s+zI)}{\det(P+zI)}=\det(I-s^2M_z),\qquad
H(s)=-\int_0^\infty \log\det(I-s^2 M_z)\,dz .
\tag{37.4}
$$

Indeed $\operatorname{Tr}K\log P=0$. In $x\log x=\int_0^\infty[x/(1+z)-x/(x+z)]\,dz$ the equal-mass terms cancel, leaving the integral of $z$ times the derivative of the log determinant ratio. The log is $O(z^{-2})$ at infinity and $O(1+|\log z|)$ at zero, also for singular $\rho_s$. Integration by parts gives (37.4). Congruence by $\operatorname{diag}(A^{-1/2},B^{-1/2})$ shows that at $s=1$ the nullity of $\rho_1$ is the number of unit singular values of $T$.

Let $a_i,b_j$ be eigenvalues of $A,B$ in their separate eigenbases, and let $f(x)=-\log(1-x)$. For a scalar pair $(a,b)$ with unit saturated coherence, the endpoint spectrum is $(a+b,0)$. Thus the scalar integral of $f(ab/[(a+z)(b+z)])$ is

$$
S(a,b)=(a+b)\log(a+b)-a\log a-b\log b .
\tag{37.5}
$$

The calculation requires equal masses for the two arguments of the relative entropy and works for any scalar pair, with the zero conventions by continuity.

For rank one write $T=\sigma uv^*$ with unit $u,v$ and $0<\sigma\le1$. The determinant in (37.4) is $1-s^2\sigma^2\langle u,A_z u\rangle\langle v,B_z v\rangle$. Jensen's inequality with the weights $|u_i|^2|v_j|^2$ and $f(\sigma^2 x)\le \sigma^2 f(x)$ give the endpoint integral bound with coefficients $\sigma^2|u_i|^2|v_j|^2=|T_{ij}|^2$.

For a general contraction, dilate $T$ to the upper-left block of a unitary $U$ by replacing each singular value $\sigma$ with the rotation having diagonal $\sigma$ and off-diagonals $\sqrt{1-\sigma^2}$ and $-\sqrt{1-\sigma^2}$, then using the left and right singular bases. Set $A'=\operatorname{diag}(A_z,0)$ and $B'=U\operatorname{diag}(B_z,0)U^*$. Their product in the form $(A')^{1/2}B'(A')^{1/2}$ equals $\operatorname{diag}(M_z,0)$. Trace Araki–Lieb–Thirring at every integer power $n\ge1$ gives

$$
\operatorname{Tr} M_z^n\le\operatorname{Tr}[(A')^n(B')^n]
=\sum_{i,j}|T_{ij}|^2
\left[\frac{a_i b_j}{(a_i+z)(b_j+z)}\right]^n .
$$

Multiply by $s^{2n}/n$, sum the positive series, and integrate by monotone convergence. Since $s^{2n}\le s^2$ and (37.5) is finite, this yields

$$
H(s)\le s^2\sum_{i,j}|T_{ij}|^2 S(a_i,b_j),\qquad 0\le s\le1 .
\tag{37.6}
$$

### 37.2. Quadratic energy growth

The pure energy terms are constant along $\rho_s$ because their projections are warm block diagonal. Each mixed trace is the Hilbert–Schmidt form at $J_t$ of $L_{\rho_s}^{p}R_{\rho_s}^{1-p}$, with $p=1/3$ or $2/3$ and $L,R$ left and right multiplication. The scalar kernel $xy/(x+\lambda y)$ with measure $\sin(\pi p)\lambda^{p-1}d\lambda/\pi$ integrates to $x^p y^{1-p}$. Put $U_s=R_{\rho_s}$, $F_s=U_s+L_{\rho_s}/\lambda$ and $z=F_0^{-1}U_0J_t$. Then the kernel is $U_s-U_s F_s^{-1}U_s$. Writing $U_s J_t=F_s z+s a$ makes its form at $J_t$ affine in $s$ minus $s^2\langle a,F_s^{-1}a\rangle$.

Conjugation by $Z\otimes I$ sends $s$ to $-s$ and each jump to itself or its negative. Averaging the two resolvents expresses the overlap loss as $s^2$ times the integral of $\langle b,(I-s^2V^2)^{-1}b\rangle$, where $b=F_0^{-1/2}a$ and $V=F_0^{-1/2}F'_0F_0^{-1/2}$. Both endpoints are positive semidefinite, so $-I\le V\le I$. Evaluating at any fixed $0<s_0<1$ proves integrability of $\|b\|^2$ because the mixed traces are finite and the resolvent dominates $I$. For $|s|\le s_0$, the integrand is bounded by $\|b\|^2/(1-s_0^2)$, so its integral at zero is the quadratic coefficient. The domination by $I$ and continuity of the powers in (37.1) give

$$
E(\rho_s)-E(P)\ge s^2g,\qquad g\ge0,\qquad 0\le s\le1 .
\tag{37.7}
$$

### 37.3. The signed matrix envelope

Use scaled mass $m=4097$ for the matrix computation and the charts below, so $A+B=\operatorname{diag}(1,4096)$. The contraction $T$ is unchanged and $W,g,H,S$ scale linearly. A simultaneous cold diagonal phase makes $A_{01}=o\ge0$ and $B_{01}=-o$. It changes the cold jump by a scalar phase and preserves the warm jump. Write

$$
A=\begin{pmatrix}k&o\\o&4096p\end{pmatrix},
\qquad B=\begin{pmatrix}1-k&-o\\-o&4096(1-p)\end{pmatrix}.
$$

The second diagonal entry exceeds the first in both blocks on the charts used below. Use the real eigenbasis of $A$ with columns $(c,-u),(u,c)$ and that of $B$ with columns $(d,v),(-v,d)$, in increasing eigenvalue order and with nonnegative rotation parameters. The cold jump has diagonal blocks $J_A,J_B$. The warm jump has only the upper-right block $(J_2)_{A,B}$.

$$
J_A=\begin{pmatrix}-cu&c^2\\-u^2&cu\end{pmatrix},
\qquad J_B=\begin{pmatrix}-dv&-d^2\\v^2&dv\end{pmatrix},
\qquad (J_2)_{A,B}=\begin{pmatrix}cd-uv&-ud-cv\\ud+cv&cd-uv\end{pmatrix}.
\tag{37.8}
$$

The entries of $T$ in these bases remain arbitrary complex numbers. Number the four vertices $0,1,2,3$ in block order. For $F=\operatorname{diag}(x_i)=P^{1/3}$, write $\rho_s^{1/3}=F+sL+s^2Q+O(s^3)$ and $\rho_s^{2/3}=F^2+sN_1+s^2N+O(s^3)$ at faithful $P$. With $D_{vw}=x_v^2+x_vx_w+x_w^2$, cubing and squaring give

$$
\begin{aligned}
 L_{vw}&=K_{vw}/D_{vw}, & (N_1)_{vw}&=(x_v+x_w)L_{vw},\\
 Q_{vw}&=-\sum_z(x_v+x_z+x_w)L_{vz}L_{zw}/D_{vw},\\
 N_{vw}&=-\sum_z[x_vx_w+(x_v+x_w)x_z]L_{vz}L_{zw}/D_{vw}.
\end{aligned}
\tag{37.9}
$$

Define the real symmetric matrices

$$
F_N=\sum_t\gamma_t(t^2J_tFJ_t^*+tJ_t^*FJ_t),\qquad
F_Q=\sum_t\gamma_t(tJ_tF^2J_t^*+t^2J_t^*F^2J_t).
$$

The mixed traces give

$$
g=-\operatorname{Tr}(NF_N)-\operatorname{Tr}(QF_Q)
-\gamma_{16}\big[256\operatorname{Tr}(N_1 J_{16} L J_{16}^*)
                 +16\operatorname{Tr}(L J_{16} N_1 J_{16}^*)\big].
\tag{37.10}
$$

The corresponding warm cross terms vanish because $J_2$ has only its upper-right block and $L,N_1$ are block off-diagonal. Order the coordinates of $T$ by edges $(0,2),(0,3),(1,2),(1,3)$. For $e=(i,j)$ let $\ell_e=(x_i x_j)^{3/2}/D_{ij}$ and $\eta_e=(x_i+x_j)\ell_e$. Thus $L_{ij}=\ell_e T_{ij}$ and $(N_1)_{ij}=\eta_e T_{ij}$. The first two traces of (37.10) contribute to the diagonal at edge $e$

$$
q_i(F_Q)_{ii}+q_j(F_Q)_{jj}+n_i(F_N)_{ii}+n_j(F_N)_{jj},
\quad q_i=\frac{x_i x_j^3(2x_i+x_j)}{3D_{ij}^2},\quad
n_i=\frac{x_i^2x_j^3(x_i+2x_j)}{3D_{ij}^2},
$$

where $q_j,n_j$ exchange $i,j$. Distinct edges $e,f$ sharing a vertex $z$ with other vertices $v,w$ have entry

$$
\frac{\ell_e\ell_f}{D_{vw}}
\left[(x_v+x_w+x_z)(F_Q)_{vw}
+[x_vx_w+(x_v+x_w)x_z](F_N)_{vw}\right].
$$

Disjoint edges have zero entry from these traces. A shared $A$ vertex gives the product $\overline{T_e}T_f$ and its conjugate, while a shared $B$ vertex interchanges the conjugation. For any edges $e=(i,j), f=(k,l)$, including $e=f$, the last two traces contribute

$$
-\gamma_{16}\left[
 J_{ik}J_{jl}(256\eta_e\ell_f+16\ell_e\eta_f)
 +J_{ki}J_{lj}(256\ell_e\eta_f+16\eta_e\ell_f)\right],
\quad J=J_{16}.
\tag{37.11}
$$

Indeed the two opposite block traces in $\operatorname{Tr}(N_1JLJ^*)$ sum to $2\sum_{e,f}\eta_e\ell_f J_{ik}J_{jl}\operatorname{Re}(\overline{T_e}T_f)$. Symmetrizing gives the two terms with factor $256$ and exchanging $\ell,\eta$ gives those with factor $16$. Thus (37.9)–(37.11) specify the entire matrix of $g$ as a Hermitian form on $\mathbb C^4$.

Let $M$ be this matrix minus $\alpha S(a_i,b_j)$ at the diagonal edge $(i,j)$. The warm mixing weights are $1-\theta$ on the two diagonal cells of $(J_2)_{A,B}$ and $\theta=(ud+cv)^2$ on its off-diagonal cells. A warm cell of roots $x,y$ has energy $(2x-y)^2(2x+y)/4$. With $\omega=\operatorname{Tr}A$ in scaled units, subtract

$$
\alpha\left[\omega\log\frac{9\omega}{m}+(m-\omega)\log\frac{9(m-\omega)}{8m}\right]
$$

from the weighted warm energy to obtain $W$.

### 37.4. Occupation tails and closed charts

In trace-one units let an isometry copy the warm occupation into a two-level register. Its joint output has the entropy of $\rho_s$ and its marginals have the entropies of $P$ and the binary occupation. Araki–Lieb gives $H(s)\le h_{\mathrm{bin}}(w_0)$. Adding the binary Gibbs relative entropy cancels the binary entropy, so $W-\alpha H(s)\ge f_0(w_0)$ with

$$
f_0(w_0)=e(w_0)-\alpha\log(9/8)-c_0w_0,\qquad c_0=765/1456.
$$

The pure terms of $e$ are affine, and the mixed terms are negative multiples of concave weighted geometric means. Thus $e$ is convex with minimum zero at $1/9$. On $w_0\le1/32$, $f_0(w_0)\ge f_0(1/32)>0$. On $w_0\ge3/7$, the secant from $1/9$ to $3/7$ has slope greater than $c_0$, and $f_0(w_0)\ge f_0(3/7)>0$. The replay verifies both signs and the secant inequality. Independently, $\log2>56/81$ from its first two atanh terms gives $\alpha<51/200$, and $c_0<53/100$, $\log(9/8)<1/8$. Cubing rational endpoints gives $31/100<(1/32)^{1/3}<63/200$, $(31/32)^{1/3}>49/50$, $(3/7)^{1/3}>3/4$ and $41/50<(4/7)^{1/3}<83/100$. These imply $e(1/32)>49/1000$ and $e(3/7)>130181/500000>26/100$, giving $f_0(1/32)>9/16000$, $f_0(3/7)>11/11200$ and $e(3/7)>c_0(3/7-1/9)$.

Return to scaled mass $m$ for the middle range. Since $0\le k\le1$, the inequalities $1+4096(31/1000)<m/32$ and $4096(43/100)>3m/7$ put $p$ in $[31/1000,43/100]$. The second diagonal entry exceeds the first in both blocks. Positivity requires $o^2\le\min\{4096kp,4096(1-k)(1-p)\}$. For $z,h\in[0,1]$ the two closed charts are

$$
\begin{array}{c|c|c|c}
 & k & a & \text{inactive determinant minus active determinant}\\ \hline
 1 &(1-p)z &4096kp &4096(1-p)(1-z)\\
 2 &1-p+pz &4096(1-k)(1-p) &4096pz
\end{array}
\qquad o^2=a(1-h^3).
\tag{37.12}
$$

The active determinant is $ah^3$ and belongs to $A$ in chart 1 and $B$ in chart 2. The difference of the pre-coherence determinants is $4096(k+p-1)$, giving the two branches and the inactive determinant in the table. For $a>0$ recover $h=(1-o^2/a)^{1/3}$. At $a=0$ positivity forces $o=0$ and any $h$ works. These charts are surjective on the required scaled blocks in the phase gauge, including their common boundary and all determinant-zero faces.

### 37.5. Integer interval verification

The finite certificate proves, on each box, that $M+W D_0\ge I/64$, where $D_0$ is a convex combination of row masks or of column masks. A row mask is diagonal with ones on the two coordinates in that row and zeros elsewhere, and the corresponding column mask uses a column. In edge order the eight masks tested, before division by four, are

$$
(3,3,1,1),\ (0,4,0,4),\ (4,4,0,0),\ (0,0,4,4),\
(4,0,4,0),\ (2,2,2,2),\ (3,1,3,1),\ (1,3,1,3).
$$

For every complex contraction $T$, both $TT^*\le I$ and $T^*T\le I$ give squared row and column norms at most one. Thus $\operatorname{vec}(T)^*D_0\operatorname{vec}(T)\le1$. At rank one, $\|T\|_F^2=\|T\|_{\mathrm{op}}^2=\sigma^2\le1$, so the identity mask would also be valid there. The eight masks apply at every rank. Since $W\ge0$, the verified matrix bound yields

$$
W+g-\alpha\sum_{i,j}|T_{ij}|^2S(a_i,b_j)\ge\|T\|_F^2/64
\tag{37.13}
$$

in scaled units.

The companion C++17 replay evaluates (37.8)–(37.12) on closed intervals with denominator $2^{37}$. Integer addition, multiplication and division enclose with outward floor or ceiling, using the numerator signs for division by a positive interval. Squaring treats a zero crossing explicitly. Widened products use signed 128-bit integers, with checked narrowing. Integer bisection compares $k^n$ to the input endpoint times $2^{37(n-1)}$ for $n=2,3$, and adds one unit at the upper root when the threshold is inexact. The upper trials are $16384\cdot 2^{37}$ for square roots and $32\cdot 2^{37}$ for cube roots, with cube inputs at most $4097$. The largest trial cube is $2^{126}$.

To enclose $\log x$, powers of two reduce each positive endpoint to an interval in $[1,2]$. With $y=(x-1)/(x+1)$, evaluate the first $13$ terms of $2\sum_{j\ge0}y^{2j+1}/(2j+1)$ and add the interval from zero to an upper bound on $2y^{27}/[27(1-y^2)]$. Monotonicity gives enclosures on input intervals. For diagonal entries $u_0,v_0$ with $v_0>u_0$, set $\delta=\sqrt{(v_0-u_0)^2+4o^2}$. The upper eigenvalue is $(u_0+v_0+\delta)/2$, the lower eigenvalue is the determinant divided by the upper one, and the nonnegative rotation tangent is $2o/(\delta+v_0-u_0)$. Its sine and cosine give (37.8).

In the one-edge expressions let $m_e=\max(x_i,x_j)$, $x_i=m_e a_0$, $x_j=m_e b_0$. At positive $m_e$ one ratio is one and both lie in $[0,1]$, hence $d_0=a_0^2+a_0b_0+b_0^2\ge1$. Use

$$
\ell_e=m_e a_0b_0\sqrt{a_0b_0}/d_0,\quad
q_i=\frac{m_e a_0 b_0^3(2a_0+b_0)}{3d_0^2},\quad
n_i=\frac{m_e^2a_0^2 b_0^3(a_0+2b_0)}{3d_0^2}
$$

and the exchanged expressions. If the interval for $m_e$ touches zero, use $[0,1]$ for both ratios and intersect the interval for $d_0$ with $[1,\infty)$. The factors of $m_e$ extend the quantities at zero. Shared-vertex denominators contain the strictly positive upper root of a block.

For each edge, monotonicity of $S$, with derivative $\log(1+b/a)$ in the first argument and the exchanged derivative in the second, lets the right eigenvalue endpoints supply an upper bound $U_e$ for $S$. The surrogate matrix using $U_e$ in place of $S$ is below $M$ in the positive semidefinite order. The maximum of the binary relative entropy on the weight interval is bounded using its two endpoints by convexity. The resulting lower bound $W_{\mathrm{low}}$ can be clipped at zero. For each mask the intervals enclose the surrogate matrix plus $W_{\mathrm{low}}D_0-I/64$. Strictly positive lower endpoints of all four pivots in the interval Schur complements, in order $(3,2,0,1)$, certify positive definiteness for every point of the box. Since $D_0$ is positive semidefinite, this implies the claimed bound for $M+W D_0$.

The initial $p$ interval rounds $31/1000$ down and $43/100$ up on the dyadic grid, and the other two coordinates start at $[0,1]$. A box is accepted only when one mask passes all pivots. Otherwise split the axis of largest width weighted by $(4,1,1)$ in $(p,z,h)$ order, breaking ties by first axis, at the integer midpoint rounded down. Both closed children are mandatory. The replay rejects unresolved depth $54$. Thus a successful finite recursion proves coverage by induction from the leaves on each chart. The final leaf counts record that execution.

Run the companion verifier with a C++17 compiler supporting signed 128-bit integers and with assertions enabled. The command used for the independent replay is equivalent to the following, with the SDK path supplied explicitly on the audit host. [Complete replay source][wu37-replay]

```sh
clang++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined \
  -fno-sanitize-recover=undefined replay.cpp -o replay-bin
./replay-bin
```

```text
occupation tail inequalities verified
chart 1: 6176 positive boxes, maximum depth 22
chart 2: 7736 positive boxes, maximum depth 23
```

Only the unresolved-box diagnostic uses floating point. The 13,912 accepted boxes establish (37.13) with the absolute matrix margin $1/64$ in scaled units.

### 37.6. Singular states, equality and physical deficit

Combining (37.6), (37.7) and (37.13) and dividing the scaled margin by $4097$ gives (37.3). The two occupation tails give strictness there because $W-\alpha H(s)>0$ and $g\ge0$. At $T=0$, equality is decided by $W$, whose only zero is $P=D$.

For singular $P$ use $\rho_\epsilon=(1-\epsilon)\rho+\epsilon D$. Its pinched blocks are faithful and it fixes the cold marginal. The support of $P$ contains the support of $\rho$ because $2P\ge\rho$. The identity $H(1)=S_{\mathrm{vN}}(P)-S_{\mathrm{vN}}(\rho)$ is continuous through this boundary and the energy is continuous by its trace expression. For interior middle occupations use $\|C_\epsilon\|_F\le\sqrt{\|A_\epsilon\|_{\mathrm{op}}\|B_\epsilon\|_{\mathrm{op}}}\|T_\epsilon\|_F\le\|T_\epsilon\|_F/2$ in trace-one units. The lower bound $4\|C\|_F^2/(64\cdot4097)$ therefore passes to the limit. The closed tails cover the thresholds using continuity of the energy comparison $E(ho_s)\ge E(P)$ and their scalar bounds. If $C=0$, the comparison reduces to $W$. This proves (37.2) with its claimed equality case at all ranks.

The entropy against $D$ splits into $H(1)$, the binary relative entropy against the warm Gibbs weights, and $\sum_{i:w_i>0} w_i D_{\mathrm{rel}}(A_i/w_i\Vert d_{16})$, with $(A_0,A_1)=(A,B)$ and $w_i=\operatorname{Tr}A_i$. The sign inside the second cold block cancels in $E_{16}(P)$. Hence the full deficit equals the surplus in (37.2) plus

$$
\sum_{i:w_i>0} w_i\left[E_{16}(A_i/w_i;e)-\alpha D_{\mathrm{rel}}(A_i/w_i\Vert d_{16})\right].
$$

Each bracket is nonnegative by Wu's qubit theorem at exponent $3$, extended to singular qubit states by continuity. At $D$ every term vanishes. For nonzero $X$ the condition $\rho=D$ is equivalent to $GXG=cD^{1/3}$ for $c>0$, which gives $X=cI$. At $X=0$ both sides of the physical inequality vanish by homogeneity. $\square$

### 37.7. Scope and provenance

This theorem fixes both odds and the full cold marginal. The unrestricted unequal-odds two-mode inequality and Wu's Conjecture 3.14 remain open. Section 36 instead gives a spectral region for varying odds, including states off this slice. Its jumps are carried into the present convention by conjugation with $\operatorname{diag}(1,1,1,-1)$. That conjugation fixes $D$ and transports the marginal condition on warm blocks from $A+B=d_{16}$ to $A+ZBZ=d_{16}$. At Gibbs the cold cell $|11\rangle\to|10\rangle$ alone contributes $70\gamma_{16}$ to the mixed reward dropped in (36.4), so that transfer lower bound is strictly negative there. The same strict difference persists for sufficiently small faithful warm coherences between $|01\rangle$ and $|11\rangle$ added to $D$. These states preserve the cold Gibbs marginal and (37.2) is strict on them. [Theory #182][wu37-pr36] · [Wu v1, Remark 3.15][wu37-wu]

Wu v1 supplies the single-mode inequality, coefficient and physical signed-spin normalization. The fixed-marginal extension is adapted from the original proof of 2 December 2026 and is derived here from the warm-pinch comparison, the endpoint determinant envelope and the signed energy matrix. The independent audit re-derived those steps, proved the two rational tail bounds, checked the interval coverage argument, and ran the replay with assertions and undefined-behavior checks enabled. Its corrections for general rank-one contractions are incorporated in §§37.1 and 37.5.

- Author proof SHA-256 b334c0d6d1b1a075c1c6dee6ad3a162afe9846780fe46ed12a9a0dfff4c1df9c.
- Author result SHA-256 912680f0fbf74df8a04df6d87db69044ed63abe66f24df18fcbfee0508e62a0e.
- Independent audit SHA-256 7d49156ee952a3461493f69ad494169d3f18b7454622424ac6fbf04f0d382f08.
- Independent audit result SHA-256 f8efde4593a15f2c96146a171e9ee20b9a8c5a3312dd2c122701d3b738a9d725.
- Replay SHA-256 a2e40d844a0d3d707e0b45561c573e0566bbaf6109328aba1cfabccea8c4a5e7. [Replay][wu37-replay]

[wu37-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu37-pr36]: https://github.com/the-omega-institute/trureturing-source-theories/pull/182
[wu37-replay]: ../../wu-cold-gibbs-marginal-20261202/replay.cpp

## 追加锚（本行以下为增补区）


## 38. Uniform cold-marginal neighborhood for Wu’s cubic CAR inequality

We extend the fixed cold Gibbs marginal theorem of [Theory #187][wu38-pr37] using its all-contraction certificate. We use the warm-first signed convention of §37, occupation order $00,01,10,11$, $e=|0\rangle\langle1|$, and $Z=\operatorname{diag}(1,-1)$. For cube-root odds $1<r<R$ put

$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad D=d_r\otimes d_R,\qquad G=D^{1/6},\qquad J_r=e\otimes I,\qquad J_R=Z\otimes e.
$$

Write $\rho$ for a complex density on $\mathbb C^4$ with warm blocks $A,C;C^\ast,B$. Its warm pinch is $P=\operatorname{diag}(A,B)$, its cold marginal is $\tau=A+B$, and its empty warm probability is $w=\operatorname{Tr}A$. Use $\phi(S)=\operatorname{Tr}S\log S$, $k_r(w)=D_{\mathrm{KL}}((w,1-w)\Vert\operatorname{diag}d_r)$, and the continuous zero convention. All logarithms are natural and $\|\cdot\|_F$ is the unnormalized Frobenius norm.

**Theorem 38.1 (Uniform cold-marginal neighborhood).** Set $\varepsilon=2^{-720}$. For every complex density $\rho$ such that

$$
|r-2|\le\varepsilon,\qquad |R-16|\le\varepsilon,\qquad \|\tau-d_{16}\|_{\mathrm{op}}\le\varepsilon, \tag{38.3}
$$

one has

$$
F_{r,R}(\rho):=E_r(\rho)+E_R(\rho)-E_R(P)-\alpha(R)[\phi(\rho)-\phi(P)+k_r(w)]
\ \ge\ 2^{-37}\|\rho-d_r\otimes\tau\|_F^2. \tag{38.4}
$$

Here $E_t$ is the directed mode energy (38.2) below, with $\gamma_t=9/[4(1+t^3)]$ and $\alpha(t)=3(t^2-1)/[4(t^2+t+1)\log t]$. The zero set of $F_{r,R}$ is exactly the moving product $\rho=d_r\otimes\tau$. The full deficit $\Delta_{r,R}(\rho)=E_r(\rho)+E_R(\rho)-\alpha(R)D_{\mathrm{rel}}(\rho\Vert D)$ is nonnegative and vanishes exactly at $D$. In observable coordinates $Y=GXG$, $\rho=Y^3/\operatorname{Tr}Y^3$ for nonzero $X\ge0$, the physical Wu v1 deficit at exponent $3$ and cap $3\log R$ is $(\operatorname{Tr}Y^3)\Delta_{r,R}(\rho)$. Its equality set is $X=cI$, $c\ge0$, including zero by direct evaluation. Condition (38.3) also follows if $|r-2|$, $|R-16|$ and $\|\tau-d_R\|_{\mathrm{op}}$ are each at most $\varepsilon/4$. The comparison holds at all Gibbs distances, all warm occupations, every positivity-allowed complex coherence, and every rank within the marginal domain.

**Proof.** The directed energy gives the physical normalization. We first bound the comparison on the benchmark slice, then use fixed-marginal curvature near the moving product and a uniform transfer estimate at greater distances.

### 38.1. Physical normalization

For $S\ge0$ with root eigenvalues $x_i$ and orthonormal root eigenvectors $v_i$,

$$
E_t(S)=\gamma_t\sum_{i,j}(t x_i-x_j)^2(t x_i+x_j)|\langle v_i,J_t v_j\rangle|^2. \tag{38.2}
$$

Set $K_J(X)=\{J^\ast J,X\}/2-J^\ast XJ$. Wu's positive generator on this mode is $L_t=2(K_{J_t}+t^3K_{J_t^\ast})/(1+t^3)$. The sandwich satisfies $GJ_tG^{-1}=t^{-1/2}J_t$. The two jump projections commute with $G$ and sum to $I$. Expanding $(9/8)\operatorname{Tr}(Y^2GL_t(X)G)$ gives the pure terms $\gamma_t\operatorname{Tr}[Y^3(t^3J_tJ_t^\ast+J_t^\ast J_t)]$ and mixed coefficients $-\gamma_t t^2,-\gamma_t t$. After division by $\operatorname{Tr}Y^3$, the energy is

$$
E_t(S)=\gamma_t\big[\operatorname{Tr}S(t^3J_tJ_t^\ast+J_t^\ast J_t)-t^2\operatorname{Tr}(S^{2/3}J_tS^{1/3}J_t^\ast)-t\operatorname{Tr}(S^{1/3}J_tS^{2/3}J_t^\ast)\big]. \tag{38.5}
$$

The polynomial identity $t^3x^3+y^3-t^2x^2y-txy^2=(tx-y)^2(tx+y)$ gives (38.2). The physical entropy is $\operatorname{Tr}Y^3$ times $D_{\mathrm{rel}}(\rho\Vert D)$, and substituting exponent $3$ and cap $3\log t$ into (3.55) gives $\alpha(t)$. In (38.5) the cold jump retains the relative minus sign for complex warm coherences. The inverse sandwich $X=G^{-1}\rho^{1/3}G^{-1}$ realizes every density at unit cubic mass and preserves its rank. [Wu v1, Theorem 3.1 and Remark 3.15][wu38-wu]

### 38.2. A quadratic bound on the benchmark slice

Let $\tau_0=d_{16}$, $D_0=d_2\otimes\tau_0$, and $m=1/(64\cdot4097)$. For $\tau=\tau_0$, faithful $A,B$ and $1/32\le w\le3/7$, write $C=A^{1/2}TB^{1/2}$ with $\|T\|_{\mathrm{op}}\le1$, let $u=\operatorname{vec}(T)$ in the block eigenbases, and put $W=E_2(P)-\alpha(16)k_2(w)$. The signed quadratic energy increase along $P+s(\rho-P)$ minus the entropy envelope has Hermitian matrix $M$. Equations (37.3), (37.6), (37.7) and the mask certificate in §37.5 give

$$
F_{2,16}(\rho)\ge W+u^\ast M u,\qquad M+W D_{\mathrm{mask}}\succeq m I. \tag{38.6}
$$

The mask is a convex combination of row masks or column masks, with quadratic form at $u$ at most $\|T\|_{\mathrm{op}}^2$. The absolute interval matrix margin is $1/64$ at mass $4097$. On the two closed occupation tails §37 gives $F_{2,16}>9/16000$ for $w\le1/32$ and $F_{2,16}>11/11200$ for $w\ge3/7$, including singular states.

For general $r<R$ and block-diagonal $P$, the warm mixed traces in (38.5) are $\operatorname{Tr}(A^pB^{1-p})$ for $p=1/3,2/3$. For $0<w<1$, apply scalar weighted Young to the eigenvalues of $A/w$ and $B/(1-w)$, weighted by squared eigenvector overlaps. The traces are at most $w^p(1-w)^{1-p}$, so $E_r(P)$ is at least the binary diagonal qubit energy. The endpoints follow by continuity. Wu's Theorem 3.1 gives

$$
W_{r,R}(P):=E_r(P)-\alpha(R)k_r(w)\ge(\alpha(r)-\alpha(R))k_r(w)\ge0. \tag{38.7}
$$

Indeed $1/\alpha(t)=(2\beta/9)[\coth(\beta/6)+\coth(\beta/3)]$ at $\beta=3\log t$, strictly increasing by the monotonicity of $x\coth x$ on $x>0$.

For benchmark middle occupations put $V=A/w-B/(1-w)$. If $x,y$ are normalized block eigenvalues and $a=x^{1/3}$, $b=y^{1/3}$, the $p=2/3$ Young gap is

$$
2x/3+y/3-x^{2/3}y^{1/3}=(a-b)^2(2a+b)/3\ge (x-y)^2/27.
$$

For a nonzero pair use $2a+b\ge\max(a,b)$ and $a^2+ab+b^2\le3\max(a,b)^2$ with $\max(a,b)\le1$. At zero the gap vanishes. Summing the squared differences with the overlaps gives $\|V\|_F^2$. Its gap coefficient before division by $27$ is $\gamma_2\,2^2 w^{2/3}(1-w)^{1/3}\ge1/32$. Also $\alpha(2)-\alpha(16)=213/(1456\log 2)>1/8$ and $k_2(w)\ge2(w-1/9)^2$ by the binary entropy curvature. Thus

$$
W\ge \|V\|_F^2/864+(w-1/9)^2/4\ge \|P-D_0\|_F^2/3456. \tag{38.8}
$$

Use $A-w\tau_0=w(1-w)V$, $B=\tau_0-A$ and $\|\tau_0\|_F\le1$ for the last inequality. The pure terms of $E_2(P)$ are bounded by $9/4$ and its mixed terms subtract nonnegative traces, so $W\le3$.

With $b=\|T\|_{\mathrm{op}}^2$, (38.6) gives $F_{2,16}\ge(1-b)W+m\|T\|_F^2$. Since $\|T\|_F^2\ge b$, this is at least $\min(W,m)\ge mW/3$. Independently it is at least $m\|T\|_F^2\ge4m\|C\|_F^2$, using $\|A\|_{\mathrm{op}}\|B\|_{\mathrm{op}}\le w(1-w)\le1/4$. Average the two bounds. Since $m>2^{-19}$, $6\cdot3456<2^{15}$ and $\|\rho-D_0\|_F^2=\|P-D_0\|_F^2+2\|C\|_F^2$, we obtain

$$
F_{2,16}(\rho)\ge2^{-34}\|\rho-D_0\|_F^2\qquad (\tau=\tau_0). \tag{38.9}
$$

For a singular pinch at an interior middle occupation take the limit from $(1-v)\rho+vD_0$ as $v\downarrow0$. These states preserve the cold marginal and eventually stay in the middle interval. Formula (38.5) and $\phi$ are continuous at zero eigenvalues. The two closed tails cover the remaining occupations since the squared Frobenius distance between densities is at most $2$.

### 38.3. Physical curvature on fixed-marginal directions

Let $\eta=2^{-93}$. On the real density and odds neighborhood given by $\max(\|\rho-D_0\|_{\mathrm{op}},|r-2|,|R-16|)\le\eta$, every Hermitian $K$ with $\operatorname{Tr}_{\mathrm{warm}}K=0$ satisfies

$$
D_\rho^2 F_{r,R}(\rho)[K,K]\ge 2^{-18}\|K\|_F^2. \tag{38.11}
$$

At $(D_0,2,16)$ the bound is $2^{-17}\|K\|_F^2$. At a moving product $\rho_\ast=d_r\otimes\tau$ in this neighborhood the homogeneous physical comparison, on unit-cubic-mass observable tangents whose normalized density derivative fixes the cold marginal, has Hessian at least $2^{-52}\|V\|_F^2$.

At $D_0$, conjugation by $Z\otimes I$ fixes the diagonal warm tangent $K_d$ and negates its off-diagonal part $K_o$. This conjugation changes the sign of $J_r$ and fixes $J_R$, so the mixed Hessian is zero. On the diagonal line (38.8) gives quadratic coefficient at least $\|K_d\|_F^2/3456$. On the off-diagonal line $P=D_0$ and $W=0$, so (38.6) gives at least $4m\|C_K\|_F^2=2m\|K_o\|_F^2$ with $C_K$ the upper-right warm block of $K$. The lines are faithful near the origin and the first derivatives vanish at this fiber minimum. Doubling the coefficients gives
$
D_\rho^2 F_{2,16}(D_0)[K,K]\ge2^{-17}\|K\|_F^2. \tag{38.10}
$

Complexify $\operatorname{Tr}\rho=1$ and $r,R$ with directional norm $\max(\|V\|_{\mathrm{op}},|h|,|k|)$. On $\|\rho-D_0\|_{\mathrm{op}}\le2^{-18}$ and $|r-2|,|R-16|\le1/4$, the Hermitian real parts of $\rho$, $P$ and $\operatorname{diag}(w,1-w)$ are at least $\lambda I$ with $\lambda=2^{-17}$. Use $\lambda_{\min}(D_0)=1/(9\cdot4097)>2^{-16}$, contractivity of pinching also on complex matrices, and $|w-1/9|\le2\|\rho-D_0\|_{\mathrm{op}}$. Their norms are at most $2$ and the accretive resolvent is bounded by $(\lambda+u)^{-1}$ for $u\ge0$. The principal matrix functions for $p=1/3,2/3$ are

$$
S^p=\frac{\sin(\pi p)}{\pi}\int_0^\infty u^{p-1}S(S+uI)^{-1}\,du,\qquad
\log S=\int_0^\infty\left[\frac I{1+u}-(S+uI)^{-1}\right]du .
$$

The integrals converge locally uniformly and give the principal matrix functions by the scalar identities and holomorphic functional calculus. In the power integral the matrix factor is bounded by $2$ on $(0,1)$ using $I-u(S+uI)^{-1}$ and by $2/u$ on $(1,\infty)$. Thus $\|S^p\|\le3$ since $\sin(\pi p)/\pi<1/3$. For the logarithm the integral over $(0,1)$ is bounded by $1+\log(1+1/\lambda)$, and that over $(1,\infty)$ by $3$ using $(S-I)(S+uI)^{-1}/(1+u)$. Hence $\|\log S\|<32$ and $|\phi(S)|\le256$ in dimension four and $\le128$ in dimension two.

In either odds disk $|t-t_0|\le1/4$, $t_0=2,16$, we have $|t^3-t_0^3|<t_0^3/2$, $|t|^j<3t_0^3/2$ for $0\le j\le3$, and $|\gamma_t t^j|<8$. In the cold disk, $|t|\ge15$, $|\log t|>2$ and $|t^2+t+1|>(9/10)|t|^2$, giving $|\alpha(t)|<1$. For the warm disk use

$$
k_r(w)=\phi(\operatorname{diag}(w,1-w))+\log(1+r^3)-3(1-w)\log r .
$$

The principal logs of $r$ and $1+r^3$ have modulus at most $4$ and $8$, respectively, by the positive real parts and the modulus bounds $[1,3]$ and $[1,20]$. Hence $|k_r(w)|\le160$. In (38.5) each energy is bounded by $8(2\cdot8+2\cdot36)=704$ by splitting the two pure and two mixed traces. Altogether $|F|\le2^{12}$ on the complex domain.

For a base point within $2^{-20}$ of $(D_0,2,16)$ use three directional complex variables of radius $2^{-21}$ in directions of norm at most one. The polydisc is contained in that domain, so Cauchy's formula bounds the mixed third derivative by $2^{12}2^{63}=2^{75}$. Integration from the center gives a Hessian change at most $2^{75}\eta\|K\|_{\mathrm{op}}^2\le2^{-18}\|K\|_F^2$, proving (38.11).

At the faithful moving product $\rho_\ast=d_r\otimes\tau$, $F$ is zero and stationary on the trace-one affine space. For warm off-diagonal tangents use the sign symmetry. For diagonal ones use $F=W_{r,R}$ and (38.7). Under (38.3), $\|\rho_\ast-D_0\|_F\le8\varepsilon$ by $|(1/(1+r^3))'|\le3$ for $r\ge1$ and $\|\tau-\tau_0\|_F\le\sqrt2\|\tau-\tau_0\|_{\mathrm{op}}$. If $\|\rho-D_0\|_F\le\eta$, the segment from $\rho_\ast$ to $\rho$ stays in (38.11). This also holds whenever both odds deviations and the operator-norm distances of $\rho$ and $\rho_\ast$ from $D_0$ are at most $\eta$. The segment direction fixes the cold marginal, so Taylor's formula with integral remainder gives

$$
F_{r,R}(\rho)\ge2^{-19}\|\rho-\rho_\ast\|_F^2. \tag{38.12}
$$

For the observable bound set $S=\rho_\ast^{1/3}$, $X_\ast=G^{-1}SG^{-1}$ and $U=GVG$ for a Hermitian observable tangent $V$ with $\operatorname{Tr}(S^2 U)=0$. The normalized density derivative is $K=S^2 U+SUS+US^2$. If it fixes the cold marginal, the Hessian of the homogeneous comparison $(\operatorname{Tr}(GXG)^3)F_{r,R}((GXG)^3/\operatorname{Tr}(GXG)^3)$ is $D_\rho^2 F[K,K]$ at $X_\ast$ by stationarity, $F(\rho_\ast)=0$, and $\operatorname{Tr}S^3=1$. Both $D$ and $\rho_\ast$ have least eigenvalue at least $2^{-17}$, using $\|D-D_0\|_{\mathrm{op}}\le3(|r-2|+|R-16|)$ for $D$. The cube differential multiplies entries in the eigenbasis of $S$ by $s_i^2+s_i s_j+s_j^2\ge3\lambda_{\min}(S)^2$, and the sandwich stretches Frobenius norms by at least $\lambda_{\min}(G)^2$. Thus $\|K\|_F\ge2^{-17}\|V\|_F$ and (38.11) gives the stated observable bound. $\square$

### 38.4. Transfer through singular states

For densities $S,U$ at $h=\|S-U\|_{\mathrm{op}}\le1$, operator monotonicity of the fractional power follows from the positive resolvent formula. Applying it to $S\preceq U+hI$ and $U\preceq S+hI$ and using $(x+h)^p-x^p\le h^p$ gives $\|S^p-U^p\|_{\mathrm{op}}\le h^p$ for $p=1/3,2/3$. The same bound holds after pinching. For real $t\ge1$, $\gamma_t t^j\le9/4<3$ for $0\le j\le3$. In (38.5) the pure traces change by at most $24h$, and telescoping the mixed products costs at most $48h^{1/3}$, since the other factors have norm at most one and dimension is four. Thus each energy changes by at most $72h^{1/3}$.

On $[0,1]$, $x\log x$ changes by at most $h(2-\log h)\le4h^{1/3}$ at separations at most $h$. Integrate $|1+\log x|\le1-\log x$ starting at zero, and use $v e^{-2v/3}\le3/(2e)$ at $v=\log(1/h)$. Weyl's inequality now bounds each trace entropy change by $16h^{1/3}$. The two $x\log x$ terms in $k_r$ cost at most $8\min(2h,1)^{1/3}$ because the warm mass changes by at most $2h$. The field costs at most $6h$ since $\log r<1$ for $|r-2|\le1/8$. Consequently, for both odds within $1/8$ of the benchmark, with $h=0$ by continuity,

$$
|F_{r,R}(S)-F_{r,R}(U)|\le2^9h^{1/3}. \tag{38.13}
$$

For each fixed density, of any rank, $F$ is analytic in the two odds disks of radius $1/4$ with $|F|\le2^{12}$ by the same bounds as in §38.3. The matrix powers now have norm at most one and the entropy is finite by continuity. Cauchy's formula with radii $1/8$ bounds both odds derivatives by $2^{15}$. Integrating from the benchmark for $\delta=\max(|r-2|,|R-16|)\le1/8$ gives

$$
|F_{r,R}(S)-F_{2,16}(S)|\le2^{16}\delta. \tag{38.14}
$$

Set $s=2^{13}\|\tau-\tau_0\|_{\mathrm{op}}$. If $0<s\le1$, put

$$
\tau'=\tau_0-\frac{1-s}{s}(\tau-\tau_0),\qquad \sigma=(1-s)\rho+s(d_2\otimes\tau').
$$

The corrector $\tau'$ is a density since its distance from $\tau_0$ is at most $2^{-13}<1/4097=\lambda_{\min}(\tau_0)$. The mixture has cold marginal $\tau_0$. The two inputs lie between $0$ and $I$, so $\|\sigma-\rho\|_{\mathrm{op}}\le s$ and $\|\sigma-\rho\|_F\le2s$. For $s=0$ use $\sigma=\rho$. Under (38.3), (38.13) and (38.14) give

$$
|F_{r,R}(\rho)-F_{2,16}(\sigma)|\le 2^9(2^{13}\varepsilon)^{1/3}+2^{16}\varepsilon\le2^{15}\varepsilon^{1/3}=2^{-225}. \tag{38.15}
$$

Write $d=\|\rho-D_0\|_F$. If $d\ge\eta$, both $\|\sigma-\rho\|_F$ and $\|\rho_\ast-D_0\|_F$ are at most $\eta/4$. Thus $\|\sigma-D_0\|_F\ge3d/4\ge\eta/2$, and (38.9) gives at least $2^{-34}(\eta/2)^2=2^{-222}$. The cost in (38.15) is less than half the benchmark bound. Also $\|\rho-\rho_\ast\|_F\le5d/4$, so $\|\sigma-D_0\|_F\ge\|\rho-\rho_\ast\|_F/2$. This proves

$$
F_{r,R}(\rho)\ge 2^{-35}\|\sigma-D_0\|_F^2\ge2^{-37}\|\rho-\rho_\ast\|_F^2. \tag{38.16}
$$

Equations (38.12) and (38.16) cover every distance and prove (38.4). The warm energy, coherence entropy and $k_r$ vanish at $\rho_\ast$, giving its exact zero family. For the version centered at the actual marginal use $\|d_R-d_{16}\|_{\mathrm{op}}\le3|R-16|$.

The same argument also applies with $\delta\le1/8$, $s\le1$ outside the uniform box. By $\|\sigma-D_0\|_F\ge\max(d-2s,0)$, a sufficient condition for strict positivity is

$$
2^9 s^{1/3}+2^{16}\delta<2^{-34}\max(d-2s,0)^2. \tag{38.17}
$$

### 38.5. Gibbs equality and the exact kernel

For every rank, $2P\ge\rho$ gives the support inclusion needed for $D_{\mathrm{rel}}(\rho\Vert P)=\phi(\rho)-\phi(P)$. Put $(A_0,A_1)=(A,B)$ and $w_i=\operatorname{Tr}A_i$. Expanding the Gibbs product field and tracing $\log P$ against the diagonal blocks yields

$$
\Delta_{r,R}(\rho)=F_{r,R}(\rho)+\sum_{i:w_i>0}w_i\big[E_R(A_i/w_i;e)-\alpha(R)D_{\mathrm{rel}}(A_i/w_i\Vert d_R)\big]. \tag{38.18}
$$

The cold jump is $e$ in one warm block and $-e$ in the other, with the sign cancelling in each block energy. Wu v1 Theorem 3.1 makes every conditional bracket nonnegative, including singular qubits by continuity. Strict cubic equality is supplied by Theory Lemma 35.3, equations (35.7)–(35.9), via the completed square and the strictly increasing scalar secant slope. Its equality condition is that the conditional density is $d_R$. When (38.4) vanishes both conditional states equal $\tau$ and both weights are positive. Hence $\Delta$ vanishes exactly at $D$. The inverse sandwich yields the claimed scalar ray. $\square$

**Proposition 38.2 (Exact Hessian kernel).** For every odds pair of (38.3), the Hessian of $\Delta_{r,R}$ at $D$ on the trace-one Hermitian tangent space is positive semidefinite, with real two-dimensional kernel

$$
\ker D_\rho^2\Delta_{r,R}(D)=\{d_r\otimes H:H=H^\ast,\ H_{00}=H_{11}=0\}. \tag{38.19}
$$

On the product line $d_r\otimes(d_R+vH)$ the deficit reduces to the cold qubit deficit. Put $t=R$, $x=(1+t^3)^{-1/3}$ and $Y_0=\operatorname{diag}(x,tx)$. For $H$ off diagonal, the cube differential gives the first root variation $L_{01}=H_{01}/[x^2(1+t+t^2)]$ and $L_{10}=\overline{L_{01}}$. If $M_t=tYe-eY$, the directed energy is $\gamma_t[t\operatorname{Tr}(YM_tM_t^\ast)+\operatorname{Tr}(YM_t^\ast M_t)]$. At Gibbs $M_t=0$, with first variation $\operatorname{diag}(-\overline{L_{01}},t\overline{L_{01}})$. The coefficient of $v^2$ is $(9/4)(1+t)x|L_{01}|^2$. The entropy coefficient is

$$
\frac{\log((tx)^3)-\log(x^3)}{(tx)^3-x^3}|H_{01}|^2
=\frac{3x(1+t+t^2)\log t}{t-1}|L_{01}|^2 .
$$

Differentiating $\operatorname{Tr}\rho\log\rho$ gives the divided difference of the logarithm from the resolvent integral $\int_0^\infty[(x^3+u)((tx)^3+u)]^{-1}\,du$. The two matrix entries give equal contributions and cancel the factor $1/2$ for the quadratic coefficient. Multiplication by $\alpha(t)$ gives the energy coefficient exactly. Cubic rigidity gives positive deficit for nonzero sufficiently small $v$ on each nonzero off-diagonal line.

For $H=\operatorname{diag}(h,-h)$ both energy and entropy have quadratic coefficient $h^2/[2a(1-a)]$ at $a=1/(1+t^3)$. For energy use the derivative of $t w^{1/3}-(1-w)^{1/3}$ at $w=a$, which is $(1+t^3)/(3t^2x^2)$, and square it in the directed cell. For entropy use binary KL curvature. The deficit coefficient is positive for $h\ne0$ since $\alpha(t)<1$. The diagonal sign flip removes the qubit mixed quadratic term.

For any Hermitian trace-zero $K$, the difference from the moving product on the Gibbs line is $v(K-d_r\otimes\operatorname{Tr}_{\mathrm{warm}}K)$. The line stays in the marginal domain for small $v$ even at the odds boundary because $|(1/(1+t^3))'|<1$ for $15\le t\le17$. Hence (38.4) bounds the $F$ quadratic coefficient below by $2^{-37}\|K-d_r\otimes\operatorname{Tr}_{\mathrm{warm}}K\|_F^2$. The smooth nonnegative sum in (38.18) is zero at $D$, so it also has positive semidefinite Hessian. This restricts any null direction to the product form, and the qubit coefficients give exactly (38.19). $\square$

### 38.6. Singular examples and prior overlap

Let $a=1/4097$, $b=1-a$, and start from the rank-three density $\operatorname{diag}(0,b/9,a,8b/9)$. For $0<q\le\varepsilon/4$ use the cold unitary

$$
U_q=\frac1{1+q^2}\begin{pmatrix}1-q^2&2iq\\2iq&1-q^2\end{pmatrix}.
$$

Conjugating by $V\otimes U_q$ at $(r,R)=(2,16)$, with $V=(I+i(e+e^\ast))/\sqrt2$, gives nonzero warm coherence because the starting warm blocks differ, and genuinely cold-coherent marginal $U_qd_{16}U_q^\ast$ at operator distance $(b-a)2q/(1+q^2)\le\varepsilon/2$ from $d_{16}$. The warm mass is $w=1/2$, within the already certified variable-marginal tail $w\ge3/7$ at this pair.

For a middle-occupation witness, rotate only the plane $(01,11)$ by

$$
\begin{pmatrix}\sqrt{15}/4&i/4\\i/4&\sqrt{15}/4\end{pmatrix}
$$

and then apply $I\otimes U_q$. With $\psi_j=U_q|j\rangle$, this gives $A=(23b/144)|\psi_1\rangle\langle\psi_1|$, $B=a|\psi_0\rangle\langle\psi_0|+(121b/144)|\psi_1\rangle\langle\psi_1|$, and $C$ proportional to $|\psi_1\rangle\langle\psi_1|$ with coefficient of modulus $7\sqrt{15}b/144$. Thus $1/32<23b/144<3/7$, the warm pinch is singular, the joint density has rank three, and the cold marginal is the same coherent $U_qd_{16}U_q^\ast$. Taking $r=2+\varepsilon/2,\ R=16$ gives a witness with perturbed actual odds. The inverse Gibbs sandwich at these odds yields a positive rank-three observable.

In both examples the ordered eigenvalue ratios relative to the largest are $(0,9/32768,1/8,1)$. The normalized middle cube gap is $4087/32768>1/12$ and the upper middle root is $1/2$. These spectra miss the repeated-middle theorem, the uniform width and explicit cone of Theorem 36.1, and the upper slab in Theorem 34.3. The raw transfer bound (36.2) is strictly negative at $(2,16)$ because its $\mu$ is at most $36\cdot3/(2\cdot16^7)$ while the gap cost exceeds $3/8$. The same crude estimate applies at the perturbed pair using $2\le r\le2+\varepsilon/2$ and $\delta$ in (36.2) at most $\log 8<3$. The states have a non-Gibbs cold marginal and lie outside the positive relative observable Gibbs ball. A small mixture with the faithful moving product yields faithful examples with the same marginal and the strict spectral exclusions.

The separated-odds pinching proof at $(2,16)$ already gives the comparison for sufficiently near-Gibbs warm pinches with variable cold marginal, every permitted amplitude over sufficiently near-Gibbs warm, cold and parity pinches on the exact cold Gibbs slice, and both warm occupation tails with variable marginals. Its conditional cold-occupation bound also uses the exact cold Gibbs slice. Section 37 covers the entire exact cold Gibbs slice at the benchmark pair. The middle-occupation witness above has a singular warm pinch, a perturbed odds pair and a coherent cold marginal. The previously derived local Wick-degree and Bohr-sector Hessian already identifies the two cold first-chaos flat directions at strictly unequal caps and positive transverse curvature. See §§24, 32.8, 34.6 and 36.3 and the local proof cited below. Under the normalized cube differential at Gibbs those cold directions have the density form (38.19). Conjugation by $\operatorname{diag}(1,1,1,-1)$ relates the two signed conventions of §§35–37, fixes $D$, and transports the constraint $A+B=\tau$ to $A+ZBZ=\tau$. The continuation here uses the quantitative physical comparison Hessian (38.11), the global benchmark margin (38.9), and rank-independent transfer to a full cold-marginal neighborhood around the moving product, with independently varying odds and arbitrary distance, occupation, complex amplitude and rank.

Outside (38.3), the unrestricted two-mode inequality remains open where the local certificate (38.12), pointwise test (38.17), and independent prior regions give no conclusion. This includes general cold marginals at $(2,16)$ with four separated weighted roots outside the prior bounds. The full unequal-odds problem and Wu's Conjecture 3.14 remain open.

### 38.7. Sources and independent verification

Wu v1 supplies the single-mode inequality, coefficient and signed-spin normalization through (2.1), (2.4), (3.20)–(3.27) and (3.54)–(3.55). The $v1$ source archive SHA-256 is `c21f5c50a7f197d48a582e16707e83f89af9116d67a988d405962592fff4ffb0` and its `Arakiv2_copy.tex` SHA-256 is `c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c`. Cubic rigidity uses Lemma 35.3 and its pinned prior audit. The fixed-marginal benchmark uses the merge-pinned §37 all-contraction certificate. The independent auditor accepted the theorem, equality, exact kernel and constants, and reran the checked integer replay with both occupation tails passing and $6176+7736$ accepted boxes at depths $22,23$. The audit's attribution and overlap repairs are included above along with its middle-occupation witness. [Wu v1 source][wu38-source] · [Pinned §37][wu38-benchmark] · [Pinned interval replay][wu38-replay]

- Continuation proof SHA-256 `160eeae99927ed41aff8565bbcc6c6f233e0bdcfef878275f1ad4c130011141f`.
- Continuation result SHA-256 `54a92f4629307e26b880919cb37914dc49bcd4ac09f177dc5687546cf61f1c2c`.
- Independent audit SHA-256 `1f61eab38cb64f7ad74e2f7a0d07da931c322704ff1bd2434f3b156943a8f720`.
- Independent audit result SHA-256 `f8c448ae7d3ab8c7470cdd5e69bb859ad4b18801b33763432999c1aca4056a20`.
- Separated-odds pinching proof, 1 December 2026, §§1, 3, 4, SHA-256 `9ffc96bbdffac89f55310846dc3c38455c8a9407958f3882466b2360a6c9fc73`.
- Unequal-odds local Gibbs proof SHA-256 `aa399c3828c26cb3319bdcc9d058211d28a4f55f6e3c1782c1a9afe955ffdf39`, with full-temperature result SHA-256 `8cb78694ed4e95ccd7b36ec95e3f2e55e513de17235bbf6e8eb180d382994f27`.

[wu38-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu38-source]: https://arxiv.org/src/2610.33686v1
[wu38-pr37]: https://github.com/the-omega-institute/trureturing-source-theories/pull/187
[wu38-benchmark]: https://github.com/the-omega-institute/trureturing-source-theories/blob/ae742cda5fc3d4c39571766703dd4dc5c7c8255a/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#37-wu-cubic-inequality-on-the-cold-gibbs-marginal-slice
[wu38-replay]: https://github.com/the-omega-institute/trureturing-source-theories/blob/ae742cda5fc3d4c39571766703dd4dc5c7c8255a/docs/develop/wu-cold-gibbs-marginal-20261202/replay.cpp

## 追加锚（本行以下为增补区）

## 39. Global marginal sectors for Wu's cubic inequality

At the coefficient $\alpha_3^\ast(3\log R)$, both exchange signs obey strict all-rank bounds at the two ends of the cold empty occupation $q$. At $R=16$ and every $1\le r\le16$, the normalized deficit exceeds $10^{-5}$ on $q\le1/23000$ or $q\ge7/15$. At every $1\le r\le R$ with $R\ge16$, it exceeds $\gamma_R/40$ on $q\le 1/(6R^3)$ and $\gamma_R/10$ on $q\ge47/100$, where $\gamma_R=9/[4(1+R^3)]$.

At all finite odds, either occupation pinch gives a strict result when both diagonal blocks have rank at most one, and a result with Gibbs equality under the matched-basis rearrangement condition. At $(2,16)$ either pinch gives deficit greater than $1/4000$ when the sum of its least block eigenvalues is at most $2^{-128}$.

A faithful CAR witness at $(2,16)$ makes the signed quadratic lower test for the warm remainder $F$ negative even with the exact coherence entropy. Its actual $F$ is positive and its full normalized physical deficit lies in $[0.01420,0.01422]$. The unrestricted Wu inequality remains open.

The continuation contains the complete statements, proofs, and audit corrections. [§39 continuation](WU_CUBIC_GLOBAL_MARGINAL_SECTORS.md) · [Rational replay](../../wu-global-marginal-sectors-20261202/replay.py)

## 追加锚（本行以下为增补区）

## 40. Dimension-free occupation transfer for Wu's cubic inequality

At Wu v1's exact cubic coefficient, the dimension-free occupation estimate controls the active remainder of the signed deficit. For selected cube-root odds $16\le t\le R$, the normalized deficit exceeds the actual conditional sum plus the auxiliary Jensen gain by $\gamma_t/2$ at $q\ge7/20$, by $\gamma_t/300$ at $q\le9/(50t^3)$, and by $\gamma_t/40$ at $q\le1/(6t^3)$. The $1/100000$ floor at $t=16$, $q\le1/23000$ also holds.

The matched-bases result uses the weighted overlap condition, with Loewner order as a sufficient test. Faithful binary likelihood families obstruct exact bounded-dimensional CPTP compression of the active remainder. A faithful three-mode fixture exceeds $9/(8\cdot4097)+1/100000$ for all eight pairwise signs by applying §39 to its actual conditional blocks. The unrestricted inequality remains open. [§40 continuation](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md) · [Rational replay](../../wu-auxiliary-cubic-bound-20261202/replay.py) · [All-sign fixture replay](../../wu-auxiliary-cubic-bound-20261202/fixture.py)

## 追加锚（本行以下为增补区）

## 41. Interior occupation sector for Wu's two-mode cubic CAR inequality

For warm and cold cube-root Gibbs odds $2\le r\le4$ and $R\ge16$, every complex trace-one PSD density with warm empty occupation $w\ge1/5$ has normalized physical deficit strictly greater than $1/5000$ at Wu's exact coefficient $\alpha_3^\ast(3\log R)$ with the CAR sign. The cold empty occupation ranges over $[0,1]$.

The continuation gives the full proof and an all-finite-odds sufficient test using the actual conditional deficits and signed warm energy gain. The $n=40$ fixture has a negative certificate before the warm gain and a strictly positive physical CAR deficit. The unrestricted inequality remains open. [Theorem 41.1 and proof](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#41-interior-occupation-sector-for-wus-two-mode-cubic-car-inequality) · [Exact replay](../../wu-global-signed-cut-20261202/replay.py) · [Independent audit](../../wu-global-signed-cut-audit-20261202/audit.txt)

## 追加锚（本行以下为增补区）
