# Normal Petz reference replacement on expected subalgebras

A normal channel can pass a noncommutative reference algebra exactly while losing information elsewhere. Replacing the reference state through the expectation onto that algebra preserves the entire relative modular strip, the integrated resolvent loss, and the ordinary Petz adjoint. A fixed-point criterion identifies all faithful replacements that preserve the adjoint. The finite-dimensional examples distinguish integral invariance from pointwise resolvent invariance and show what can fail without the required expectation. This companion uses standard forms for general normal channels. [Ordinary Petz marginal noise and boundary testing](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md)

## 1. Reference replacement and the two strip boundaries

Let $T:N\to M$ be normal unital completely positive on $\sigma$-finite von Neumann algebras. Let $\rho,\sigma$ be faithful normal states on $M$ with faithful pullbacks $r=\rho\circ T$ and $s=\sigma\circ T$. In standard form write $\xi_\phi$ for the natural cone vector and $\Delta_{\beta,\phi}$ for the relative modular operator, with $\beta$ the left reference. Set

$$
A=\Delta_{\sigma,\rho},\quad B=\Delta_{s,r},\quad
V(Y\xi_r)=T(Y)\xi_\rho,\quad V_\sigma(Y\xi_s)=T(Y)\xi_\sigma,
\quad W=J_M V_\sigma J_N.
$$

For $\lambda>0$ define the resolvent defect $R_\sigma(\lambda)$ and intrinsic loss $\mathcal L_\sigma$ by

$$
R_\sigma(\lambda)
=\langle\xi_\rho,(A+\lambda)^{-1}\xi_\rho\rangle
 -\langle\xi_r,(B+\lambda)^{-1}\xi_r\rangle,\qquad
\mathcal L_\sigma=\int_0^\infty R_\sigma(\lambda)\,d\lambda.
$$

Write $P_{\sigma,T}:M\to N$ for the ordinary normal UCP Petz adjoint. For the symmetric standard-form embedding $j_\phi$, its pairing is $j_s(Y)(P_{\sigma,T}(X))=j_\sigma(TY)(X)$.

**Theorem 1.1 (Reference replacement on an expected subalgebra).** Suppose $B_0\subset N$ and $A_0\subset M$ are common-unit von Neumann subalgebras, $B_0$ lies in the multiplicative domain of $T$, and $\alpha=T|_{B_0}:B_0\to A_0$ is a normal $*$-isomorphism. Assume $B_0$ and $A_0$ are invariant under the modular groups of $s$ and $\sigma$, respectively. Let $E_s$ and $E_\sigma$ be the corresponding state-preserving normal expectations. Given any faithful normal state $\kappa_0$ on $A_0$, put $\kappa=\kappa_0\circ E_\sigma$ and $k=\kappa\circ T$. Then the bounded extensions of $A^zVB^{-z}$ and $\Delta_{\kappa,\rho}^z V\Delta_{k,r}^{-z}$ agree on $0\le\operatorname{Re}z\le 1/2$, including both actual strip boundary operators. The intrinsic losses agree in $[0,\infty]$, and $P_{\kappa,T}=P_{\sigma,T}$ as normal maps on $M$.

**Proof of the strip assertion.** Takesaki's theorem gives the expectations and the restriction of the modular groups. The equality $s|_{B_0}=(\sigma|_{A_0})\circ\alpha$ then gives $\alpha\sigma_t^s(b)=\sigma_t^\sigma(\alpha(b))$ for $b\in B_0$. The expectations intertwine. Indeed bimodularity and the multiplicative domain give, for $Y\in N$ and $b\in B_0$,

$$
\sigma(\alpha(b)E_\sigma(TY))=\sigma(T(bY))=s(bY)
 =s(bE_sY)=\sigma(\alpha(b)\alpha(E_sY)).
$$

The difference of the two tested elements is in $A_0$. Test by its adjoint and use faithfulness to obtain $E_\sigma T=\alpha E_s$. Thus $k=(\kappa_0\circ\alpha)\circ E_s$. Both lifted states are faithful since the expectations preserve faithful states.

The expectation lift for the Connes cocycle and isomorphism covariance give the actual unitaries

$$
u_t=[D\kappa:D\sigma]_t=[D\kappa_0:D(\sigma|_{A_0})]_t,\qquad
v_t=[Dk:Ds]_t=[D(\kappa_0\circ\alpha):D(s|_{B_0})]_t,\qquad
\alpha(v_t)=u_t.
$$

For the lift, the entrywise expectation on $M\bar\otimes M_2$ preserves the state $[x_{ij}]\mapsto(\sigma(x_{11})+\kappa(x_{22}))/2$. Modular restriction applied to $1\otimes e_{21}$ identifies its cocycle coefficient before and after restriction. The retained lift and transport by $\alpha$ follow by the same matrix corner. This identifies the phase as well as the inner implementation. See Hiai, Theorem 6.6 and §12. [Hiai, *Concise lectures on selected topics of von Neumann algebras*](https://arxiv.org/abs/2004.02383v1)

With $A'=\Delta_{\kappa,\rho}$ and $B'=\Delta_{k,r}$, relative modular covariance gives the ordered identities

$$
A'^{it}=u_t A^{it},\qquad B'^{it}=v_tB^{it},\qquad B'^{-it}=B^{-it}v_t^*.
$$

Schwarz makes $V$ a contraction. The multiplicative domain gives $Vb=\alpha(b)V$ on the retained Hilbert space. For $F_0(t)=A^{it}VB^{-it}$, the relative modular powers act on the left algebras by the reference modular groups. Thus $F_0(t)b=\alpha(b)F_0(t)$ by the covariance on $B_0$. The primed lower edge is

$$
A'^{it}VB'^{-it}=u_tF_0(t)v_t^*
 =u_t\alpha(v_t^*)F_0(t)=F_0(t).
$$

For the upper edge, $V_\sigma$ is contractive by Schwarz. On $N\xi_r$ the relative Tomita operators satisfy $S_{\sigma,\rho}V=V_\sigma S_{s,r}$. The retained vectors form a core for $S_{s,r}$. Closedness and the polar decompositions give $A^{1/2}V=W B^{1/2}$ on $\operatorname{Dom} B^{1/2}$, including the form-domain inclusion. The primed pair gives its own $W'=J_M V_\kappa J_N$ in the same way.

For $P_m=1_{[1/m,m]}(A)$ and $Q_m=1_{[1/m,m]}(B)$ form the spectral-band family $A^zP_mVQ_mB^{-z}$, with powers taken on the bands. Its lower and upper edges are the compressions of $A^{it}VB^{-it}$ and $A^{it}WB^{-it}$, respectively. Both are contractions, so three-lines bounds the family by one. Compressing the $m$-th family to any smaller pair of bands yields the smaller family. As both modular operators are injective, the bands exhaust the spaces. Bounding the two tails of each matrix coefficient gives uniform convergence on the closed strip for that coefficient. This defines a weakly continuous family, holomorphic inside. It extends the product on $\operatorname{Dom} B^{-z}$ by closedness of $A^z$ and strong convergence of the spectral projections. The same construction applies to the primed pair. The scalar matrix coefficients of their difference vanish on the lower edge. Schwarz reflection across a segment of that edge and the identity theorem give equality inside. Continuity gives equality on the upper edge, including $W'=W$ at $t=0$.

### 1.2 Intrinsic integrated loss

Put $\xi=\xi_\rho$ and $\eta=\xi_r$. The contractions $V,W$ have isometric dilations $\widetilde C y=(Cy,(I-C^*C)^{1/2}y)$ for $C=V,W$, into the direct sum of the two Hilbert spaces. Since $V\eta=\xi$ and both vectors have norm one, $V^*\xi=\eta$ and $\widetilde V\eta=(\xi,0)$. For $x=(A+\lambda)^{-1}\xi$ and $y=(B+\lambda)^{-1}\eta$ the form relation gives

$$
R_\sigma(\lambda)
=\lambda\|(x,0)-\widetilde V y\|^2+
 \|(A^{1/2}x,0)-\widetilde W B^{1/2}y\|^2.
$$

In the expansion the diagonal terms sum to $\langle \xi,x\rangle+\langle\eta,y\rangle$, and the two cross terms sum to $-2\operatorname{Re}\langle \xi,Vy\rangle$. Hence the defect is nonnegative. Set $\Gamma_0(t)=F_0(t)\eta$, $\Gamma_1(t)=A^{it}WB^{-it}\eta$ and $e_j(t)=\|\xi-\Gamma_j(t)\|^2+1-\|\Gamma_j(t)\|^2$. The following identity holds in $[0,\infty]$.

$$
\mathcal L_\sigma
=\int_{\mathbb R}\frac{\pi e_0(t)}{\cosh(2\pi t)-1}\,dt
 +\int_{\mathbb R}\frac{\pi e_1(t)}{\cosh(2\pi t)+1}\,dt.
$$

To see this, use $\ell=\log\lambda$. Let $G_0(\ell)$ be $\lambda$ times the first vector difference in the squared norms and $G_1(\ell)$ be $\sqrt\lambda$ times the second. The integrals of their squared norms in $\ell$ give the two resolvent energies. The beta integral, with the subtraction in the lower term supplied by $\widetilde V\eta=(\xi,0)$, gives the scalar Fourier multipliers

$$
\begin{aligned}
\int_0^\infty \lambda^{-it}
  \big((a+\lambda)^{-1}-(1+\lambda)^{-1}\big)\,d\lambda
 &= \frac{\pi(1-a^{-it})}{\sin(-i\pi t)}\quad(t\ne0),\\
\int_0^\infty\lambda^{-1/2-it}\frac{\sqrt a}{a+\lambda}\,d\lambda
 &= \frac{\pi a^{-it}}{\cosh(\pi t)}.
\end{aligned}
$$

After applying spectral calculus the transformed vector differences, up to their scalar factors, are $(A^{-it}\xi,0)-\widetilde C B^{-it}\eta$ for $C=V,W$, with squared norms $e_0,e_1$. Plancherel in the convention $\widehat G(t)=\int e^{-it\ell}G(\ell)\,d\ell$ yields the weights above. To justify it in the extended-real case, truncate the integrals in $\ell$. The first scalar integral is uniformly bounded in $a$ and the cutoff by $4/|t|$ by integration by parts using the total variation of the difference of the two monotone resolvent cutoffs. The second is bounded by $\pi$ by absolute integration. The bounded $G_j$ tend to zero at each end by spectral convergence. Thus the truncated transforms identify the distributional transforms locally away from zero in the lower case, and everywhere in the upper case. If the indicated transform has finite squared integral, the possible lower-case discrepancy at zero has, after scalar testing, a polynomial inverse Fourier transform. Decay of $G_0$ at both ends forces that polynomial to vanish modulo $L^2$. Conversely, finite resolvent energy gives the same transforms almost everywhere by $L^2$ convergence of truncations. This proves the identity, including the case of infinite energy.

For $\epsilon>0$, the scalar log formula gives

$$
\int_\epsilon^\infty R_\sigma(\lambda)\,d\lambda
 =\langle\eta,\log(B+\epsilon)\eta\rangle
  -\langle\xi,\log(A+\epsilon)\xi\rangle.
$$

The two spectral measures have first moment one by the relative Tomita form at the identity. Their positive log parts are therefore integrable. The integral agrees with $D_M(\rho\Vert\sigma)-D_N(r\Vert s)$ whenever the extended-real subtraction is defined. When both entropies are infinite, $\mathcal L_\sigma$ is defined by the nonnegative resolvent integral and equals the monotone limit of the shifted-log differences. Both boundary energies agree after replacement by the strip result, proving $\mathcal L_\kappa=\mathcal L_\sigma$. [Yang, *Quantum data processing equality*, §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3)

### 1.3 Ordinary normal Petz adjoint

First suppose $\kappa_0\le C\,\sigma|_{A_0}$ as positive functionals, so $\kappa\le C\sigma$ and $k\le Cs$. The dominated cocycles have bounded endpoints $u=[D\kappa:D\sigma]_{-i/2}$ and $v=[Dk:Ds]_{-i/2}$. The endpoint bounds are at most $\sqrt C$. In standard form, the form inequality $\|\Delta_{\kappa,\sigma}^{1/2}x\xi_\sigma\|^2\le C\|\Delta_\sigma^{1/2}x\xi_\sigma\|^2$ on the relative Tomita core gives the bounded strip for $\Delta_{\kappa,\sigma}^{iw}\Delta_\sigma^{-iw}$, $-1/2\le\operatorname{Im}w\le0$, by the same spectral-band argument. Applying the endpoint to $\xi_\sigma$ gives $u\xi_\sigma=\xi_\kappa$. The retained identity is $v\xi_s=\xi_k$. Scalar uniqueness, first tested against normal functionals annihilating the expected subalgebras and then against arbitrary normal functionals after transport, gives $u\in A_0$, $v\in B_0$, and $\alpha(v)=u$. [Hiai, Lemma 8.12](https://arxiv.org/pdf/2004.02383v1#page=72)

The right action $\mathsf R_J(X)=JX^*J$ reverses products. With the inner product linear in the second entry, $j_\phi(X)(Z)=\langle \xi_\phi,Z\mathsf R_J(X)\xi_\phi\rangle$. Since both cone vectors are fixed by $J$, $\xi_\kappa=u\xi_\sigma=\mathsf R_J(u^*)\xi_\sigma$. Commuting left and right actions and using the reversed multiplication gives the ordered sandwiches

$$
j_\kappa(X)=j_\sigma(u^*Xu),\qquad j_k(Y)=j_s(v^*Yv).
$$

Insert $v^*Yv$ in the original Petz pairing. The multiplicative domain gives $T(v^*Yv)=u^*T(Y)u$, yielding $j_k(Y)(P_{\sigma,T}(X))=j_\kappa(TY)(X)$. Faithfulness of $k$ makes $\xi_k$ cyclic for the right algebra and separating for the left, so the pairings determine the map. [Hiai, Corollary 6.8 and Definition 6.9](https://arxiv.org/pdf/2004.02383v1#page=58)

For arbitrary faithful $\kappa_0$, approximate its cone vector in the standard form of $A_0$ by $b_m'\xi_{\sigma|_{A_0}}$ with bounded commutant operators $b_m'$. This is possible by commutant cyclicity. The associated vector functionals are dominated by $\|b_m'\|^2\sigma|_{A_0}$. Normalize the nonzero approximants and mix with a positive vanishing proportion of $\sigma|_{A_0}$ to obtain faithful dominated states converging in predual norm. Transport and lift them through the two expectations. Norm convergence of the lifted states gives norm convergence of their cone vectors by Powers–Størmer. For each bounded $X$ the symmetric embeddings then converge in predual norm by the two-vector estimate $2\|X\|\|\xi_{\phi_m}-\xi_\phi\|$. Pass to the limit in the pairing with the fixed bounded map $P_{\sigma,T}$. This proves the Petz assertion of Theorem 1.1.

## 2. Fixed-point classification and the strip consequence

**Theorem 2.1 (Faithful references with a common ordinary Petz adjoint).** Let $T:N\to M$ be normal UCP and let $\sigma$ and $s=\sigma\circ T$ be faithful normal states. Put $P=P_{\sigma,T}$ and $U=T\circ P$. The fixed algebra $A_0=\operatorname{Fix}(U)$ has a faithful $\sigma$-preserving normal expectation $E_\sigma$. For every faithful normal reference $\kappa$ on $M$ with $k=\kappa\circ T$, the following are equivalent.

1. $P_{\kappa,T}=P$.
2. $\kappa\circ U=\kappa$.
3. $\kappa=\kappa_0\circ E_\sigma$ for a faithful normal state $\kappa_0$ on $A_0$.

For every such $\kappa$ and every faithful normal input $\rho$ with faithful retained state, the entire closed relative modular strip and the intrinsic integrated loss agree with those for $\sigma$. The loss equality holds in $[0,\infty]$, including when the separate entropies are infinite.

**Proof.** The pairing at the identity gives $sP=\sigma$, so $\sigma U=\sigma$. For a fixed $x$, Schwarz gives $U(x^*x)\ge x^*x$ and $U(xx^*)\ge xx^*$. Both gaps evaluate to zero under the faithful $\sigma$. Thus $x$ is in the multiplicative domain of $U$. The fixed set is a unital $*$-algebra, ultraweakly closed by normality of $U$.

The map $x\xi_\sigma\mapsto U(x)\xi_\sigma$ is contractive, so the Hilbert mean ergodic theorem makes the vectors of the Cesàro means converge in norm. The bounded operator means have ultraweak cluster points with that same vector, by testing against vectors of the standard Hilbert space. The separating vector gives a unique cluster point and hence an ultraweak limit $E_\sigma(x)$. The telescoping estimate puts the range in the fixed algebra, and the means fix that algebra pointwise. The limit is UCP and $\sigma$-preserving. Fixed elements are in the multiplicative domain of every power, which gives bimodularity. For $0\le x_i\uparrow x$, normality of $\sigma$ makes $\sup_i E_\sigma(x_i)\le E_\sigma(x)$ agree with $E_\sigma(x)$ under $\sigma$, so faithfulness gives equality and $E_\sigma$ is normal. A normal $\kappa$ fixed by precomposition with $U$ is fixed by precomposition with $E_\sigma$ by this limit. The converse follows from $E_\sigma U=E_\sigma$. This proves the equivalence of conditions 2 and 3. The same construction for $P T$ and $s$ yields $B_0=\operatorname{Fix}(P T)$ with its $s$-preserving normal expectation, so both fixed algebras are modularly invariant by Takesaki's theorem.

The channel and adjoint restrict to inverse maps between the fixed sets because $TPx=x$ on $A_0$ and $PTy=y$ on $B_0$. To check the multiplicative domain explicitly, for $y\in B_0$ the two Schwarz inequalities give

$$
y^*y\le P(T(y)^*T(y))\le P T(y^*y)=y^*y.
$$

The last equality uses that $B_0$ is an algebra. As $sP=\sigma$, the map $P$ is faithful on positives, so the gap $T(y^*y)-T(y)^*T(y)$ vanishes. The same argument for $yy^*$ gives $y\in\operatorname{MD}(T)$. On $A_0$ the exchanged inequalities give $\operatorname{MD}(P)$ using faithfulness of $T$, which follows from $\sigma T=s$. This proves that the restrictions are normal $*$-isomorphisms. Condition 1 implies condition 2 by $kP_{\kappa,T}=\kappa$. Under condition 3, Theorem 1.1 applies to the two fixed algebras. It yields condition 1 and both strip and loss conclusions for each input. The fixed-algebra and recovery characterization use standard sufficiency ingredients. Its strip consequence here comes from the ordered cocycle cancellation. [Petz, *Sufficiency of channels over von Neumann algebras*](https://doi.org/10.1093/qmath/39.1.97) · [Takesaki, *Conditional expectations in von Neumann algebras*](https://doi.org/10.1016/0022-1236(72)90004-3)

## 3. Exact finite-dimensional witnesses

**Proposition 3.1 (An invariant integral with distinct pointwise defects).** Let $T=\mathrm{id}\otimes D$ on $M=N=M_2\otimes M_2$, where $D(X)=X/2+\operatorname{Tr}(X)I/4$ with the unnormalized trace. Use the matrices

$$
S=\operatorname{diag}(4/5,1/5),\qquad
K=\frac1{10}\begin{pmatrix}5&3\\3&5\end{pmatrix},\qquad
L=\operatorname{diag}(3/4,1/4),\qquad
\tau=I/2,\qquad L'=D(L)=\operatorname{diag}(5/8,3/8).
$$

Take $\rho=S\otimes L$, $\sigma=S\otimes\tau$, $\kappa=K\otimes\tau$. The replacement through $M_2\otimes 1$ preserves the strip, integrated loss and ordinary Petz adjoint. It changes the resolvent defect at $\lambda=1$ from $8/315$ to $2119/117040$.

Proof. Both expectations are $\mathrm{id}\otimes\tau$ with the output embedded in the first factor. The ordered cocycle on the passed factor is $K^{it}S^{-it}$, with $[S,K]_{12}=9/50$. For $t=\pi/\log 4$, the product is $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and reversing the two factors reverses its sign. The Petz adjoint for both references is $\mathrm{id}\otimes D$ by factorization and trace self-adjointness on the second factor.

Under $\sigma$, the passed-factor modular spectral law at $\sqrt S$ is $\delta_1$. Under $\kappa$ it has masses $2/5,1/2,1/10$ at $1/4,1,4$, respectively, from squared eigenbasis overlaps $1/2$ and weights $S_j/2$ at $K_i/S_j$. For $a$ in that spectrum the second-factor defect contributes $a^{-1}R_Q(\lambda/a)$, where

$$
R_Q(\lambda)=\sum_i \frac{L_i}{1/(2L_i)+\lambda}
 -\sum_i\frac{L'_i}{1/(2L'_i)+\lambda}.
$$

Thus $R_\sigma(1)=R_Q(1)=8/315$, and the weighted sum of the three rescaled values at $1$ gives $R_\kappa(1)=2119/117040$. Each rescaling has the same integral by substitution. That common integral is $c=D(L\Vert\tau)-D(L'\Vert\tau)>0$ by strict convexity and $L'=(L+\tau)/2$. With the same source and channel, the reference $S\otimes L$ also restricts to $S$ on the passed algebra. It changes the second tensor factor of the reference, so it lies outside the lift. Its loss is zero because it equals the source. On $I\otimes p$ with $p=e_{11}$, it changes the second-factor Petz value from $\operatorname{diag}(3/4,1/4)$ to $\operatorname{diag}(9/10,1/2)$ by the finite-dimensional sandwich formula.

**Proposition 3.2 (Failure when the passed image lacks the original expectation).** Let $T:M_2\to M_2\otimes M_2$ be $T(x)=x\otimes I$. Take $B_0=M_2$, $A_0=M_2\otimes 1$ and $\rho=\sigma=\operatorname{diag}(3/5,1/5,1/20,3/20)$ in the product basis. Let $H=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and $\kappa=(H\otimes I)\sigma(H\otimes I)$. The retained algebra has its expectation $\mathrm{id}$, and $T$ is multiplicative. The image $A_0$ lacks a $\sigma$-preserving normal expectation. This noncommuting passed-unitary change takes the intrinsic loss from zero to $(\log 3)/4$ and changes the ordinary Petz map.

Proof. The retained reference $s=r$ has density $S$. The new retained reference has density $HSH=K$. The two phases on the second-factor diagonal entries of $\sigma_t^\sigma(e_{12}\otimes I)$ are $12^{it}$ and $(4/3)^{it}$. They give failure of modular invariance, and Takesaki's theorem rules out the preserving expectation. In each second-factor block, rotating the two diagonal entries $(a,b)$ by $H$ contributes $(a-b)\log(a/b)/2$ to the relative entropy. Applying this to $(3/5,1/20)$ and $(1/5,3/20)$ and then subtracting the analogous retained entropy gives

$$
\frac{11}{40}\log 12 + \frac1{40}\log(4/3)-\frac3{10}\log 4
=\frac14\log 3.
$$

For $I\otimes p$, the original Petz value is $\operatorname{diag}(3/4,1/4)$ and the new value is its Hadamard conjugate $\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix}$. The distinct finite losses also imply distinct strips by the boundary identity in §1.2.

## 4. A positive finite loss in type III with both entropies infinite

**Proposition 4.1 (A noncommuting replacement in type III factors).** There are $\sigma$-finite type III factors $M=N$, a non-idempotent normal UCP $T:N\to M$, and faithful normal states $\rho,\sigma,\kappa$ with faithful pullbacks such that Theorem 1.1 applies. The restricted references do not commute in the passed qubit blocks. Each of the four source and retained Araki entropies against $\sigma$ and $\kappa$ is infinite, and the two intrinsic losses are equal, strictly positive and finite.

Proof. Let $F$ be any $\sigma$-finite type III factor with faithful normal state $\nu$. Set

$$
M=N=B(\ell^2(\mathbb N))\bar\otimes M_2^P\bar\otimes M_2^Q\bar\otimes F,\qquad
T=\mathrm{id}\otimes\mathrm{id}_P\otimes D_Q\otimes\mathrm{id}_F.
$$

Take $A_0=B_0$ to be the diagonal flag algebra tensored with all of $M_2^P$ and the identity on $Q,F$. On flag $n\ge1$, the block states of $\sigma$ have weights $q_n\propto e^{-n}$ and conditional states $S_n\otimes C_n\otimes\nu$. On odd and even flags, respectively, take $S_n=S$ and $\operatorname{diag}(1/5,4/5)$, and take $C_n=I/2$ and $\operatorname{diag}(3/5,2/5)$. The $\sigma$-preserving expectation at flag $n$ sends $X$ to $(\mathrm{id}_P\otimes C_n\otimes\nu)(X_{nn})$, using the density $C_n$ as a state. The retained expectation replaces $C_n$ by $D_*(C_n)$. These are normal expectations preserving their respective faithful states, so both algebras are modularly invariant. The channel passes this common subalgebra in its multiplicative domain.

For any $b>0$ take the passed reference with weights $q'_n\propto q_n(n+1)^b$ and conditional densities $K_n=HS_nH$. Its lift $\kappa$ keeps the original states $C_n,\nu$ off the passed algebra. In particular the conditional $Q$ references satisfy $C_n\ge(2/5)I$ uniformly, as do their depolarized images. The passed replacements do not commute with $S_n$ and the ratio $q'_n/q_n$ is unbounded. Choose $\rho$ with weights $p_n\propto n^{-2}$ and conditional states $S_n\otimes L_n\otimes\nu$, where $L_n=L$ on odd flags and $\operatorname{diag}(2/3,1/3)$ on even flags. The product states and positive flag weights give faithfulness on the full algebra. The pullbacks apply $D_*$ to the $Q$ density in each block and are faithful as well.

By restriction to the flag algebra, each separate Araki entropy is bounded below by the corresponding classical flag entropy. Both classical entropies diverge, since $\log(p_n/q_n)=n-2\log n+O(1)$ and $\log(p_n/q'_n)=n-(2+b)\log n+O(1)$. To evaluate the intrinsic loss, the diagonal flag subspace in standard form reduces the relative modular operators and contains the two physical vectors. In the $n$-th block, the two operators have the common flag scale $q_n/p_n$ or $q'_n/p_n$, and the same passed $P$ factor, given by $\Delta_{S_n,S_n}$ or $\Delta_{K_n,S_n}$. Their $F$ factor is $\Delta_{\nu,\nu}$ at the fixed vector $\xi_\nu$. For either reference the two remaining $Q$ modular operators give a nonnegative defect $R_{Q,n}$. A shared scale $a>0$ multiplies that defect to $a^{-1}R_{Q,n}(\lambda/a)$, leaving its integral invariant. Integrate first in $\lambda$, then over the passed-factor spectral measure of mass one, and then sum using Tonelli. The resulting loss for either reference is

$$
\sum_{n\ge1}p_n
  \big[D(L_n\Vert C_n)-D(D_*L_n\Vert D_*C_n)\big].
$$

Every conditional defect is bounded above by $\log(5/2)$ by the uniform lower bound on $C_n$. It is strictly positive on the odd flags by the strict log-sum inequality for the positive binary transition of $D_*$, since $L_n$ and $C_n$ there are distinct. Hence the total loss is finite and positive. The strip operators and the Petz adjoint also agree by Theorem 1.1.

The uniform spectrum assumption controls finiteness. With the same input densities, take instead $C_n=\operatorname{diag}(1-\delta_n,\delta_n)$ with $\delta_n=e^{-n^2}/2$. Each $C_n$ is faithful. The original conditional relative entropy is at least $n^2/4-\log 2$ because the second input probability is at least $1/4$, and the retained relative entropy is at most $\log 4$ since $D_*C_n\ge I/4$. The same nonnegative sum now diverges, and the replacement still preserves its value in $[0,\infty]$.

## 5. Provenance and verification

Theorem 1.1 follows the supplied note *Reference replacement on a noncommutative subalgebra preserved by a normal channel* (`petz-passed-subalgebra-reference-replacement.txt`, final SHA-256 `11c576b15e11af85d5d0e0f41328ed2899bf7586d733824a45488e172c3f8751`). The independent audit dated 1 December 2026 (`petz-passed-subalgebra-audit-20261201/audit.txt`, SHA-256 `e00d8b05b3ebc197fdf9e593255aca712e3b30333f947fb4808c023c06c41eaa`) records an earlier source digest, checks the strip and Petz arguments, supplies the exact witnesses in §3, and identifies the conditional spectral floor used in the final note and §4. The Mellin proof follows *Exact relative modular boundary identities from resolvent energies* (`modular-resolvent-mellin-boundary-identity.txt`, SHA-256 `83caee01487cb3203eca0ae7edd80dc099f12e52bada122f7faa4ca5e6858fcf`).

Theorem 2.1 follows *Fixed-point classification of reference changes preserving ordinary Petz recovery* (`petz-reference-replacement-fixed-point-classification.txt`, SHA-256 `54074bb8dea599cfe0bda5acfdb3e9a984cc0477a2612aa70ee60fa9be59b717`). Its fixed-algebra and expectation argument was rederived for this companion and its channel restrictions and lift were checked independently of the supplied proof. Exact matrix arithmetic checks the Petz values, the cocycle order, and the resolvent values in §3. The general results use the ordinary proofs given above.

## 追加锚（本行以下为增补区）
