# Finite data and static dissipation in passive metric-graph diffusion

This companion lifts physical finite networks to Kirchhoff diffusion with heat distributed along the edges. It gives exact aliases for prescribed mixed data and the sharp finite-window rate for static inference. The results are ordinary mathematical proofs, with the provenance and independent review recorded in §5. Future corrections and extensions go after the append anchor. [Zero-net control and heat spectral inversion](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md)

## 1. The physical lift and the port observables

Fix $p\ge2$ ports $B$ and $q\ge2$ other vertices $I$, a positive diagonal design mass matrix $M=\operatorname{diag}(m_v)$, a cap $\Lambda>0$, and lift parameters $\tau>0$, $D>4\Lambda$. Consider connected finite networks with positive conductances on their edges and conductance Laplacian $L$. Put $S=M^{-1/2}LM^{-1/2}$ and require $\|S\|\le\Lambda$. The port inclusion is $J$, and $Q=M^{-1/2}J$. Let $M_B$ and $M_I$ be the respective diagonal blocks. For $x>0$ set

$$
R(x)=J^\top(L+xM)^{-1}J=Q^\top(S+xI)^{-1}Q,\qquad K(x)=R(x)^{-1}.
$$

At $x=0$, $K(0)$ is the Schur complement over $L_{II}$. This grounded block is positive definite by the energy identity for vectors extended by zero on the ports. The kernel of $K(0)$ consists of constants. All matrix norms below are operator norms.

**Theorem 1.1 (Exact Kirchhoff diffusion lift).** Replace each network edge by a unit interval of conductivity $c_e$ equal to its conductance, and give it heat capacity density $\tau c_e$. At each vertex $v$ add a unit loop with conductivity $c_v=(Dm_v-L_{vv})/2$ and density $\tau c_v$. The resulting diffusion has positive edge coefficients, a purely edgewise heat capacity measure and total capacity $M_\Gamma=\tau D\sum_v m_v/2$. It is conservative, with continuous temperatures and Kirchhoff flux balance. With $z=\sqrt{\tau s}$, $f(s)=z/\sinh z$ and $h(s)=D(\cosh z-1)$, the port Neumann-to-Dirichlet map and its inverse satisfy

$$
R_\Gamma(s)=f(s)^{-1}R(h(s)),\qquad K_\Gamma(s)=f(s)K(h(s))\qquad(s>0),
$$

and $K_\Gamma(0)=K(0)$. Its port impulse heat matrix is $H_\Gamma(t)=Q^\top\Phi_t(S)Q$ for $t>0$, where, with $\theta(\lambda)=\arccos(1-\lambda/D)$ and $T_b$ the Chebyshev polynomial of degree $b$,

$$
\begin{aligned}
\Phi_t(\lambda)
 &=\frac{2}{D\tau}\sum_{k\in\mathbb Z}\exp\!\left(-\frac{t(\theta(\lambda)+2\pi k)^2}{\tau}\right)\\
 &=\frac{1}{D\sqrt{\pi\tau t}}\left[1+2\sum_{b\ge1} e^{-b^2\tau/(4t)}T_b(1-\lambda/D)\right].
\end{aligned}
$$

For a balanced current $j$ on the ports, the ordinary steady dissipation is $j^\top K(0)^\dagger j$ and the equilibrium dissipation for unit total probability is

$$
\mathcal E_\Gamma(j)=M_\Gamma j^\top K(0)^\dagger j.
$$

Here $K(0)^\dagger$ inverts $K(0)$ on the Euclidean balanced subspace $\mathbf 1_B^\perp$ and vanishes on constants.

*Proof.* The bound $L_{vv}\le\Lambda m_v$ gives positive loop coefficients. Summing the degree contributions gives $2\sum_e c_e+2\sum_v c_v=D\sum_v m_v$. A loop can equivalently be represented by a triangle of three length-$1/3$ intervals with the same coefficients. The new degree-two vertices impose continuity of temperature and flux, so this subdivision preserves the form. The counts $p,q$ refer to the design vertices before subdivision.

On the Hilbert space with measure $\tau c_e\,dx$ along each interval, use energy $\sum_e\int c_e|u'_e|^2\,dx$ on continuous edgewise $H^1$ functions. Density follows from interior test functions and closedness from the interval trace inequality. Testing the operator equation first in edge interiors and then with arbitrary common vertex values yields the nonnegative operator $A=-\tau^{-1}d^2/dx^2$ with Kirchhoff conditions. Truncation to $[0,1]$ preserves the form domain and decreases the energy. This gives a Markov semigroup, conservative because $A\mathbf 1=0$.

A port current $i$ at shift $s>0$ acts on a test temperature $u$ by $i^\top J^\top u|_{B\cup I}$. An interval of length $\ell$ and conductivity $c$ contributes the conormal matrix with diagonal $cz\coth(\ell z)$ and off-diagonal $-cz\,\operatorname{csch}(\ell z)$. Indeed the temperature with endpoint values $X,Y$ is $[X\sinh(z(\ell-x))+Y\sinh(zx)]/\sinh(\ell z)$, and the current entering the network is the outward conormal of the interval. On a unit loop the endpoint values coincide, so its contribution is $2c_v f(s)(\cosh z-1)$ on the vertex diagonal. The off-diagonals of the full vertex matrix equal those of $f(s)L$, and its extra diagonal is $f(s)(\cosh z-1)(L_{vv}+2c_v)$. The full matrix is therefore $f(s)(L+h(s)M)$. Inversion at the ports proves the response formulas. At DC the edges have affine temperature and the loops have constant temperature. Equivalently $f(0)=1$ and $h(0)=0$ by continuity. The function $h$ maps $[0,\infty)$ bijectively onto itself and has strictly positive derivative, with $h'(0)=D\tau/2$.

Write $C_B$ for port evaluation and $U=C_B(A+1)^{-1/2}$, which is bounded by the trace inequality. The impulse matrix $U(A+1)e^{-tA}U^\ast$ has Laplace transform $U(A+1)(A+s)^{-1}U^\ast=R_\Gamma(s)$ by the spectral theorem and the loaded form equation. Tonelli applies to diagonal quadratic pairings and polarization gives the full matrix. To identify the scalar transform, periodize $(z^2+\theta^2)^{-1}$ with period $2\pi$. Its Fourier coefficients are $e^{-z|b|}/(2z)$, so summing yields $\sum_k[z^2+(\theta+2\pi k)^2]^{-1}=\sinh z/[2z(\cosh z-\cos\theta)]$. Thus the first series for $\Phi_t$ transforms to $f(s)^{-1}/(h(s)+\lambda)$, including at $\lambda=0$. The spectral theorem for $S$ and uniqueness of the Laplace transform give the stated heat matrix. Periodizing the Gaussian gives the second series. The Chebyshev recurrence bounds growth geometrically on each compact complex $\lambda$ set, so the series is entire in $\lambda$ for each $t>0$. The leading term of the port matrix is $Q^\top Q/(D\sqrt{\pi\tau t})$, common to all lifts with the fixed parameters.

The steady solution with a balanced load exists modulo constants. Its current minimizes $\sum_e\int |j_e|^2/c_e\,dx$ among edge currents with zero interior divergence and vertex divergence $(j,0)$. Indeed the cross term with a perturbation of zero divergence vanishes by integration by parts. The minimum is the pairing of $j$ with its port temperature, $j^\top K(0)^\dagger j$. The equilibrium density relative to heat capacity is $1/M_\Gamma$, giving edge mobility $c_e/M_\Gamma$ and hence the stated equilibrium quadratic. Equivalently, for balanced $j$, $j^\top K(0)^\dagger j=j^\top Q^\top S^\dagger Qj$, since $Qj$ is orthogonal to $M^{1/2}\mathbf 1$.

## 2. Prescribed mixed aliases

**Theorem 2.1 (Exact prescribed heat samples and positive-shift jets).** Fix the parameters of §1 and a nonzero $j\in\mathbf 1_B^\perp$. Prescribe distinct positive heat ages $t_i$ and distinct positive Laplace shifts $s_l$ with integer multiplicities $k_l\ge1$. If the number of ages plus $\sum_l k_l$ is at most $2q-2$, two lifts on the same positive complete-network topology have identical full port heat matrices at each $t_i$ and identical full jets of both $R_\Gamma$ and $K_\Gamma$ through order $k_l-1$ at each $s_l$. The two lifts have the same total capacity, different DC admittances, and strictly different steady and equilibrium dissipations for the prescribed $j$. Their coefficients can be confined to a compact positive box about a common reference. For a frequency-only schedule the result also holds when the measured ports are exactly all degree-one vertices, obtained by attaching common leads.

*Proof.* Put $m=2q-1$. Use rows $\Phi_{t_i}(\lambda)$ and $(\lambda+h(s_l))^{-b}$ for $1\le b\le k_l$. Pad to $m-1$ rows with distinct positive heat ages and include the constant row $1$. Augment these $m$ rows with $1/\lambda$. All $m+1$ functions are linearly independent on any open subinterval of $(0,\Lambda)$. Meromorphic continuation and the principal parts at zero and the distinct negative shifts eliminate the rational rows. Substituting $\lambda=D(1-\cos\theta)$ into the remaining relation, the nonconstant Fourier coefficients from Theorem 1.1 are linear combinations of $e^{-b^2\tau/(4t_i)}$. Divide by the term with largest $t_i$ and let $b\to\infty$, then repeat. Every heat coefficient vanishes, and the constant coefficient follows.

The Wronskians of the original and augmented rows are nonzero analytic functions. To see this for an independent analytic family, eliminate Taylor coefficients at any interior base point to find a basis with distinct finite vanishing orders. The leading coefficient of its Wronskian is a product of nonzero leading coefficients times a Vandermonde on these orders. Choose $\lambda_0\in(0,\Lambda)$ where both Wronskians are nonzero. At the $2q$ nodes $\lambda_i=\lambda_0+i\delta$, $0\le i\le m$, all ordered maximal minors of the original row matrix have the same sign for small $\delta>0$. In the Taylor expansion of any $m$-column minor the leading term is the Wronskian times the positive Vandermonde on the retained indices, times $\delta^{m(m-1)/2}/\prod_{b=0}^{m-1} b!$. The augmented square matrix has nonzero determinant by the same expansion. Thus the signed cofactors of the original rows alternate, annihilate those rows and pair nontrivially with $1/\lambda$. The constant row equalizes their two sign masses. Normalizing gives probability laws $\mu_+,\mu_-$ with $q$ nodes each.

Let $w=M^{1/2}\mathbf 1/\|M^{1/2}\mathbf 1\|$, $v=Qj/\|Qj\|$, and let $F$ be the space of vectors supported on $I$ and orthogonal to $M_I^{1/2}\mathbf 1_I$ there. On the $q$-dimensional space $W=\operatorname{span}(v)\oplus F\subset w^\perp$, realize $\mu_\pm$ as spectral laws at $v$. Choose the orthonormal eigenbases so that the coordinates of $v$ are the square roots of the respective masses. On $W^\perp$ take both $S_\pm$ equal to $\lambda_0(I-ww^\top)$. The deviations on $W$ have norm at most $m\delta$, which can be made smaller than $\lambda_0\min_{u\ne v}w_u w_v$, the off-diagonal margin of the reference matrix. Both matrices kill $w$. Thus $M^{1/2}S_\pm M^{1/2}$ are strictly positive complete-graph Laplacians with normalized spectral cap $\Lambda$. Their edge and loop coefficients approach the common positive reference as $\delta\downarrow0$.

The projection onto $W$ of every port vector in the range of $Q$ lies along $v$. The difference of $Q^\top g(S_\pm)Q$ is therefore $(Q^\top v)(Q^\top v)^\top\int g\,d(\mu_+-\mu_-)$. This proves full heat equality and equality of the resolvent jets in the variable $x=h(s)$. The analytic scalar $f^{-1}$ and the change of variable $h$ preserve contact order at positive shifts. The inverse-difference identity transfers the equality to $K_\Gamma$. The DC dissipation gap is $\|Qj\|^2|\int\lambda^{-1}\,d(\mu_+-\mu_-)|>0$ before the common capacity factor. Since both static kernels are constants, the DC admittances differ as well.

For the frequency-only statement attach one lead to each old port, with positive length, conductivity and capacity density, using the same lead in both members at each port. Write $A_\ell(s)$ and $B_\ell(s)$ for the diagonal matrices of positive diagonal and absolute off-diagonal entries of the lead conormal matrices. Eliminating the old ports gives the new admittance

$$
A_\ell-B_\ell(K_\Gamma+A_\ell)^{-1}B_\ell .
$$

The inverse is analytic near each $s_l>0$ by positivity. This preserves all the specified jets, also for the inverse response. The free ends are exactly the degree-one vertices. Current $j_i$ must traverse lead $i$, adding the common term $\sum_i (\ell_i/c_i)j_i^2$ to ordinary dissipation. The augmented capacity is common, so the equilibrium gap survives.

With a common conditional noise law, exact equality also gives identical data laws for adaptive choices confined to the matched menu. For either target, the triangle inequality under that law gives worst-case expected error at least half the gap, attained on this two-model class by the midpoint. Matching is specific to the predeclared menu. The sharp noisy adaptive result for unrestricted time choices inside a window is given next. Exact aliases for arbitrary new transcript-dependent queries and mixed heat-age aliases at lead tips remain open here. On the lifted class the exact heat curve on any open positive-time interval determines the static admittance by analyticity in time, the Laplace transform and the limit $s\downarrow0$.

## 3. Sharp rates with a finite observation window

**Theorem 3.1 (Sharp static inference from heat at the original ports).** Keep $p,q,M,\Lambda,D,\tau$ fixed and allow all connected positive networks in the lifted class of §1. Let $T\ge1$, $r=2q-3$, and

$$
\mathcal R(\epsilon,T)=\max\!\left\{\sqrt{\epsilon},\left(\frac{\epsilon}{T^r}\right)^{1/(r+2)}\right\}.
$$

For sufficiently small $\epsilon$, the deterministic minimax operator-norm error for $K_\Gamma(0)$ from a whole heat curve with uniform operator-norm error at most $\epsilon$ on $(0,T]$ is comparable to $\mathcal R(\epsilon,T)$. For $n$ scalar probes $u^\top H_\Gamma(t)v$ with $\|u\|,\|v\|\le1$ and independent $N(0,\sigma^2)$ noise of fixed known $\sigma>0$, the minimax expected operator-norm error is comparable to $\mathcal R(\sigma/\sqrt n,T)$ for sufficiently large $n$. Probe ages and directions may be randomized and adaptive. The constants are uniform in $T$.

For each nonzero balanced $j$, the same lower rates hold for $\mathcal E_\Gamma(j)$ on the full class. The upper rates for this scalar target hold on a subclass with $K_\Gamma(0)|_{\mathbf 1_B^\perp}\succeq\kappa I$ for a fixed $\kappa>0$. The lower construction lies in such a subclass for some $\kappa$ fixed throughout the construction, so the rates are sharp there and for any weaker fixed coercivity threshold. The crossover is $T$ of order $\epsilon^{-1/2}$, or $n^{1/4}$ at fixed $\sigma$.

*Lower bound.* Use the archived growing-horizon network pair with the same masses and the spaces and vectors $w,v,F$ of §2. Let $P_B$ be the projection onto the supported mass-normalized port contrasts, and fix a unit $\eta\in F$. Choose $r+1=2q-2$ distinct positive numbers $y_i$ tightly clustered about $c_0>0$. Alternating barycentric weights $b_i=\prod_{k\ne i}(y_i-y_k)^{-1}$ give two $(q-1)$-point laws $\nu_\pm$ after normalization of the two sign parts. Lagrange interpolation gives equal moments through degree $r-1$. Partial fractions give a fixed $C_0\ne0$ with

$$
\int\frac{d(\nu_+-\nu_-)(y)}{x+ay}
 =\frac{C_0 a^r}{\prod_i(x+ay_i)}\qquad (a>0,\ x\ge0).
$$

Realize $\nu_\pm$ at $\eta$ on $F$ by positive symmetric $D_\pm$. For fixed $\beta\in(0,\Lambda)$, sufficiently small fixed $\gamma>0$, and small $a>0$, use

$$
S_\pm(a)=ac_0(I-ww^\top)+\beta P_B-a\gamma(v\eta^\top+\eta v^\top)+a(D_\pm-c_0 I_F).
$$

Extend the last term by zero on $F^\perp$. The $\beta P_B$ term has nonpositive off-diagonals and the last two terms have norm less than $ac_0\min_{u\ne v}w_u w_v$ for small enough coupling and cluster width. Both matrices kill $w$, so the congruences by $M^{1/2}$ produce strictly positive complete-network Laplacians. The spectral cap follows by taking $a$ small. The only varying reducing block is the restriction $G_\pm$ to $W$, with port coordinate $\beta+ac_0$, coupling $-a\gamma\eta$, and hidden block $aD_\pm$. Its DC Schur coefficient is

$$
k_\pm=\beta+a\left(c_0-\gamma^2\int y^{-1}\,d\nu_\pm(y)\right).
$$

All other normalized port contrasts have static response $\beta+ac_0$ and the normalized port constant has response zero. These statements follow by minimizing independently on the reducing spaces, using a constant extension for the constant port direction. The reciprocal moments differ by the partial-fraction identity at zero. Hence $|k_+-k_-|\asymp a$. Congruence by the fixed $M_B^{1/2}$ gives a norm gap of order $a$ and common positive static coercivity on $\mathbf 1_B^\perp$. Since $\mathcal E_{\Gamma,\pm}(j)=M_\Gamma\|Qj\|^2/k_\pm$ and $k_\pm\to\beta>0$, the equilibrium gap is also of order $a$.

Use the lift of §1 on these very networks. Cofactors give the scalar resolvents at $v$ as $\det(xI+aD_\pm)/\det(xI+G_\pm)$. Subtracting the inverses of the scalar Schur coefficients and using the partial-fraction identity cancels the hidden determinants. The difference is

$$
\frac{C_0\gamma^2 a^{r+2}}{\det(xI+G_+)\det(xI+G_-)} .
$$

The $2q$ linear denominator factors are distinct because the left side has at most simple poles and the numerator is a nonzero constant. Their rates $\rho_1<\cdots<\rho_{2q}$ comprise two fast rates above $\beta/2$ and $2q-2$ slow rates in $[c a,C a]$ for fixed $c,C>0$. Weyl's estimate gives the upper bound on the slow rates and the fast lower bound by comparison with $\operatorname{diag}(\beta,0,\ldots,0)$. Absorbing the coupling with $\beta/2$ on the port and an $O(a^2)$ loss on the uniformly positive $aD_\pm$ gives $G_\pm\succeq c a I$.

By residues, the difference of the two $v$ pairings of any spectral function $g$ equals a fixed signed constant times $a^{r+2}[\rho_1,\ldots,\rho_{2q}]g$. Apply the divided-difference recursion twice. The diameter in either recursion is bounded below by a fixed positive constant because deleting at most one endpoint leaves at least one slow and one fast rate. The resulting differences have order $r$, so the pairing is bounded by $C a^{r+2}\sup_{ca\le\lambda\le\Lambda}|g^{(r)}(\lambda)|$.

For $g=\Phi_t$ this derivative is bounded by $C\min\{(1+t)^r,a^{-r}\}$ for all $t>0$ and $0<a\le a_0\le1$. For $0<t\le1$, subtract the common singular term in the Chebyshev series. On $|\lambda|\le D/2$ one can use $\theta=\pm2\arcsin\sqrt{\lambda/(2D)}$, with $|\theta|\le\pi/3$ by the absolutely convergent arcsine series. Each $\cos(b\theta)$ is a polynomial and is bounded by $e^{b\pi/3}$. In the remainder, half of the Gaussian factor absorbs $t^{-1/2}$ uniformly for $b\ge1$, and the other half is summably bounded at $t=1$. Cauchy's estimates bound the derivatives on $[0,\Lambda]$. For $t\ge1$, pair images $k,-k$ in the sum for $\Phi_t$. Each pair is even in $\theta$ and analytic in $\lambda$ on that disk. For $k\ge1$, $\operatorname{Re}((2\pi k\pm\theta)^2)\ge c_1 k^2$, so the sum of the nonprincipal images and each fixed derivative is $O(e^{-c_2 t})$ on $[0,\Lambda]$, for positive constants $c_1,c_2$. The principal image has exponent $-t\phi(\lambda)$ with $\phi(\lambda)=\theta(\lambda)^2/\tau$ analytic, with bounded derivatives on that interval, and $\phi(\lambda)\ge c_3\lambda$. For order $r\ge1$ its derivatives are sums bounded by $C t^b e^{-c_3 t\lambda}$, $1\le b\le r$. These are bounded both by $C(1+t)^r$ and, on $\lambda\ge ca$, by $C a^{-r}$. The estimates give

$$
\sup_{0<t\le T}\|H_{\Gamma,+}(t)-H_{\Gamma,-}(t)\|
   \le C a^{r+2}\min(T^r,a^{-r})=C a^2\min\{1,(aT)^r\}.
$$

For $T\le\epsilon^{-1/2}$ choose $a$ a small fixed multiple of $(\epsilon/T^r)^{1/(r+2)}$. Then $aT\le1$. Above the crossover choose $a$ a small multiple of $\sqrt\epsilon$. The midpoint curve is admissible for both models and gives a worst-case error at least half the target gap. For Gaussian probing set $\epsilon=\sigma/\sqrt n$. Given any common history, the action kernel cancels and the conditional mean gap is bounded by the same uniform heat discrepancy. Sequential Gaussian relative entropy is at most $n$ times its square divided by $2\sigma^2$. Choosing the constant in $a$ small gives relative entropy at most $1/8$ and total variation at most $1/4$. Testing by the nearer target then gives maximum expected error at least $3/16$ of the target gap. This applies to randomized adaptive sampling at arbitrarily early or late allowed ages.

*Upper bound.* The following argument uses the actual continuum heat of Theorem 1.1. Let $N=2(p+q)$ and for two lifts write $\mathcal L(g)=Q^\top[g(S)-g(S')]Q$. It is a signed matrix spectral functional on at most $N$ nodes in $[0,\Lambda]$, with $\mathcal L(1)=0$.

Choose finitely many fixed ages in $(0,1]$ so that a bound $e$ on their heat discrepancies implies

$$
\|\mathcal L(g)\|\le C e\,\|g\|_{C^{N-1}[0,\Lambda]}.
$$

Indeed, in this function norm the closed linear span of $1$ and $\psi_t=(D\sqrt{\pi\tau t}\,\Phi_t-1)/2$ contains every polynomial $T_b(1-\lambda/D)$. In the induction step, subtract terms of index below $b$ from the series for $\psi_t$, multiply by $e^{b^2\tau/(4t)}$ and let $t\downarrow0$. Derivatives of each fixed order have geometric bounds in the polynomial degree by the Chebyshev recurrence and Cauchy's estimates on a fixed complex neighborhood, and the Gaussian decay makes all higher terms tend to zero. The polynomials span each finite degree space. Choose finite linear combinations approximating the monomials through degree $N-1$ to a small fixed $\delta$, and use the combined list of ages. At the joint spectral nodes, pad with distinct points to reach $N$ nodes and take Newton interpolants of the approximation errors. A divided difference of order $j$ has absolute value at most the sup norm of the $j$th derivative divided by $j!$. The Newton basis products have uniformly bounded monomial coefficients on this fixed range of nodes. The interpolants of the approximating combinations thus have a coefficient matrix within $C\delta$ of the identity. Invert it to bound each $\|\mathcal L(\lambda^k)\|$ by $Ce$. Interpolating an arbitrary $g$ with the same coefficient estimate proves the claim, without requiring separated spectral nodes. For $g(\lambda)=\lambda$ this controls the difference of the physical port blocks $L_{BB}$ by fixed congruence.

Write $\Phi_t=(2/(D\tau))e^{-t\phi}+W_t$, where $\phi$ is the principal exponent rate above. The preceding series estimates hold in $C^{N-1}$. For $t\le1$ the remainder $W_t$ has bounded norm after subtracting the common singular scalar, and for $t\ge1$ its norm is $O(e^{-c_2t})$. Hence $\|\mathcal L(W_t)\|\le Ce$ at every positive time, with exponential decay for $t\ge1$. Set $T_0=\min(T,\epsilon^{-1/2})$ and $\Delta=T_0/(N-1)$. If $e$ bounds the discrepancies also at $k\Delta$ for $1\le k\le N-1$, it bounds $\|\mathcal L(e^{-k\Delta\phi})\|$ up to a constant, with the $k=0$ functional zero. On the joint spectral nodes push forward to $\eta=e^{-\Delta\phi(\lambda)}$. For $t\ge T_0$, the function $\eta^{t/\Delta}$ has derivatives through degree $N-1$ on $[0,1]$ bounded in order $j$ by $(t/\Delta)^j$. Interpolating it in $\eta$ and using the monomial bounds gives

$$
\|\mathcal L(\Phi_t)\|\le Ce(1+t/T_0)^{N-1}\qquad(t\ge T_0).
$$

Take $d=2q-2$ fixed distinct $\alpha_l\ge1$, $x_l=\alpha_l/T_0$, and $s_l=h^{-1}(x_l)$. The products $s_lT_0$ stay in a compact positive interval by $h'(0)>0$ and continuity. Include in the tuple the $d$ normalized integrals $T_0^{-1}\int_0^{T_0} e^{-s_l t}H_\Gamma(t)\,dt$. If their discrepancies are also at most $e$, the tail bound gives $\|R_\Gamma(s_l)-R'_\Gamma(s_l)\|\le CeT_0$. The transfer formula, $R(x_l)\succeq M_B^{-1}/(\Lambda+x_l)$, and the inverse-difference identity give finite admittance differences $O(eT_0)$ at $x_l$.

For the final extrapolation put $A_B=L_{BB}$, $C=-L_{BI}M_I^{-1/2}$ and $E=M_I^{-1/2}L_{II}M_I^{-1/2}$. The grounded response is $F(x)=C(E+xI)^{-1}C^\top$ and $K(x)=A_B+xM_B-F(x)$. On the nonnegative cone define $P(b)=bb^\top/(\mathbf 1^\top b)$ with $P(0)=0$. The derivative away from zero has operator bound $2+\sqrt p$ on Euclidean increments by $\|b\|\le\mathbf 1^\top b$, so continuity gives Lipschitz control on the entire cone. The grounded inverse is entrywise nonnegative by the maximum principle. Thus $F(x)\mathbf1\ge0$. With $V$ an isometry onto $(C^\top\mathbf 1)^\perp$ in the hidden coordinates,

$$
G(x)=F(x)-P(F(x)\mathbf1)
   = CV(V^\top EV+xI)^{-1}V^\top C^\top .
$$

In fact, writing $U_x=(E+xI)^{-1}$ and $b_0=C^\top\mathbf 1\ne0$, the rank-one subtraction from $U_x$ along $U_xb_0$ kills $b_0$ and sends $(E+xI)V$ to $V$. Symmetry and these actions characterize $V(V^\top EV+xI)^{-1}V^\top$. The row sums of $L$ give $F(0)\mathbf1=A_B\mathbf1$ and $U_x b_0\le M_I^{1/2}\mathbf 1_I$ entrywise, by applying $U_x$ to $E M_I^{1/2}\mathbf 1_I=b_0$. Also $U_xb_0\ge0$. Every column of the entrywise nonnegative $U_xC^\top$ is bounded by $U_xb_0$. This bounds the norm of $F'(x)=-CU_x^2C^\top$ uniformly, so $G$ has uniform $O(x)$ static bias by Lipschitz continuity of $P$. At zero $K(0)=A_B-P(A_B\mathbf1)-G(0)$.

The difference of the two models' $G$ matrices is a matrix polynomial of degree at most $d-1$ divided by a product of $d$ factors $x+\lambda$ from their $(q-1)$-dimensional compressed grounded spectra. At the sampled $x_l$, these differences are $O(eT_0)$ by the bounds for $K$, $A_B$, and $P$. Interpolate the numerator in $T_0x$. The Lagrange basis is bounded for $0<x\le1/T_0$ and each denominator factor obeys $(x_l+\lambda)/(x+\lambda)\le x_l/x$. Consequently

$$
\|K(0)-K'(0)\|\le C\left[e+x+eT_0(T_0x)^{-d}\right],\qquad 0<x\le 1/T_0 .
$$

The deterministic data control the entire tuple with error at most $\epsilon$. Choose any fit within $O(\epsilon)$ of the tuple and set $x=(\epsilon T_0^{1-d})^{1/(d+1)}$. This is at most $1/T_0$ because $\epsilon T_0^2\le1$. The bound with $e=O(\epsilon)$ is $O(\mathcal R(\epsilon,T))$. Inversion on $\mathbf 1_B^\perp$ with lower bound $\kappa$ gives the dissipation rate there by the inverse-difference identity.

In the Gaussian experiment divide the budget among finitely many blocks for coordinate pairings of the two age schedules and of each normalized integral. Estimate each point value by repeated probes. For an integral, use independent uniform ages in $(0,T_0]$. Subtract the known matrix $\Phi_t(0)Q^\top Q$ in the observed coordinate, average weighted observations with weights $e^{-s_l t}$, and restore the known integral of the subtracted term. The cleaned signal is uniformly bounded by the Chebyshev series at early times and the image sum at late times. Each expected tuple error is therefore $O((1+\sigma)/\sqrt n)$ uniformly in $T$. Choose the first model in a countable dense parameter subset whose tuple discrepancy is within $\epsilon$ of the infimum. The tuple is continuous in the finite parameters, including its integrals by the uniform bound after subtraction, and this selection is measurable. For fixed $\sigma$ the expected pairwise discrepancy $e$ with the true tuple is $O(\epsilon)$ for $\epsilon=\sigma/\sqrt n$. The bound is linear in $e$ at the same deterministic $x$. For dissipation choose the dense subset in the statically coercive class and use bounded inversion there. The estimator uses only ages in $(0,T]$ and its choice of ages is nonadaptive. In particular the square-root deterministic modulus and the $n^{-1/4}$ Gaussian rate at fixed $\sigma$ also hold with an unrestricted observation horizon.

## 4. Exact two-port check and scope

For $p=q=2$, $M=I$, $\tau=1$, $D=8$, $\Lambda=3/2$ use the four rates $\lambda_i=1+i/100$, $0\le i\le3$. The two laws come from normalized sign parts of the residues of $(x-2)(x-16/3)/\prod_i(x+\lambda_i)$. For a law $\mu$ the orthonormal port mean and contrast entries of $R(x)$ are $(1/x+1/(1+x))/2$ and $\int (x+\lambda)^{-1}d\mu(\lambda)$. The shifts $(\log 2)^2$ and $(\log 3)^2$ transform to $2$ and $16/3$. The archived standard-library `replay.py` verifies all six ordinary edge and four loop conductivities are positive in both models. At those shifts $\sqrt{s}R_\Gamma(s)=\sinh(\sqrt s) R(h(s))$, so both entries are rational. Their shared diagonal pairs at the two shifts are $(5/16,95225/382806)$ and $(35/152,13400/63801)$. At $j=(1,-1)$ the ordinary steady gap is $160000/101549435859$. The equilibrium gap is $2560000/101549435859$ since $M_\Gamma=16$. These rational checks concern this fixture. The proofs above give the general continuum statements.

The leads preserve positive-frequency jets. The sharp heat-window result uses the original design ports of the equilateral lift, with the lift parameters known. Its lower family has fixed topology and common positive diffusivity, with some conductivities and capacities tending to zero. The compact positive box in Theorem 2.1 concerns exact prescribed aliases. Uniform sharp rates over a uniformly positive coefficient box, sharp rates at lead tips, and finite-data inverse recovery within metric trees remain outside the results. The dissipation reported here is the steady equilibrium quadratic. A loop mode $\sin(2\pi kx)$ for a positive integer $k$, extended by zero off its unit loop, vanishes at all ports and has cancelling endpoint fluxes. These invisible modes persist with the leads attached.

## 5. Sources and independent review

The companion was composed by Codex from the archived ordinary proof `boundary-pde-theory-20261201/proof.txt` (SHA-256 `1d174ac2570ba28c86f5b78351c7d6ee6d29e54c05db397920e3984b4e1edf39`) and exact replay `boundary-pde-theory-20261201/replay.py` (SHA-256 `25364c7e6e952c16f4f6855fa8e7f73d6fab6d23c01a65d61f61c8c1c81ace0e`). The independent ordinary mathematical review `metric-diffusion-audit-20261201/audit.txt` (SHA-256 `e5d6a65509a185e18ea05c354b966d934d9518aece4aeebf6a76876fff2b62d5`) approved the lift, aliases and finite-window lower bound. Its §4 proves the finite-window upper argument used in Theorem 3.1 for both experiments. The review also ran high-precision mixed-data and lead checks, and the exact rational replay passed again for publication. Formal coverage and research priority remain outstanding.

The finite antecedents are the positive complete-network alias realization and prescribed resolvent design in §§19–21 of the companion volume, and the original archive proof `port-kron-growing-horizon-20261122/proof.txt` (SHA-256 `0fcf1ed169eae9091a3be824f0d7c9deb66f8d2a97e31381a6f1e5cb81f35a2f`). The latter supplies the physical lower pair and the rank-reduced grounded interpolation. In the continuum the heat is $Q^\top\Phi_t(S)Q$, so the divided differences in the lower bound and the Chebyshev short-age and principal-image tail arguments in the upper bound handle this different heat function directly. The equilibrium target comes from §§1, 3–5 of `kron-logmean-transport-decision-20261123/proof.txt`. [Finite spectral companion](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md)

The finite Schur complement is the Kron reduction of Dörfler and Bullo, arXiv:1102.2950v1, §2.1 and Lemma 2.1. Post, arXiv:0712.1501v2, Lemma 5.5 and Theorem 5.7, gives the equilateral Weyl function and spectral parameter $1-\cos\sqrt\lambda$. The weighted conductivity identity and its inverse-data consequences are derived here. [Dörfler–Bullo](https://arxiv.org/pdf/1102.2950v1) · [Post](https://arxiv.org/pdf/0712.1501v2)

Avdonin, Mikhaylov and Nurtazina, arXiv:2505.07466v1, §1 pp. 1–2, credit Avdonin and Kurasov with uniqueness of a quantum tree from the reduced Titchmarsh–Weyl matrix function on all but one leaf or the reduced wave response operator over an interval of exact controllability. Section 2, equations (2.1)–(2.12), specifies the Schrödinger boundary derivative matrix and the wave Dirichlet-to-Neumann operator acting on time-dependent inputs. Sections 3–4 give the leaf-peeling step. The examples here have cycles even with every leaf measured, and the data consist of finite diffusion samples. Avdonin and Bell's publisher abstract concerns recovery of distributed membrane conductance in a cable equation on a tree, whereas the coefficients varied here are longitudinal conductivity and heat capacity. [Leaf-peeling primary paper](https://arxiv.org/pdf/2505.07466v1) · [Avdonin–Kurasov](https://doi.org/10.3934/ipi.2008.2.1) · [Avdonin–Bell](https://doi.org/10.3934/ipi.2015.9.645)

## 追加锚（本行以下为增补区）

## 6. Mixed heat and resolvent data at every lead tip

**Theorem 6.1 (Exact mixed data at all degree-one tips).** Fix $p,q,M,\Lambda,\tau$ and a nonzero balanced port current $j$ as in §§1–2. Fix $D_0>4\Lambda$ and $\kappa>0$. Prescribe distinct positive heat ages $t_i$ and distinct positive Laplace shifts $s_l$ with integer multiplicities $k_l\ge1$. Suppose the number of ages plus $\sum_l k_l$ is at most $2q-2$.

There is a pair of zero-lead aliases of Theorem 2.1 with lift parameter $D_0$ and, for every sufficiently small common length $\ell>0$, a pair of its continuations. Each continuation is a lift of a positive complete network with normalized core spectral cap $\Lambda$, with one length-$\ell$ lead from each old port $i\in B$ of conductivity $\kappa m_i$ and heat capacity density $\tau\kappa m_i$. The lead tips are precisely all the degree-one vertices. At those tips the two graphs have equal full impulse heat matrices at each $t_i$ and equal full jets, through order $k_l-1$ at each $s_l$, of both the Neumann-to-Dirichlet response and the Dirichlet-to-Neumann admittance.

The graphs at each length have the same topology and edge lengths. All conductivities and heat capacity densities for both graphs lie in a fixed compact subset of $(0,\infty)$. The common diffusivity is $1/\tau$ and the total heat capacity is $C_\ast=\tau D_0\sum_v m_v/2$ for both graphs and all lengths. Their DC admittances differ. The signed difference of their ordinary DC dissipations at the prescribed physical current $j$ is the same nonzero number as for the zero-lead pair. The signed equilibrium-normalized difference is $C_\ast$ times that number.

*Proof.* Let $Q=M^{-1/2}J$, $w=M^{1/2}\mathbf 1/\|M^{1/2}\mathbf 1\|$ and $v=Qj/\|Qj\|$. The space $W=\operatorname{span}(v)\oplus F$ of §2 has dimension $q$ and lies in $w^\perp$. Here $F$ consists of the vectors supported on the hidden vertices and orthogonal to $w$. For a probability law $\mu=\sum_{a=1}^q\alpha_a\delta_{\lambda_a}$ with positive weights, realize $\mu$ as the spectral law at $v$ of the restriction of $S$ to $W$. In a fixed orthonormal basis starting at $v$, put $b=(\sqrt{\alpha_a})_a$. The orthogonal reflection with normal $b-e_1$ sends $b$ to $e_1$. Its columns give eigenvectors with eigenvalues $\lambda_a$ and first coordinates $\sqrt{\alpha_a}$. The reflection is smooth in the weights since $b\ne e_1$. On $W^\perp$ take the common operator $\lambda_0(I-ww^\top)$, where $\lambda_0\in(0,\Lambda)$ is chosen below. The resulting $S$ kills $w$. Since its difference from $\lambda_0(I-ww^\top)$ has norm $\max_a|\lambda_a-\lambda_0|$, placing the atoms strictly within $\lambda_0\min_{u\ne v} w_u w_v$ of $\lambda_0$ makes all off-diagonals negative. The mass congruence gives the positive complete-graph Laplacian $L=M^{1/2}SM^{1/2}$.

Use the conductivity $-L_{uv}$ on each unit core edge and $(D_\ell m_v-L_{vv})/2$ on the unit loop at vertex $v$, with heat capacity density $\tau$ times conductivity and with

$$
D_\ell=D_0-2\kappa\ell\,\frac{\sum_{i\in B}m_i}{\sum_v m_v}.
$$

For small $\ell$ this exceeds $4\Lambda$. By Theorem 1.1 the core capacity is $\tau D_\ell\sum_v m_v/2$. The lead capacities add $\tau\kappa\ell\sum_{i\in B}m_i$, giving exactly $C_\ast$. Each old vertex has degree at least $p+q-1\ge3$. Representing each loop by three length-$1/3$ intervals adds only degree-two vertices and preserves the form. The augmented form has continuous edgewise $H^1$ domain and uses the energy and heat capacity of Theorem 1.1 on all intervals.

*Response at the tips.* Normalize temperatures by $M_B^{1/2}$ and currents by $M_B^{-1/2}$, so any physical response matrix $R$ becomes $\widehat R=M_B^{1/2}RM_B^{1/2}$. With the principal $z=\sqrt{\tau s}$, $f(s)=z/\sinh z$ and $h_\ell(s)=D_\ell(\cosh z-1)$, the core response at the old ports is

$$
N=f(s)^{-1}J^\top(S+h_\ell(s)I)^{-1}J.
$$

These formulas from Theorem 1.1 hold off the nonpositive real axis by analytic continuation. With $e=J^\top v$, the projection of $Jx$ onto $W$ is $(e^\top x)v$. Thus $e$ is a unit vector, the block of $N$ on $e^\perp$ is common to all $\mu$, and the scalar block on $e$ is

$$
n=f(s)^{-1}\sum_{a=1}^q\frac{\alpha_a}{\lambda_a+h_\ell(s)}.
$$

The normalized lead conormal matrix has diagonal $\kappa z\coth(\ell z)$ and off-diagonal $-\kappa z\,\operatorname{csch}(\ell z)$. Set

$$
a_\ell=\operatorname{sech}(\ell z),\qquad
b_\ell=\frac{\tanh(\ell z)}{\kappa z},\qquad d_\ell=\kappa z\tanh(\ell z).
$$

For old temperatures $X$, tip temperatures $Y$ and applied tip current $I_{\rm tip}$, the tip equation gives $Y=b_\ell I_{\rm tip}+a_\ell X$, and the lead delivers $a_\ell I_{\rm tip}-d_\ell X$ to the core. The tip response is

$$
\widehat R_{\rm tip}=b_\ell I_p+a_\ell^2 T,\qquad T=N(I_p+d_\ell N)^{-1}. \tag{6.1}
$$

A kernel vector of $I_p+d_\ell N$ would give a homogeneous solution on the augmented graph with that old-port trace and zero tip load. Sectorial coercivity of the form gives uniqueness off the nonpositive real axis, so this inverse exists. With loads at old ports and zero tip loads, $T$ is the response at the old ports on the augmented graph. At $\ell=0$ take $a_0=1$, $b_0=d_0=0$ and $\widehat R_{\rm tip}=N$. Equation (6.1) preserves the reducing blocks. For any two laws the normalized response difference is a scalar multiple of $ee^\top$, with scalar given by the difference of

$$
r_\ell(s,\mu)=b_\ell+a_\ell^2\frac{n}{1+d_\ell n}. \tag{6.2}
$$

*Contour and length estimates.* Use normalized coordinates $x=(\alpha_1,\ldots,\alpha_{q-1},\lambda_1,\ldots,\lambda_q)$ with $\alpha_q=1-\sum_{a<q}\alpha_a$. Work on a compact neighborhood of each base law with positive weights, distinct positions and strict spectral and conductance margins, and restrict $0\le\ell\le\ell_0$ so the coefficients are uniformly positive. In the sector $|s|\ge1$, $|\arg s|\le\theta$ with $\pi/2<\theta<\pi$, write $\|u\|_s^2=\mathfrak a(u,u)+|s|\|u\|^2$ with the heat capacity norm. Rotating the weak form by $e^{-i\arg(s)/2}$ bounds its real part below by $\cos(\theta/2)\|u\|_s^2$. A fixed core interval incident to each port bounds its old trace by $C\|u\|_s$. Along a lead, Cauchy–Schwarz gives

$$
|u(\mathrm{tip}_i)-u(\mathrm{old}_i)|\le \sqrt{\ell/(\kappa m_i)}\,\mathfrak a(u,u)^{1/2}.
$$

The old and tip trace bounds are uniform through $\ell=0$. Coercivity therefore gives $N,T,\widehat R_{\rm tip}=O(1)$ in this sector. At fixed length, differentiated energy and mass forms in each $x$ coordinate are bounded relative to $\|\cdot\|_s^2$ by uniform bounds on the coefficient derivatives and positive lower bounds on the coefficients. Differentiating the inverse of the coercive form operator gives $N_x,T_x=O(1)$. The core form acts on fixed intervals as $\ell$ varies, so the same argument gives $N_\ell,N_{\ell x}=O(1)$, using also the bounded mixed coefficient derivatives. In the mixed weak equation the sources are the differentiated forms applied to the solution and its first derivatives.

To handle the changing lead intervals, use (6.1). The functions $\tanh(\ell z)$ and $\operatorname{sech}(\ell z)$ are uniformly bounded on $|\arg(\ell z)|\le\theta/2$, including zero. The part of the sector with bounded real part is compact and pole free, and the exponential formulas bound the functions on the rest. Consequently $d_\ell$ and $\partial_\ell(a_\ell^2)$ are $O(|s|^{1/2})$, $\partial_\ell d_\ell=O(|s|)$ and $\partial_\ell b_\ell=O(1)$. Write $P=(I_p+d_\ell N)^{-1}=I_p-d_\ell T$. Then $P$ and $P_x=-d_\ell T_x$ are $O(1+|s|^{1/2})$, and

$$
\partial_\ell T=P(\partial_\ell N)P-(\partial_\ell d_\ell)T^2 .
$$

This identity and its $x$ derivative have at most two factors of size $O(1+|s|^{1/2})$ in the first term and one factor of size $O(|s|)$ in the second. Together with (6.1) this gives

$$
\|\partial_\ell\widehat R_{\rm tip}\|+\|\partial_x\partial_\ell\widehat R_{\rm tip}\|\le C(1+|s|). \tag{6.3}
$$

At fixed $s$ the endpoint formulas make these derivatives continuous jointly down to $\ell=0$ from the right. Around each $s_l>0$, use a small closed complex disk in the resolvent domain. At zero length the denominator matrix in (6.1) is the identity. For sufficiently small lengths it stays invertible uniformly on the disk and the compact atom neighborhood. The formulas and Cauchy's derivative formula give joint parameter regularity to the boundary for every required $s$-jet.

Let $\mathcal C$ come in from infinity on $\arg s=-\theta$, follow $|s|=1$ through the positive axis, and go out on $\arg s=\theta$. The nonnegative form operator $A$ and normalized tip trace $C$ give $U=C(A+1)^{-1/2}$ bounded and $\widehat R_{\rm tip}=U(A+1)(A+s)^{-1}U^\ast$. For each spectral value $\lambda\ge0$, rotation gives $|s+\lambda|\ge\cos(\theta/2)(|s|+\lambda)$ on $\mathcal C$. This bounds $(1+\lambda)/|s+\lambda|$ uniformly. The finite spectral measures of $U^\ast$ and the exponential decay on the rays justify Fubini. For fixed $\lambda$ close to the left by the counterclockwise outer arc of radius $R>\max(1,2\lambda)$. Its real part is at most $R\cos\theta<0$. The enclosed pole at $-\lambda$, including the stationary pole at $0$, gives residue $e^{-t\lambda}$. The contour integral consequently gives the trace heat matrix $U(A+1)e^{-tA}U^\ast$ as

$$
\widehat H_{\rm tip}(t)=\frac{1}{2\pi i}\int_{\mathcal C} e^{st}\widehat R_{\rm tip}(s)\,ds. \tag{6.4}
$$

At zero length this is the core heat matrix. Taking a difference in (6.4) preserves the fixed span of $ee^\top$. For $t\in[a,b]\subset(0,\infty)$, multiplication of the integrand by $s^k$ gives the time derivative of any fixed order $k\ge0$. The integrands for the length derivative and its atom derivatives have integrable ray majorant $C\rho^k(1+\rho)e^{a\rho\cos\theta}$ at radius $\rho\ge1$ by (6.3), and a uniform bound on the finite arc. Dominated convergence gives continuity of the right length and mixed derivatives. Integrating them from $0$ to $\ell$ gives uniform $O(\ell)$ differences from zero length for the heat, its first atom derivatives, and their fixed time derivatives on each such compact interval.

*Confluent moment Jacobian.* Pad with distinct additional positive heat ages to obtain $2q-2$ measurements. Include the constant row and at zero length use the heat functions $\Phi_t(\lambda)$ of Theorem 1.1 with $D=D_0$ and the frequency rows $(\lambda+h_0(s_l))^{-r}$ for $1\le r\le k_l$. Denote these $d=2q-1$ rows by $F_0,\ldots,F_{d-1}$ with $F_0=1$, and augment by $G(\lambda)=1/\lambda$. In the order-$n$ derivative of the scalar resolvent at $s_l$, the coefficient of the highest power $r=n+1$ is $f(s_l)^{-1}(-1)^n n!\,h_0'(s_l)^n$. It is nonzero by $f(s_l)>0$ and $h_0'(s_l)>0$. Thus the actual jets at each shift give an invertible triangular change of the frequency rows.

The rows are independent and analytic on $(0,\Lambda)$. Indeed, the heat rows are entire by the locally uniform Gaussian-damped Chebyshev series. The principal parts at the distinct $-h_0(s_l)$ and at zero eliminate all rational coefficients in a relation. Substituting $\lambda=D_0(1-\cos\vartheta)$ leaves nonconstant Fourier coefficients given by a linear combination of $e^{-b^2\tau/(4t)}$ with nonzero row prefactors. Dividing by the slowest decay, from the largest remaining age, and sending $b$ to infinity successively eliminates each heat coefficient and then the constant. For an independent analytic family Taylor elimination gives a basis with distinct finite leading orders at an interior point. In the Wronskian the first coefficient is the product of the leading coefficients times a Vandermonde in the orders, because the derivative factors are falling factorials. Thus both the unaugmented and augmented Wronskians are nonzero analytic functions. Choose a common point $\lambda_0$ where they are both nonzero.

Use the $2q$ nodes $\lambda_0+i\delta$ for $0\le i\le2q-1$ and small $\delta>0$. Every ordered maximal minor of the unaugmented value matrix has leading term given by its Wronskian at $\lambda_0$, times the positive Vandermonde on the retained offsets and $\delta^{d(d-1)/2}/\prod_{k=0}^{d-1}k!$. The augmented determinant is nonzero by the corresponding expansion. The signed column cofactors therefore alternate, annihilate the unaugmented rows and pair nontrivially with $G$. The constant row makes the positive and negative masses equal. Dividing by the common mass yields two positive $q$-atom laws $\mu_+^0,\mu_-^0$ with equal prescribed moments and unequal reciprocal moments. Take $\delta$ small enough that the strict margins of the core realization also hold.

Let $V(\lambda)$ be the column of all $2q$ augmented row values. At the nodes of $\mu_+^0$, the moment derivative in independent weights and positions has columns $V(\lambda_a)$ and $\alpha_a V'(\lambda_a)$. Rescale the latter by $\delta/\alpha_a$ and write $\lambda_a=\lambda_0+\delta i_a$. In each rescaled column the coefficient of $\delta^k$ is $V^{(k)}(\lambda_0)/k!$ times the value or derivative of the monomial $y^k$ at $i_a$, respectively. Repeated Taylor orders contribute zero to the determinant. Its first possible power is $\delta^{0+1+\cdots+(2q-1)}$, whose coefficient is

$$
\frac{\operatorname{Wr}(F_0,\ldots,F_{d-1},G)(\lambda_0)}
     {\prod_{k=0}^{2q-1}k!}
\det\bigl[(i_a^k)_{k,a}\mid ((y^k)'(i_a))_{k,a}\bigr] .
$$

The monomial matrix is invertible, since a polynomial of degree at most $2q-1$ with double zeros at $q$ distinct offsets vanishes. This proves nonsingularity for sufficiently small $\delta$. The constant row differentiates to $\sum_a d\alpha_a$. Restriction to its kernel gives an invertible square Jacobian of the other $d$ rows in the normalized coordinates, including after the triangular change to the actual jets.

*Continuation and the steady gap.* Hold $\mu_-^0$ fixed and use $d$ equations for the plus law. Require the $2q-2$ scalar observations from (6.2) and the $e$ pairing of (6.4) to match the minus law, and require $\sum_a\alpha_a/\lambda_a=\int\lambda^{-1}\,d\mu_+^0$. At $\ell=0$ these equations hold at $\mu_+^0$ by Theorem 1.1 and the moment construction. Their $x$-Jacobian there is precisely the invertible normalized Jacobian above. The contour estimates and the shift disks make the equation map $\mathcal F(\ell,x)$ jointly $C^1$ up to zero length. The extension $\mathcal F(-u,x)=2\mathcal F(0,x)-\mathcal F(u,x)$ for $u>0$ is $C^1$ across zero by the matching limits of the derivatives. The implicit function theorem gives a $C^1$ branch $x(\ell)$ on a short interval. By continuity, a smaller closed interval keeps the branch in the compact neighborhood with strict margins, and the $x$-Jacobian inverse is bounded there. The core edges thus have a uniform positive lower bound, the loop conductivities are at least $(D_\ell-\Lambda)m_v/2$, and the lead coefficients are fixed. All coefficients have finite upper bounds on this interval.

Matching the scalars gives the full heat equalities and resolvent jets by their fixed difference direction. At $s_l>0$ the response is positive definite since any nonzero tip load acts as a nonzero functional on the form domain, where tip traces can be prescribed independently. The inverse is analytic locally and the inverse-difference identity preserves vanishing to order $k_l$. Applying the fixed mass congruences gives the physical equalities for both sets of jets.

At DC, lead $i$ carries the whole imposed $j_i$ and adds $\ell j_i^2/(\kappa m_i)$ to the ordinary dissipation. Loops have zero steady flux. Theorem 1.1 gives the difference of the two core dissipations at this current as

$$
\|Qj\|^2\int \lambda^{-1}\,d(\mu_+(\ell)-\mu_-^0)(\lambda).
$$

The lead terms cancel. The last implicit equation fixes this signed difference to its nonzero zero-lead value. By the common capacity the probability-normalized equilibrium dissipation difference is $C_\ast$ times the ordinary difference. Connectedness gives constants as the DC admittance kernel, so equality of the two admittances would give equality of their ordinary dissipations on the balanced currents.
## 7. Lead-tip example and provenance

Take $p=3$, $q=2$, all design masses $(1,2,3,4,5)$ with the first three at the ports, $j=(1,-2,1)$, $\Lambda=2$, $D_0=10$, $\tau=1$ and $\kappa=0.75$. Use the four base nodes $0.8+0.015i$ for $0\le i\le3$ and the cofactor laws for the heat at $t=0.37$ and resolvent at $s=0.44$. Continue the law at $0.815$ and $0.845$. The audit found absolute determinant $1.10632219\times10^{-10}$ for the normalized three-row Jacobian at zero length, including the reciprocal row. At $\ell=0.02$ its contour-based solve and independent physical endpoint assembly gave minimum ordinary core edge conductivity $0.12020147$ and capacity $75$. The maximum entrywise discrepancies were about $9.4\times10^{-16}$ for the physical resolvent and at most $4.6\times10^{-17}$ for the heat at the tested quadrature orders.

The absolute ordinary DC dissipation gap was $2.66405806\times10^{-5}$, with the grounded solve agreeing with the base reciprocal-moment calculation within $9\times10^{-16}$ in absolute error. The absolute probability-normalized equilibrium gap was $75$ times the ordinary gap, or $1.99804355\times10^{-3}$. Exact equality of the sampled data and exact preservation of the gap follow from Theorem 6.1.

The continuation was composed by Codex from the archived ordinary proof `metric-diffusion-boundary-leads-20261201/proof.txt` (SHA-256 `1886e44e19b7a4d0257c4453cd5da6f8181d0e971060b9e4e9d72c500ebe3744`) and independent review `metric-diffusion-boundary-leads-audit-20261201/audit.txt` (SHA-256 `908874a889cd3a3a52d008be0bd82bbd03105398458be59664ac472f6cb6a954`). The audit checked the contour and mixed derivatives, the confluent determinant, the DC and capacity identities, and independently replayed the example. Theorem 6.1 supplies the mixed lead-tip case left open in §2 of the companion. The Gaussian and deterministic window rates in Theorem 3.1 concern the original design ports. [Original publication in PR #137](https://github.com/the-omega-institute/trureturing-source-theories/pull/137)
## 追加锚（本行以下为增补区）

## 8. Sharp exact frequency recovery at the lead tips

Sections 8–10 extend the lead-tip experiment of Theorem 6.1. Fix the masses, numbers of design and hidden vertices, spectral cap, diffusivity and lead parameters of §§1 and 6. The fixed-mass equilateral class consists of the lifts of all connected core networks of §1 with these parameters, with unit core intervals and loops, known $D_\ell=D_0-2\kappa\ell\sum_{i\in B}m_i/\sum_v m_v>4\Lambda$, and the same leads of length $\ell>0$, conductivity $\kappa m_i$ and capacity density $\tau\kappa m_i$. Each core vertex has a loop and at least one incident core edge. The tips are precisely the degree-one vertices, including after loop subdivision.

At a positive Laplace shift $s$, a frequency query supplies a full matrix prefix of the response or admittance through derivative order $k-1$. The cost is $k$ orders, including the value. An extension pays only for the unseen orders at that shift. Repeats are free, and response and admittance at the same shift and order count together. Inversion of matrix Taylor series at a positive definite response value exchanges the prefixes. Matrix entries and derivatives are exact oracle readouts. In §10 a full heat matrix value costs one per distinct positive age. A randomized protocol uses a seed independent of the model, with jointly measurable actions and output in the seed and transcript. A run that returns an estimate has a stop decision. The conclusions also apply to measurable outputs defined on infinite transcripts with finitely many acquisitions.

**Theorem 8.1 (Sharp frequency orders for full tip DC admittance).** Write $d=2q-1$. On the fixed-mass equilateral class any prescribed frequency prefixes of total cost $d$ determine the full DC tip admittance by a Borel decoder. This includes $d$ distinct positive shifts or one prefix through order $d-1$.

For every sufficiently small fixed $\ell>0$ there is a common $d$-dimensional physical family $\Omega$ within the class, with complete core topology, uniform positive coefficient bounds and common total capacity. At every baseline in $\Omega$, every deterministic protocol of cost at most $d-1$ has arbitrarily close models in $\Omega$ with the same transcript and different DC dissipation at the prescribed nonzero balanced current $j$. The positive frequency choices may depend arbitrarily on the transcript. For any absolutely continuous probability law on the chart and any measurable independent-seed protocol of that cost, the joint probability of exact recovery of the dissipation at $j$ is zero. The same lower bounds apply to full DC admittance, and to equilibrium-normalized dissipation.

*Proof.* Use the notation $z=\sqrt{\tau s}$, $f=z/\sinh z$, $h_\ell=D_\ell(\cosh z-1)$ and $a_\ell,b_\ell,d_\ell$ from (6.1). Temperature and load normalization gives the fixed congruence $\widehat R_{\rm tip}=M_B^{1/2} R_{\rm tip}M_B^{1/2}$. The endpoint equations of §6 yield

$$
T=\frac{\widehat R_{\rm tip}-b_\ell I_p}{a_\ell^2},\qquad
T=N(I_p+d_\ell N)^{-1},\qquad
N=T(I_p-d_\ell T)^{-1}.
$$

Here $I_p-d_\ell T=(I_p+d_\ell N)^{-1}$. These identities hold locally in $s$ around every positive shift, so they also convert the entire prefixes. The response is positive definite since a nonzero tip load defines a nonzero trace functional on the form domain and the shifted form is positive definite.

*Full-matrix reconstruction.* Multiply $N$ by $f$ and use $u=h_\ell(s)$, whose derivative is positive. Subtract the known stationary residue $J^\top ww^\top J/u$, with $w=M^{1/2}\mathbf1/\|M^{1/2}\mathbf1\|$. The result is $B_c^\top(S_c+uI)^{-1}B_c$, where $S_c=S|_{w^\perp}$ is positive definite in dimension $p+q-1$, and $B_c=(I-ww^\top)J$. The matrix $B_c$ has rank $p$ because $w$ has a nonzero hidden component. The measured prefixes give the matrix moments of $(\lambda+u_l)^{-b}$ for $1\le b\le k_l$, and $B_c^\top B_c$ supplies the known constant moment.

Put $P(\lambda)=\prod_l(\lambda+u_l)^{k_l}$. The constant and the $d$ rational rows span $\lambda^i/P(\lambda)$ for $0\le i\le d$. After multiplication by $P$ they are polynomials of degree at most $d$. Uniqueness of the distinct principal parts and then the constant gives independence. Thus the data give

$$
M_i=U^\top S_c^i U,\qquad U=P(S_c)^{-1/2}B_c,\qquad 0\le i\le 2q-1.
$$

Let $V_j$ be the span of the columns of $S_c^iU$ for $0\le i\le j$. It starts in dimension $p$. Any plateau $V_{j+1}=V_j$ makes $V_j$ invariant under $S_c$ and all later spans equal. With no plateau in the first $q-1$ steps, $V_{q-1}$ fills dimension $p+q-1$. In either case $V_{q-1}$ is invariant.

The matrix of pairings of the listed columns in $V_{q-1}$ is the block Gram matrix $(M_{i+j})_{0\le i,j\le q-1}$. Their pairings with $S_c$ inserted form $(M_{i+j+1})_{0\le i,j\le q-1}$. For two equal datasets the first gives an isometry of the spans pairing each column with its counterpart. The second makes it intertwine the restrictions of $S_c$, by testing against the spanning columns. Functional calculus on the invariant span then pairs $B_c=P(S_c)^{1/2}U$ with its counterpart, so the centered compressions agree, including $B_c^\top S_c^{-1}B_c$.

For a physical balanced load $j'$ on the tips, $Qj'$ lies in $w^\perp$. Congruence by $M_B^{-1/2}$ of the last compression gives its core dissipation. At DC the lead at $i$ carries $j'_i$, so add $\ell\sum_{i\in B}(j'_i)^2/(\kappa m_i)$. This quadratic form determines the inverse of the DC admittance on the balanced subspace by polarization. Invert the resulting positive operator on the balanced subspace and extend by zero on constants to obtain the full admittance. For measurable reconstruction, select the first maximal positive principal Gram minor in a fixed ordering, with Gram matrix $G$. If $H$ is the corresponding shifted minor, the restriction has matrix $G^{-1}H$ in this basis. The Gram pairings with the initial $U$ columns give their coordinates by solving with $G$. Evaluating $P(S_c)S_c^{-1}$ on this restriction computes $B_c^\top S_c^{-1}B_c$ through $U$. These operations and inversion on the fixed balanced subspace define a Borel function on the valid data.

*Physical chart and scalar observations.* Use $v=Qj/\|Qj\|$, $W=\operatorname{span}(v)\oplus F$, and $e=J^\top v$, where $F$ is the hidden-supported space orthogonal to $w$. Then $W$ has dimension $q$ and $e$ has unit norm. Fix $\lambda_0\in(0,\Lambda)$ and an open interval $I$ about it with closure in $(0,\Lambda)$ and radius strictly below $\lambda_0\min_{u\ne v}w_u w_v$ (the indices in this minimum are design vertices). The chart $\Omega$ consists of all strictly positive weights of mass one and ordered distinct $\lambda_1,\ldots,\lambda_q$ in $I$, with coordinates $x=(\alpha_1,\ldots,\alpha_{q-1},\lambda_1,\ldots,\lambda_q)$. It is open and connected. In a fixed basis of $W$ starting at $v$, reflect across the hyperplane normal to $(\sqrt{\alpha_a})_a-e_1$. The columns of the reflection give eigenvectors with first coordinates $\sqrt{\alpha_a}$. Assign eigenvalues $\lambda_a$ to these columns and use $\lambda_0(I-ww^\top)$ on $W^\perp$. The reflection is real analytic on the chart. The operator differs from $\lambda_0(I-ww^\top)$ by norm $\max_a|\lambda_a-\lambda_0|$. The radius bound gives a uniform strict negative margin on all off-diagonals. The congruence $L=M^{1/2}SM^{1/2}$ therefore gives a positive complete-network Laplacian. The edge and loop coefficients of §6 and the leads give a uniform positive coefficient box for $0<\ell<\ell_0$ with $\ell_0$ chosen to keep $D_\ell>4\Lambda$. The capacity is $C_\ast=\tau D_0\sum_v m_v/2$.

Write $m_x(u)=\sum_a\alpha_a/(\lambda_a+u)$ and $\rho(x)=m_x(0)$. The same DC calculation gives

$$
\mathcal D_j(x)=\ell\sum_{i\in B}\frac{j_i^2}{\kappa m_i}+\|Qj\|^2\rho(x).
\tag{8.1}
$$

The normalized core response has a scalar block $n=f^{-1}m_x(h_\ell(s))$ on $e$ and a common block on $e^\perp$, since the projection of $Jy$ onto $W$ is $(e^\top y)v$. By (6.1), the scalar tip block is $B=b_\ell+a_\ell^2n/(1+d_\ell n)$. At a positive shift the map from $m=m_x(h_\ell(s))$ to $B$ has derivative $a_\ell^2 f^{-1}/(1+d_\ell n)^2>0$ and inverse $m=f(B-b_\ell)/(a_\ell^2-d_\ell(B-b_\ell))$. The inverse denominator is positive on the data range. In the jet transformation the coefficient on the highest derivative of $m_x$ at order $n'$ is $(\partial B/\partial m)(h_\ell'(s))^{n'}$. Since $m_x^{(b-1)}(u)=(-1)^{b-1}(b-1)!\sum_a\alpha_a(\lambda_a+u)^{-b}$, each full matrix prefix at $s_l$ is interchangeable with the same-length scalar prefix

$$
F_{l,b}(x)=\sum_a\frac{\alpha_a}{(\lambda_a+u_l)^b},\qquad
u_l=h_\ell(s_l),\qquad 1\le b\le k_l .
\tag{8.2}
$$

The exchanges are Borel in the shift and data, and locally analytic on the valid data.

On the scalar chart alone there is also a direct uniqueness argument. The difference of the transforms of two laws has denominator degree $m\le 2q$ with poles in the union of their atoms. Equal probability mass cancels the $1/u$ term at infinity, so its numerator, if nonzero, has degree at most $m-2$. Contact of total multiplicity $d$ at positive shifts forces that numerator to vanish. Principal parts then identify the laws. Compact exhaustions of the chart give a Borel inverse on the data images for any fixed collection of $d$ orders.

*Rank at every frozen frequency prefix.* Freeze distinct $u_l>0$ and prefixes of total cost $r\le d-1$. Temporarily let all weights vary and add the mass row to the differential of $(F,\rho)$. A left null vector gives a rational function

$$
g(\lambda)=c_0+\frac{c_\ast}{\lambda}+\sum_{l,b}\frac{c_{l,b}}{(\lambda+u_l)^b}
$$

with $g(\lambda_a)=g'(\lambda_a)=0$ from the independent weight and rate columns, using $\alpha_a>0$. Multiplication by $\lambda\prod_l(\lambda+u_l)^{k_l}$ preserves the double zeros and gives a polynomial of degree at most $r+1\le2q-1$. The $q$ double zeros force it to vanish. Principal parts at zero and the distinct negative shifts, then the constant, make all coefficients zero. Any relation on the kernel of the mass row would lift to a relation including that row. Thus $(F,\rho)$ has rank $r+1$ at every $x\in\Omega$, also for $r=0$.

Run a deterministic policy at $x_0$ and freeze its distinct shifts and longest prefixes. On the local level $F(x)=F(x_0)$, $\rho$ has nonzero tangential differential at $x_0$. A smooth curve in that level through $x_0$ varies $\rho$. Each point on the curve gives the same entire transcript, by induction over the sequence of requests using (8.2), including cached repeats and the stop decision. This proves the deterministic claim for any baseline and for each fixed seed.

*Successive coarea for measurable adaptation.* Let $X$ have density $\pi$ on $\Omega$. Fix the seed, and replay cached replies. Expand a new jet request into its unseen scalar orders, with the entire batch determined at its start. Re-encode the matrix prefix at the end of the batch. If the policy stops early, pad to $N_0=d-1$ acquisitions with value orders at fresh shifts from a fixed enumerated list. The estimator ignores the padding. Cache-only stretches are a countable search. If replay on a numerical history never finds a new request or a stop, complete the padded rule with fresh shifts. An output defined measurably on an infinite cached transcript is also determined by the history and seed. Use a measurable default on invalid numerical histories. This gives a Borel replay with a single scalar row chosen at each step from its earlier answers. Each replayed list is a union of prefixes up to a row permutation.

For a numerical history $y$ of length $r$, write $F_y$ for its $r$ frozen rows in acquisition order and $S_y=\{x\in\Omega:F_y(x)=y\}$. Define $J_r(x;y)=\sqrt{\det(D_xF_y D_xF_y^\top)}$ at fixed $y$, with $J_0=1$. For the actual padded history $Y_r$ and each nonnegative Borel $G_0$, the joint integration identity is

$$
\mathbb E[G_0(Y_r,X)]
=\int_{\mathbb R^r}\int_{S_y}
      G_0(y,x)\frac{\pi(x)}{J_r(x;y)}\,d\mathcal H^{d-r}(x)\,dy .
\tag{8.3}
$$

For $r=0$ this is the density integral. Given $y$, the next row $f_y$ is fixed on the smooth level $S_y$. Its tangential gradient is nonzero by the enlarged frozen rank. Apply scalar coarea on $S_y$ to $f_y$. The Gram determinant with the new row equals the old Gram determinant times the squared length of the projection of $\nabla f_y$ to $T_x S_y$. Hence $J_{r+1}=J_r\|\nabla_{S_y}f_y\|$, and the next level is exactly $S_{(y,y_{\rm new})}$. This proves the induction.

For the measurability in (8.3), partition the schedules at each $r$ by their finite patterns of shift coincidences and prefix orders. The remaining distinct shifts are open real parameters. On a chart with an invertible $x$-minor, use the inverse function theorem with coordinates given by shifts, frozen answer values, and the free $x$ coordinates. If $A$ is the pivot block and $B_0$ the free block of $D_x F$, the graph derivative is $-A^{-1}B_0$. Its area factor is $\sqrt{\det(I+(A^{-1}B_0)^\top A^{-1}B_0)}$. The row Gram Jacobian is this factor times $|\det A|$, by factoring $A$ out and using the determinant identity for the two rectangular products. Thus $d\mathcal H/J_r$ on the chart is ordinary integration in the free coordinates with weight $1/|\det A|$. A countable chart cover and a subordinate Borel partition give a Borel integral kernel in the shifts and answer values. Evaluate it at the replayed shifts. All differentiation here is in $x$ with the schedule fixed.

For terminal history $y$, the estimate for $\rho$ is a single number by (8.1). The restriction of $\rho$ to $S_y$ is a submersion by the augmented rank, so each level of $\rho$ has zero $\mathcal H^{d-N_0}$ measure there, including when $d-N_0=1$. Inserting the success indicator in (8.3) gives probability zero for the fixed seed. Product integration over the independent seed gives joint success zero and seed-success probability zero for prior-almost every chart point for each protocol. Exact full DC recovery would give the dissipation at $j$ by the balanced inverse. Equilibrium normalization multiplies (8.1) by the known $C_\ast$.

## 9. Exact rational collisions and a two-atom check

**Proposition 9.1 (Rational perturbation with prescribed contacts).** At any chart point of Theorem 8.1 and any transformed shifts $u_l>0$ with multiplicities of total cost at most $2q-2$, there is an explicit rational curve of physical laws matching the prefixes and varying their reciprocal moment.

*Proof.* Write the original transform $m_{x_0}=P_0/Q_0$ with $Q_0$ monic of degree $q$ and $P_0$ monic of degree $q-1$. Positive residues at distinct poles give coprimality. The linear map $(U_0,V_0)\mapsto U_0Q_0-P_0V_0$, for $\deg U_0\le q-2$ and $\deg V_0\le q-1$, is injective by coprimality and the degree bounds. Its domain and the polynomials of degree at most $2q-2$ have equal dimension. Solve it for the right side $H_0(u)=\prod_l(u-u_l)^{k_l}$. Then

$$
\frac{P_0+\varepsilon U_0}{Q_0+\varepsilon V_0}-\frac{P_0}{Q_0}
=\frac{\varepsilon H_0}{Q_0(Q_0+\varepsilon V_0)} .
$$

For small real $\varepsilon$ the denominator roots remain real, simple and negative, with atoms in $I$, by the simple-root implicit function theorem. The residues vary analytically, stay positive and sum to one by the monic degrees. Thus (8.2) gives the same physical prefixes, while $H_0(0)\ne0$ gives different reciprocal moments at nonzero $\varepsilon$. With algebraic original atoms, weights and transformed shifts, sufficiently small nonzero rational $\varepsilon$ gives algebraic sibling atoms and weights.

For an exact $q=2$ check use the masses, load and parameters of §7, with $\ell=1/50$, and take $\lambda_i=(80+i)/100$ for $0\le i\le3$. The perturbation is at most $0.03$, below the positivity margin $0.8\sqrt{2}/15$. For positive transformed shifts $a,b$, form signed weights

$$
w_i'=\frac{(\lambda_i+a)(\lambda_i+b)}{\prod_{k\ne i}(\lambda_i-\lambda_k)}.
$$

They alternate beginning negative. The Lagrange formula at the four nodes implies that $\sum_i P_1(\lambda_i)/\prod_{k\ne i}(\lambda_i-\lambda_k)=0$ for every polynomial $P_1$ of degree at most two, by comparing cubic coefficients. Hence the weights annihilate $1,(\lambda+a)^{-1},(\lambda+b)^{-1}$ for distinct $a,b$. At $b=a$ they annihilate $1,(\lambda+a)^{-1},(\lambda+a)^{-2}$. Divide the positive weights and the absolute negative weights by their common mass $W_+$. Polynomial division of $(\lambda+a)(\lambda+b)/\lambda$ and evaluation at zero of the partial fraction expansion of $1/\prod_i(u-\lambda_i)$ give the signed reciprocal gap $-ab/(W_+\prod_i\lambda_i)$, with sign positive law minus negative law.

For $(a,b)=(1/2,1)$ the signed normalized weights are $(-25/102,23711/31824,-77/102,8113/31824)$ and the gap is $-3125/4386031416$. For $(a,b)=(1/2,1/2)$ the gap is $-3125/6355592532$. The physical Laplace shifts are $\tau^{-1}\operatorname{arcosh}^2(1+a/D_\ell)$ and $\tau^{-1}\operatorname{arcosh}^2(1+b/D_\ell)$. The first pair matches two full matrix values and the second matches one full value-and-first-derivative prefix. The ordinary DC gaps multiply the rational gaps by $\|Qj\|^2=10/3$, and equilibrium normalization supplies a further factor of $75$.

## 10. Countable mixed menus

**Theorem 10.1 (Simultaneous mixed-menu collisions).** Fix a countable menu of positive heat ages for full matrix values and positive Laplace shifts for exact full frequency prefixes, with the costs of §8. There is a countable subset of $(0,\ell_0)$ such that at every other length a single conull subset of the same chart $\Omega$ works for all deterministic adaptive protocols from the menu of cost at most $d-1$. At every point of this subset, each such protocol has arbitrarily close physical models with identical transcripts and different DC dissipation at $j$. At these lengths every measurable independent-seed protocol of that cost has joint probability zero of exact DC recovery under any absolutely continuous prior on the chart. When the menu supplies $d$ frequency orders the count is sharp for full DC on the fixed-mass equilateral class.

*Proof.* For each fixed schedule take the frequency rows (8.2) and the scalar heat rows $e^\top\widehat H_{\rm tip}(t)e$. To justify the heat reduction, use the oriented contour $\mathcal C$ that enters from infinity at angle $-\theta$, follows the unit circle from $-\theta$ to $\theta$ through $+1$ and leaves on the upper ray, with $\pi/2<\theta<\pi$. For the nonnegative form operator $A$ and the normalized tip trace $C$, the trace inequality gives bounded $U=C(A+1)^{-1/2}$. The spectral multipliers for the response and heat are $U(A+1)(A+s)^{-1}U^\ast$ and $U(A+1)e^{-tA}U^\ast$. At spectral value $\eta\ge0$, $|s+\eta|\ge\cos(\theta/2)(|s|+\eta)$ on $\mathcal C$, so the response multiplier is uniformly bounded there. Finite spectral measures and the exponential ray decay give Fubini for integration against $e^{st}$. At fixed $\eta$, close by the outer arc from $\theta$ to $2\pi-\theta$, of radius greater than $\max(1,2\eta)$ and tending to infinity. Its real part is at most the radius times $\cos\theta$. This encloses $-\eta$, including zero when $\eta=0$, and yields (6.4) by residues. Equation (6.1) preserves the reducing blocks along this contour by the endpoint identity and sectorial coercivity. Every difference of normalized heat matrices therefore lies in the span of $ee^\top$. Matching the scalar rows is equivalent to matching the full mixed data of the fixed schedule.

At each real base point with $\ell>0$, scale each edge to $[0,1]$. The continuous edgewise $H^1$ form domain is fixed. For conductivity $c_e$ and length $L_e$, the energy and mass coefficients become $c_e/L_e$ and $\tau c_e L_e$. They are analytic in $(\ell,x)$ and continue holomorphically to a complex neighborhood, using the form with first slot linear and test slot conjugate-linear. Rotation by $e^{-i\arg(s)/2}$ at the real base point bounds the real part of the shifted form below by $\cos(\theta/2)$ times the base energy-plus-$|s|$-mass form. The coefficient perturbations in a sufficiently small complex neighborhood are small relative to their positive base values. Cauchy–Schwarz gives a uniform relative bound in this form norm for all $s\in\mathcal C$. The rotated coercivity thus persists with half the constant. Since $|s|\ge1$, the form norm uniformly dominates the reference $H^1$ norm. The inverse form operator exists by coercivity and is holomorphic at each fixed $s$ by the Neumann series. Tip traces and loads then give a uniformly bounded normalized response on the contour throughout that neighborhood. Integration against $e^{st}$ gives holomorphic dependence locally by the integrable ray majorant and the finite arc. The heat rows are consequently real analytic on $(0,\ell_0)\times\Omega$. The frequency rows are analytic there by (8.2).

For the right limit at $\ell=0$, apply the estimates (6.3)–(6.4) on a compact interior neighborhood of each chart point. Their uniform trace bounds use a fixed adjacent core interval and the lead difference estimate $|u(\mathrm{tip}_i)-u(\mathrm{old}_i)|\le\sqrt{\ell/(\kappa m_i)}\,\mathfrak a(u,u)^{1/2}$. The endpoint formula at $\ell=0$ has $a_0=1$, $b_0=d_0=0$. The length and mixed length–chart derivatives in (6.3) are bounded by $C(1+|s|)$, integrable against $e^{t\operatorname{Re} s}$ on $\mathcal C$ at each fixed positive age. Integration in $\ell$ gives continuity of the heat rows and their first chart derivatives down to zero, where the trace is at the old ports. For (8.2) the right limit and its chart derivatives follow directly from $h_\ell(s)$. The bounds are local in the scheduled ages and shifts.

There are countably many finite schedules of distinct ages and frequency prefixes of total cost at most $d-1$. For each, pad for the rank argument to $d-1$ rows with additional distinct heat ages, allowed outside the menu. At $\ell=0$ these rows are moments of $\Phi_t(\lambda)$ in Theorem 1.1 at $D=D_0$ and $(\lambda+h_0(s_l))^{-b}$. Augment them by $1$ and $1/\lambda$, yielding $2q$ functions. The Gaussian-damped Chebyshev series for $\Phi_t$ converges locally uniformly in complex $\lambda$ because on any compact set the Chebyshev polynomials grow at most geometrically in their degree. In a relation, the distinct principal parts at zero and at $-h_0(s_l)$ eliminate the reciprocal and frequency coefficients. Substituting $\lambda=D_0(1-\cos\vartheta)$ into the remaining analytic identity gives the nonconstant cosine coefficients proportional to the corresponding sums of $t^{-1/2}\exp(-b^2\tau/(4t))$. Divide by the slowest decay, for the largest remaining age, and let $b\to\infty$ to eliminate that coefficient. Continuing in decreasing order eliminates the heat coefficients and then the constant.

The Wronskian of these independent analytic functions is nontrivial. Taylor elimination at an interior point gives a basis with distinct finite leading orders, and the leading Wronskian coefficient is the product of leading coefficients times the Vandermonde in those orders from the falling factorials. Choose a point $\lambda_\ast\in I$ where the Wronskian is nonzero, separately for each schedule with the same fixed $I$ and $\lambda_0$. If $V(\lambda)$ is the vector of the augmented functions, the independent weight and rate columns are $V(\lambda_a)$ and $\alpha_a V'(\lambda_a)$. Take nodes $\lambda_a=\lambda_\ast+\epsilon y_a$ with fixed ordered distinct offsets. Multiply the rate columns by $\epsilon/\alpha_a$. In the Taylor determinant expansion repeated degrees contribute zero. Its coefficient at degree $0+1+\cdots+(2q-1)$ is the Wronskian at $\lambda_\ast$ divided by $\prod_{k=0}^{2q-1}k!$ times the determinant of monomial values and derivatives at the offsets. That determinant is nonzero since a polynomial of degree at most $2q-1$ with $q$ distinct double roots vanishes. Thus the augmented determinant is nonzero for small positive $\epsilon$. Restriction to the kernel of the mass row gives an invertible padded Jacobian with the target $\rho$ at a witness $x_\ast\in\Omega$.

For each schedule, denote this padded normalized determinant at positive length by $\Delta(\ell,x)$. It is real analytic for positive length and continuous from the right at zero, with $\Delta(0,x_\ast)\ne0$. Hence $\ell\mapsto\Delta(\ell,x_\ast)$ is nontrivial analytic on $(0,\ell_0)$, with isolated and countably many zeros. Discard the union of these witness zero sets. At each remaining length, $\Delta(\ell,\cdot)$ is nontrivial analytic on connected $\Omega$, so its zero set has measure zero. Indeed, each zero has a first nonvanishing partial derivative of some finite order. Group the zeros by that order and derivative. Each group lies in the zero set of a lower-order derivative with nonzero gradient locally, and a countable cover gives the null assertion. Discard the union of all such padded determinant zeros in the chart at this length.

At any baseline left in the common conull set, freeze the realized schedule. Its observations and $\rho$ are a submersion near the baseline because their rows are a subset of an invertible padded Jacobian. Its local observation fiber gives the collision by transcript induction as in §8. For randomized recovery, fix the seed and partition runs by their ordered schedules of distinct acquisitions and extensions, a countable set. Given the frozen data for one schedule, Borel replay with cached answers supplies the estimate on the event of that schedule, with a measurable default when replay departs from it or yields no estimate. The regular region of the frozen observations and $\rho$ is open, with null complement. On that region ordinary coarea for the fixed observation map and the submersion of $\rho$ on its fibers give measure zero to exact agreement with the replayed estimate. This also holds for the empty schedule, by the submersion of $\rho$ on the chart. Sum over schedules and integrate over the independent seed. The upper bound for a menu supplying $d$ frequency orders is Theorem 8.1.

## 11. Sources and scope of the adaptive extension

Sections 8–10 use the physical lift of Theorem 1.1 and the lead and contour identities of Theorem 6.1. Theorem 2.1 gives prescribed aliases at design ports, and Theorem 6.1 continues prescribed mixed aliases to all tips. Codex composed the extension from the archived proof `metric-all-tip-adaptive-dc-20261201/proof.txt` (SHA-256 `82089b0bc5aeb3a8e1fdef8de92c48c7acf9fdc25d69febf147250502719c36c`) and the independent review `metric-all-tip-adaptive-dc-audit-20261201/audit.txt` (SHA-256 `824f48f3e26cf99c9c4808419eaa8ab76e12db1fd90b2186f2923f1a30486aca`). The audit derives the full-matrix reconstruction, supplies the measurable coarea and positive-length analytic arguments, and obtains the countable exceptional length set. The frequency argument uses a rational double-root count, with the finite-network adaptive coarea method and centered moment reconstruction as antecedents. [Physical lift and initial aliases](https://github.com/the-omega-institute/trureturing-source-theories/pull/137) · [Lead-tip extension](https://github.com/the-omega-institute/trureturing-source-theories/pull/142)

For the sufficiently short positive leads in Theorem 8.1, the sharp frequency count concerns exact full matrices with the given design masses, equilateral core lift and known proportional leads. The mixed result concerns heat values and frequency prefixes from a fixed countable menu. Unrestricted mixed choices and quantitative stability at the tips remain open here. In particular, with $a_I=\min\overline I>0$, one has $|m_x(u)-\rho(x)|\le u/a_I^2$ uniformly on the chart. Arbitrarily small positive shifts thus allow arbitrarily small uniform absolute error for the dissipation at $j$ from a single frequency value.

## 追加锚（本行以下为增补区）

## 12. Sharp bounded-frequency error at the lead tips

This append follows §11 of the volume at PR #147. Section 12 treats a positive frequency cutoff. Section 13 permits one terminal heat age at the original ports, and §14 gives a positive-length obstruction to an everywhere full-rank mixed Jacobian. [Baseline](https://github.com/the-omega-institute/trureturing-source-theories/blob/6bedb1699cf37addf31a54e7b0a55ab961dbb03d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md)

In the Householder chart in §8, the minimum in the off-diagonal margin $\lambda_0\min_{u\ne v} w_u w_v$ ranges over all distinct core vertices in $B\cup I$. This makes the perturbation norm smaller than the absolute value of each off-diagonal of the reference matrix, as in §6. The loop at $v$ has positive conductivity precisely when $D_\ell>S_{vv}$. The hypothesis $D_\ell>4\Lambda$ guarantees this uniformly. For every prescribed finite $\ell>0$ one can choose a fixed core value $D_\ell>4\Lambda$ and take $D_0=D_\ell+2\kappa\ell\sum_{i\in B}m_i/\sum_v m_v$. With $D_0$ fixed across lengths, the published class uses only lengths with $D_\ell>4\Lambda$.

Write the scalar transform as $m_x=P_x/Q_x$ with the monic degrees $q-1,q$ of §9. The letter $Q$ in §§12–13 denotes the polynomial denominator. Write $\rho(x)=m_x(0)$ and $\mathcal D_\ell(j)=\beta_\ell+\gamma\rho(x)$ for (8.1), where $\beta_\ell=\ell\sum_{i\in B} j_i^2/(\kappa m_i)$ and $\gamma=\|M^{-1/2}Jj\|^2>0$. The ordered simple roots of the denominator and the residues give an analytic inverse to the coefficient chart. Take a closed Euclidean ball $\mathcal B$ of radius $R>0$ strictly inside its physical range. All its atoms lie in a fixed $[\lambda_-,\lambda_+]\subset(0,\Lambda)$. Here the cap refers to the normalized finite core operator $S$. The edge diffusion operator has unbounded spectrum.

**Theorem 12.1 (Sharp bounded-frequency error).** Fix an admissible common lead length $\ell>0$, the family $\mathcal B$, $A>0$, and $1\le m\le2q-2$. Permit exact full response or admittance prefixes, of total cost at most $m$ in the convention of §8, at frequencies with $h_\ell(s)\in[a,A]$, where $0<a<\min(1,A/2)$. Among Borel adaptive protocols with an independent private seed, the minimax expected absolute error for $\mathcal D_\ell(j)$ is bounded below and above by positive constants times $a^m$. The uniform coefficient prior on $\mathcal B$ gives joint probability at least $2^{-d-1}$ of error greater than $c a^m$ for some $c>0$, where $d=2q-1$. The constants are uniform in $a$ and the protocol. The upper rate is attained by one prefix or by $m$ distinct values.

*Proof.* The known mass congruence and (6.1) leave a single variable scalar block. Its response on $e$ is $b_\ell+a_\ell^2 n/(1+d_\ell n)$ with $n=f^{-1}m_x(h_\ell(s))$. The derivative of this block in $m_x(h_\ell(s))$ is positive and $h_\ell'(s)>0$. At derivative order $k$ the coefficient of $m_x^{(k)}$ is that positive derivative times $h_\ell'(s)^k$. Inversion of the positive definite response exchanges the two matrix prefixes. Consequently every prefix and the full matrix history can be reconstructed from the corresponding raw scalar derivative data and the chosen shifts, as in §8.

Freeze a numerical prefix $y$, with distinct transformed shifts $z_l$ of lengths $k_l$ and total length $r$. Let $F_y$ be the frozen derivative map and $Y_l$ the observed Taylor polynomial at $z_l$. Fixing $F_y(x)=y$ is equivalent to the affine equations $L_y(x)=0$ obtained by taking the prefixes of $P_x-Q_xY_l$. This follows because $Q_x(z_l)>0$ makes multiplication by its jet invertible. On the slice $E_y=\{L_y=0\}$, differentiation holding the data fixed gives

$$
D L_y=T(Q_x)D F_y,\qquad
J_{F_y}(x)=\frac{J_{L_y}}{\prod_l Q_x(z_l)^{k_l}}.
\tag{12.1}
$$

Indeed the term containing $\delta Q_x$ times $m_x-Y_l$ has zero observed jet. The remaining multiplication by $Q_x$ is lower triangular on each prefix with diagonal $Q_x(z_l)$. The rank is $r$ by §8, and the positive Gram Jacobian $J_{L_y}$ of the affine equations is constant on the slice.

Fix the seed and successively apply scalar coarea as in (8.3). Cached orders add no data. Within a batch the pending orders are fixed, and any unused orders can be filled by the next missing derivative at an allowed shift. The estimator ignores the padding. At each numerical prefix the next row is fixed, and its tangential gradient norm multiplies the previous Gram Jacobian to give the enlarged one. The resulting density on the frozen fiber is the prior density divided by $J_{F_y}$. For Borel dependence one can write $L_y=A_yx+b_y$, choose the minimum-norm solution when $A_y$ has full row rank, and apply Gram–Schmidt to the first independent coordinate vectors projected onto $\ker A_y$. This gives a Borel parametrization with orthonormal free coordinates. Rank-deficient affine systems contain no physical point on their level, by (12.1). Integrating the physical-domain indicator and the coarea weight in these coordinates gives a Borel kernel. Replay of the full matrices uses only the frozen scalar answers and seed.

For the uniform prior the normalizer on $\mathcal B\cap E_y$ cancels $J_{L_y}$. The conditional density is proportional to $\prod_l Q_x(z_l)^{k_l}$ with respect to intrinsic volume. Since $\lambda_-^q\le Q_x(z)\le(A+\lambda_+)^q$ for $0\le z\le A$, the density ratio on every nonnull section is bounded by a constant independent of $a$ and the spacing of the shifts.

At the padded history of length $m$ set $H(z)=\prod_l(z-z_l)^{k_l}$. Given any $x_0$ in the slice, the isomorphism of Proposition 9.1 solves $UQ_{x_0}-P_{x_0}V=H$. The vector $v=(U,V)$ is tangent to the affine slice since the ratio differential is $H/Q_{x_0}^2$. Its coefficient norm is bounded by a constant $K$ using compactness of $\mathcal B$ and the coefficient bound $(1+A)^m$ on $H$. If a proposed guess $g$ satisfies $|\rho(x_0)-g|\le k a^m$ at some point of the section, the affine function $L=P_x(0)-gQ_x(0)$ satisfies

$$
D L(v)=\frac{H(0)}{Q_{x_0}(0)}+(\rho(x_0)-g)V(0).
$$

Since $|H(0)|\ge a^m$, choosing $k>0$ small in terms of $K$ and $\sup_{\mathcal B}Q_x(0)$ bounds the gradient of $L$ along the slice below by a positive constant times $a^m$. The entire success set lies in $|L|\le ka^m\sup_{\mathcal B}Q_x(0)$, an affine slab of thickness at most a constant times $k$.

A slice meeting the radius-$R/2$ concentric ball cuts $\mathcal B$ in a $(d-m)$-ball of radius at least $\sqrt{3}R/2$. Its uniform mass in the slab is bounded by the thickness times its largest parallel section area divided by its volume, hence by a constant times $k/R$. The density ratio bound then gives conditional success probability at most $1/2$ for small fixed $k$. The inner-ball event has prior probability $2^{-d}$ and forces the encountered slice to meet it. Integrating over histories and the independent seed gives the strict tail lower bound at scale $\gamma k a^m$. The worst-case expected loss is at least the prior-average loss.

For the upper bound, a prefix at $z=a$ provides the moments of $(\lambda+a)^{-j}$ for $1\le j\le m$. The residual of the corresponding geometric sum is

$$
\frac1\lambda-\sum_{j=1}^m \frac{a^{j-1}}{(\lambda+a)^j}
=\frac{a^m}{\lambda(\lambda+a)^m}.
$$

For distinct shifts $z_l\in[a,2a]$, partial fractions give

$$
\frac1\lambda-\sum_l \frac{b_l}{\lambda+z_l}
=\frac{\prod_l z_l}{\lambda\prod_l(\lambda+z_l)},\qquad
b_l=\prod_{i\ne l}\frac{z_i}{z_i-z_l}.
$$

The bounds after integration are $a^m/\lambda_-^{m+1}$ and $(2a)^m/\lambda_-^{m+1}$, respectively, for $\rho$. The positive affine conversion completes the proof. Equilibrium normalization multiplies the error constants by the common capacity $C_\ast$. For fixed $\ell$, $a=h_\ell(s_{\min})\sim D_\ell\tau s_{\min}/2$, giving the same exponent in the positive Laplace cutoff.

## 13. An arbitrary terminal heat age at the original ports

**Theorem 13.1 (Terminal heat after adaptive frequencies).** On the zero-lead Householder family of Theorem 1.1 at the original design ports, a Borel protocol may acquire at most $2q-3$ informative frequency orders and then at most one full heat matrix at any positive age chosen from the frequency history. For any absolutely continuous prior on the chart and independent private seed, the joint probability of exact recovery of $\mathcal D_0(j)$ is zero. For each fixed deterministic policy, prior-almost every physical model has arbitrarily close physical siblings with the same full transcript and different $\mathcal D_0(j)$.

*Proof.* With the fixed mass normalization the one variable heat block is the scalar $A_t(x)=\sum_i\alpha_i\Phi_t(\lambda_i)$ by Theorem 1.1. Its Chebyshev series is entire in the atom argument and analytic jointly in the model and positive age by local Gaussian domination. Fix a frequency history of total length $r\le2q-3$, and a positive age $t$. For each model on its affine frequency slice, use the polynomial isomorphism from the proof of Proposition 9.1 to solve

$$
H(z)=z\prod_l(z-z_l)^{k_l},\qquad UQ-PV=H.
$$

For small real $u$, the pencil $(P_u,Q_u)=(P+uU,Q+uV)$ preserves the frequencies and $\rho$. At a root $\xi_i=-\lambda_i$ of $Q$, $V(\xi_i)=-H(\xi_i)/(\alpha_iQ'(\xi_i))$. By Lagrange interpolation the coefficient $v_{q-1}$ of $z^{q-1}$ in $V$ is

$$
v_{q-1}=-\sum_i\frac{H(\xi_i)}{\alpha_iQ'(\xi_i)^2}\ne0
$$

because the numerator values all have the same strict sign.

The contour integral of $\Phi_t(-z)P_u(z)/Q_u(z)$ around all the roots of $Q_u$, divided by $2\pi i$, extends the scalar heat to an entire function of $u$. Monicity gives a common enclosing circle in each bounded parameter neighborhood, and the integrals agree by contour deformation. Let real $u$ diverge with sign opposite to $v_{q-1}$. By Rouché's theorem on a fixed circle containing the roots of $V$, $q-1$ roots stay bounded and the remaining root $\zeta_u$ is real and simple. The sum of roots gives $\zeta_u=-u v_{q-1}+O(1)\to+\infty$. The bounded roots contribute a bounded integral since $P_u/Q_u\to U/V$ on that fixed circle. The escaping residue is

$$
\frac{P_u(\zeta_u)}{Q_u'(\zeta_u)}
=\frac{uH(\zeta_u)}{Q(\zeta_u)Q_u'(\zeta_u)}
\sim -v_{q-1}^{-1}\zeta_u^{\deg H-2q+2}.
$$

The terms of the Chebyshev series at $\Phi_t(-\zeta_u)$ are positive, and the term of each fixed index $b$ grows as a positive constant times $\zeta_u^b$. Thus the escaping contribution is unbounded in absolute value. The identity theorem gives nonconstancy on every physical pencil segment.

The restriction of $\rho$ to each frozen frequency slice is regular by §8. The pencil nonconstancy gives a point of rank two for $(A_t,\rho)$ in every connected component of the physical slice, since some derivative tangent to the constant-$\rho$ level is nonzero. The analytic rank-drop set is therefore intrinsically null on each component. There are countably many components since the physical slice is open in its affine space.

Fix the seed and condition on the numerical frequency prefix using (8.3). The event of stopping at a particular length and taking heat is measurable in that prefix. One may pad the frequency process for the prefix integration and keep the original stop and age. On the heat branch the chosen $t$ is fixed given the prefix, so its rank-drop set is null under the conditional distribution. On the regular part, scalar coarea in $A_t$ gives absolutely continuous mass on the local joint observation fibers, where $\rho$ is a submersion. The target guess is fixed by the frequency history and heat value and its $\rho$-level has measure zero on those fibers. The frequency-only branch uses regularity of $\rho$ on its frequency slice directly. Parametric submersion charts with $t>0$ as an additional parameter yield Borel fiber integrals on the regular part, using a countable cover as in §8. Integrating over histories and the independent seed proves the zero-success statement. At the encountered regular points for a deterministic policy, varying $\rho$ along the local joint fiber gives the siblings. Their equal scalar answers reproduce the full matrix transcript and the same chosen age.

## 14. Two mixed rank degeneracies at a single positive-length model

**Proposition 14.1 (Stationarity of DC on mixed observation fibers).** There are a strictly positive two-atom model with common positive lead length, a positive frequency, and two distinct positive heat ages such that at either age the frequency and heat observations have joint rank two in the physical chart. At both schedules the augmented map that adds DC dissipation still has rank two. In particular the DC differential along the local one-dimensional observation fiber vanishes at the model. The observations are full matrices at all degree-one tips.

*Proof.* Take $\tau=1$, $\lambda_0=1$, $\Lambda>1$, and a large $D=D_0>4\Lambda$. Set $s=\operatorname{arcosh}^2(1+1/D)$, so at zero lead length the frequency row, up to a known positive factor, is $g(\lambda)=1/(\lambda+1)$. The DC row is $f_0(\lambda)=1/\lambda$ up to a positive factor, and the mass row is $1$. At $t=Du/2$, the scaled heat row is

$$
H_D(\lambda,u)=\frac D2\Phi_{Du/2}(\lambda)
=\sum_{k\in\mathbb Z}\exp\!\left[-\frac{Du}{2}\big(\arccos(1-\lambda/D)+2\pi k\big)^2\right].
$$

On a small complex disk about $1$, the analytic inverse of $x\mapsto1-\cos\sqrt{x}$ gives $\arccos(1-\lambda/D)^2=2\lambda/D+O(D^{-2})$. Choose the angle positive on the real neighborhood. The real part of each squared shifted angle for $k\ne0$ is bounded below by a positive constant times $k^2$ for large $D$. The tail is exponentially small in $D$, uniformly on compact positive $u$ intervals. The principal term tends to $e^{-u\lambda}$, and Cauchy estimates give convergence through three $\lambda$ derivatives on a smaller disk.

At $\lambda=1$ use derivative order for Wronskian rows. After expansion along the constant column, dividing derivative row $k$ by $(-1)^k k!$ and the other columns by their first signed derivative gives, for $(1,f_0,g,e^{-u\lambda})$ and $(1,g,e^{-u\lambda})$, the normalized determinants

$$
-\frac12\left(\frac{u^2}{6}-\frac{3u}{4}+\frac12\right),
\qquad \frac{u-1}{2}.
$$

The quadratic in parentheses takes values $1/32,-1/25$ at the ends of $I_1=[3/4,9/10]$ and $-1/4,1/6$ at the ends of $I_2=[3,4]$. The second determinant is bounded away from zero on both intervals. All normalization factors have fixed sign. For large fixed $D$ these endpoint sign changes and observation nonvanishing hold with $H_D$.

Choose the two atoms $1,1+\delta$ with equal positive weights $\alpha_1,\alpha_2$. For the four rows the independent-weight Jacobian, in the column order of value and weighted derivative at each successive atom, has determinant $\alpha_1\alpha_2\delta^4 W_4/12+O(\delta^5)$, where $W_4$ is the Wronskian at $1$. Indeed, after factoring the weights, subtract the first value and $\delta$ times the first derivative from the second value column. Subtract the first derivative and $2/\delta$ times the new value column from the second derivative column. The resulting leading columns are $\delta^2 V''/2$ and $\delta^2 V'''/6$ for the column $V$ of function values. For the three observation rows including mass, the minor on the first three columns is $\alpha_1\delta^2 W_3/2+O(\delta^3)$. The remainders are uniform for $u\in I_1\cup I_2$. Small positive $\delta$ preserves both sign changes and the nonzero minor, with distinct atoms obeying the physical margins. Restricting to the kernel of the mass row drops the rank by one and retains the augmented sign changes in the normalized coordinates.

Keep that model and the actual frequency $s$ fixed as $\ell$ increases from zero. The response Jacobian is continuous by (6.1). Equations (6.3)–(6.4) give uniform continuity of the heat Jacobian at $\ell=0$ on the compact positive ages in question. On the rays of the contour the mixed length and model derivative has majorant $C(1+\varrho)e^{t_{\min}\varrho\cos\theta}$, where $\varrho$ is the radius and $t_{\min}>0$ is the least age. The DC Jacobian gains only the fixed load factor, since the lead term is independent of the atoms and weights. Thus one sufficiently small positive $\ell$ keeps observation rank two throughout both intervals and preserves opposite signs at the ends of each interval for the augmented determinant. Continuity gives an interior zero in each interval. By (6.1) and (6.4) the variable matrix parts are in the fixed span of $ee^\top$. Congruence and frequency matrix inversion preserve the observation fibers. Rank two gives their local one-dimensional manifolds, and the augmented rank condition gives the claimed tangent differential.

## 15. Sources and scope of the frequency and terminal heat results

These additions are repo-derived ordinary mathematical proofs. They use the physical lift and heat series of Theorem 1.1, the lead identities and contour estimates of Theorem 6.1, the full-matrix replay and adaptive coarea of §8, and the rational pencil of Proposition 9.1. Adaptive coarea on finite spectral families also appears in §18 of the companion. [Original lift](https://github.com/the-omega-institute/trureturing-source-theories/pull/137) · [Lead-tip extension](https://github.com/the-omega-institute/trureturing-source-theories/pull/142) · [Adaptive frequency and countable menus](https://github.com/the-omega-institute/trureturing-source-theories/pull/147) · [Companion](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#18-exact-cumulative-sampling-of-scalar-heat-and-boundary-resolvent)

Codex composed this append from the research proof *metric-all-tip-adaptive-dc-20261201/quantitative-frequency-band.txt* (SHA-256 642abdd96e3f6ebb3cfb5a5b2794e990a16a77119d147a9a60235725eedfcacc) and its independent review *metric-quantitative-frequency-audit-20261201/audit.txt*. Sections 13 and 14 use the research proofs *adaptive-terminal-heat.txt* and *mixed-rank-obstruction.txt* from the same source directory, independently reviewed in *metric-terminal-heat-rank-audit-20261201/audit.txt* (SHA-256 2acea96b061518c1103c591372a518d31dd7fa81b7161daa706fd25d74968664).

Theorem 12.1 treats exact frequency data on a compact core family bounded away from zero in its positive atom spectrum. Theorem 13.1 applies at zero lead length for one heat readout at the end of the frequency stage. Proposition 14.1 establishes first-order stationarity on the mixed observation fibers. Higher-order behavior there, arbitrary interleaved heat schedules at the tips, and noisy frequency rates remain open in these arguments.

## 追加锚（本行以下为增补区）

## 16. Strict local minima of DC dissipation on mixed heat and frequency fibers

Proposition 14.1 gives two ages at which the DC differential vanishes along the mixed observation fiber of one positive-length model. The following theorem gives positive fiber curvature at both ages for a choice of the model in that construction.

**Theorem 16.1 (Two nondegenerate DC minima at one model).** In the two-atom family of Proposition 14.1 there exist one strictly positive passive Kirchhoff model with a common lead length $\ell>0$, one positive Laplace shift $s_0$, and two ages $t_-$ and $t_+$. With the lift parameter $D$ and the age scale $u=2t/D$ of that proposition, $2t_-/D\in(3/4,9/10)$ and $2t_+/D\in(3,4)$. For each of the two schedules $(s_0,t_\pm)$, the full frequency matrix and full impulse heat matrix are measured at all degree-one tips. In the physical law chart the joint observation map has rank two at the model, and ordinary DC dissipation for the prescribed nonzero balanced current has a nondegenerate strict local minimum there on the corresponding one-dimensional observation fiber. The same holds for equilibrium-normalized dissipation. In every regular $C^2$ local fiber coordinate $z$ centered at the model, either dissipation $E$ satisfies $E(z)=E(0)+c z^2+o(z^2)$ with $c>0$. Each sufficiently small positive increment $\eta$ has exactly two preimages in a sufficiently small fiber neighborhood, with coordinates $z_\pm=\pm\sqrt{\eta/c}+o(\sqrt{\eta})$.

*Proof.* Use the fixed design masses $M$, port inclusion $J$, nonzero balanced current $j$, and $Q=M^{-1/2}J$ of §§1 and 6. Set $\tau=1$, take two hidden vertices, and choose $\Lambda>1$. Use ordered probability laws $\mu=p\delta_a+(1-p)\delta_b$ with $0<p<1$ and $0<a<b<\Lambda$. For a scalar function $k$ write $M_k=\int k\,d\mu$. The base law has $p=1/2$, $a=1$, and $b=1+\delta$ for a small $\delta>0$ to be chosen. Realize the law at $v=Qj/\|Qj\|$ by the smooth Householder construction of §6. Writing $w=M^{1/2}\mathbf{1}/\|M^{1/2}\mathbf{1}\|$, the deviation of the normalized core Laplacian from $I-ww^\top$ has norm $\max(|a-1|,|b-1|)$. Keep this strictly below $\min_{i\ne k}w_iw_k$. Then each off-diagonal of the normalized Laplacian is strictly negative, so mass congruence yields a strictly positive complete core. These inequalities, the spectral cap and the weight and atom-order inequalities hold on a compact neighborhood of the base law once $\delta$ is chosen small enough.

*Zero-length rank and the fourth derivative.* Choose a large $D>4\Lambda$. Fix $s_0=\operatorname{arcosh}^2(1+1/D)$ and use $t=Du/2$. At $\ell=0$ the scalar rows for DC, frequency, and heat can be taken to be
$$
f(x)=\frac1x,\qquad g(x)=\frac1{x+1},\qquad
H_D(x,u)=\frac D2\Phi_{Du/2}(x).
$$
Include the constant row $1$ for mass. Theorem 1.1 gives the heat series
$$
H_D(x,u)=\sum_{k\in\mathbb Z}
  \exp\!\left[-\frac{Du}{2}\bigl(\theta_D(x)+2\pi k\bigr)^2\right],
\qquad \theta_D(x)=\arccos(1-x/D).
$$
On a small complex disk about $1$ the branch positive on the real interval satisfies $\theta_D(x)^2=2x/D+O(D^{-2})$. For $k\ne0$ the real parts of the shifted squares are bounded below by a positive constant times $k^2$ for large $D$. Hence the tail is exponentially small in $D$, uniformly for $u$ in compact positive intervals. The principal term converges to $h(x)=e^{-ux}$ uniformly on the disk. Cauchy's estimates on a smaller disk give convergence through four $x$ derivatives.

In the limiting Wronskians at $x=1$, expand along the constant column and divide derivative row $k$ by $(-1)^k k!$ and each other column by minus its first derivative at $1$. The normalized matrix from $(1,f,g,h)$ and the determinant from $(1,g,h)$ are
$$
\begin{pmatrix}
1&1&1\\
1&1/2&u/2\\
1&1/4&u^2/6
\end{pmatrix},
\qquad
\frac{u-1}{2}.
$$
The displayed matrix has determinant $-(2u^2-9u+6)/24$. Its simple roots $u_\pm^{(0)}=(9\pm\sqrt{33})/4$ lie in the interiors of the two prescribed intervals. All normalization factors have fixed nonzero sign. Take small disjoint closed brackets $J_\pm$ about the roots inside these intervals. The limiting augmented determinant changes sign across each bracket, and the observation Wronskian is nonzero throughout both brackets.

For the finite $D$ problem define the residual $F=f-A-Bg-C H_D(\cdot,u)$ by the three conditions $F(a)=F'(a)=F(b)=0$. Replacing the last condition by
$$
\frac{F(b)-F(a)-\delta F'(a)}{\delta^2}=0
$$
gives a system whose rows converge to value, first derivative, and half the second derivative at $1$ as $\delta\downarrow0$. Its limiting determinant after $D\to\infty$ is a nonzero multiple of the observation Wronskian. In this limit the coefficients of the normalized $g,h$ columns matching the first two normalized derivative rows of $f$ are $(u-2)/(u-1)$ and $1/(u-1)$. The fourth derivative residual in the same normalization is
$$
\frac{F^{(4)}(1)}{24}
=1-\frac{u-2}{8(u-1)}-\frac{u^3}{24(u-1)}
=\frac{21u-18-u^3}{24(u-1)}.
$$
Here $-f'(1)=1$. At either limiting root, the relation $2u^2-9u+6=0$ reduces this to $(5u-6)/(32(u-1))$. At the lower root the numerator and denominator are both negative, and at the upper root both are positive. Shrink $J_\pm$ so the limiting fourth derivative at $1$ has a positive lower bound on their union. Invertibility of the interpolation system and the convergence through four derivatives then give $F^{(4)}>0$ on $[a,b]$ for every $u\in J_-\cup J_+$, for all sufficiently large fixed $D$ and then sufficiently small $\delta>0$.

To track rank at these same parameter choices, use rows $(1,g,H_D,f)$ and let $V(x)$ be their column of values. In the independent-weight chart the Jacobian columns at the base are $V(a),pV'(a),V(b),(1-p)V'(b)$. Factor the positive weights from the derivative columns. Replace $V(b)$ by $V(b)-V(a)-\delta V'(a)$ and replace $V'(b)$ by $V'(b)-V'(a)$ minus $2/\delta$ times the new third column. The leading terms of the new columns are $\delta^2 V''(a)/2$ and $\delta^2 V'''(a)/6$. Thus the augmented determinant is $p(1-p)\delta^4 W_4/12+O(\delta^5)$, and the minor of the first three rows on the first three columns is $p\delta^2 W_3/2+O(\delta^3)$. The Wronskians $W_4,W_3$ are those of the four and three rows at $1$, with errors uniform on the brackets at fixed $D$. In the fixed-mass chart $(p,a,b)$ these are the determinant of $d(M_g,M_{H_D},M_f)$ and the $(p,a)$ minor of $d(M_g,M_{H_D})$, respectively. Indeed, subtract the second weight column from the first and expand the mass row at the second weight column. The heat convergence and the divided differences preserve the endpoint sign changes and the nonvanishing minor for sufficiently large $D$ and sufficiently small $\delta$. Fix one such pair $D,\delta$ satisfying the physical inequalities as well.

*Zero-length curvature.* At a zero of the augmented determinant the DC row is a linear combination of the three rows consisting of mass and the two observations. Its coefficients $A,B,C$ are determined by the first three columns, so the remaining column gives $F'(b)=0$. Both atoms are now double zeros of $F$. The endpoint curvatures have the exact expressions
$$
\begin{aligned}
F''(a)&=\delta^2\int_0^1 r(1-r)^2 F^{(4)}(a+\delta r)\,dr,\\
F''(b)&=\delta^2\int_0^1 r^2(1-r) F^{(4)}(a+\delta r)\,dr .
\end{aligned}
$$
To see this, integrate the fourth derivative of $r\mapsto F(a+\delta r)$ against each cubic weight by parts. The weights vanish at both endpoints, and the function and its first derivative vanish there. The endpoint derivatives of the first weight are $1,0$, and those of the second are $0,-1$, leaving precisely the indicated second derivatives after rescaling. Both integrals are strictly positive.

Along the observation fiber at this age, $M_f-M_F=A+B M_g+C M_{H_D}$ is constant, with the coefficients evaluated at the stationary law and held fixed. For any regular parametrization of the fiber, differentiating twice there gives
$$
\frac{d^2 M_f}{dz^2}
=p F''(a)\left(\frac{da}{dz}\right)^2
 +(1-p)F''(b)\left(\frac{db}{dz}\right)^2.
$$
Terms involving $F$ and $F'$ vanish at the two atoms. If both atom velocities vanish, the fixed frequency moment gives $(g(a)-g(b))\,dp/dz=0$. The two atoms are distinct and $g$ is strictly decreasing, so the whole tangent would vanish. The displayed curvature is therefore positive at every stationary age in the two brackets at zero length.

*Continuation for the actual tip heat matrix.* Keep $D$, $s_0$, and the base law fixed. Attach to each old port $i$ a lead of common length $\ell$, conductivity $\kappa m_i$ for a fixed $\kappa>0$, and heat capacity density $\kappa m_i$. As in §6 use $D_\ell=D-2\kappa\ell\sum_{i\in B}m_i/\sum_i m_i$. For small $\ell$ it exceeds $4\Lambda$ and the core loop conductivities $(D_\ell m_i-L_{ii})/2$ are uniformly positive on the chosen law neighborhood. The capacity of the leads exactly compensates the reduction in core capacity, leaving $C_* =D\sum_i m_i/2$. The tips are precisely all degree-one vertices. Each lead carries the imposed current at its tip in the steady problem. Equation (6.1) and the steady formula in §6 give the following scalar coordinates for the frequency observation and the ordinary dissipation:
$$
G_\ell=\int \frac{d\mu(x)}{x+h_\ell(s_0)},\qquad
E_\ell=\|Qj\|^2 M_f+\ell\sum_{i\in B}\frac{j_i^2}{\kappa m_i},
\qquad
h_\ell(s)=D_\ell\bigl(\cosh\sqrt{s}-1\bigr).
$$
In (6.2) the scalar response is a strictly increasing function of $G_\ell$ at $s_0>0$. Its derivative is $a_\ell^2 f_{\rm lift}(s_0)^{-1}/(1+d_\ell n)^2>0$, where $f_{\rm lift}(s)=\sqrt{s}/\sinh\sqrt{s}$. The law-dependent part of the normalized response is in the fixed direction $ee^\top$, where $e=J^\top v$. Equation (6.4) gives the same fixed direction for differences of heat matrices. Thus the full matrices at fixed length and age have exactly the local fibers of
$$
O_{\ell,u}=\left(G_\ell,\frac D2 e^\top\widehat H_{\rm tip}(Du/2)e\right).
$$
The fixed mass congruence and inversion of a positive definite response preserve these fibers and the observation rank when frequency is read as admittance. At zero length the second scalar coordinate is $M_{H_D}$.

We establish continuity of $O_{\ell,u}$ and its first two law derivatives down to $\ell=0$, uniformly on the compact age brackets and a compact law neighborhood. Let $y=(p,a,b)$ and use the sector $|s|\ge1$, $|\arg s|\le\theta$ with $\pi/2<\theta<\pi$. For the weak form use the norm with square equal to the energy plus $|s|$ times the mass norm squared. After rotation by $e^{-i\arg(s)/2}$ the real part of the shifted form bounds this norm squared below by a factor $\cos(\theta/2)$. Old-port traces are uniformly bounded in this norm by using fixed core intervals. By (6.1) the matrix $T$ is the old-port trace response on the augmented graph with no tip load. Tip traces are bounded as well by the lead estimate in §6.

The core coefficients are smooth in $y$. The length dependence on the core is an additive affine term in each loop coefficient, independent of $y$. For the core, all form derivatives up to two law derivatives and one length derivative, including mixed derivatives of these orders, are therefore bounded relative to the same energy-plus-mass norm. For the augmented form at a fixed length the analogous law derivatives have uniform bounds, since the lead coefficients are independent of $y$. Applying the inverse derivative identity to the coercive form operators, and then taking traces, gives
$$
\partial_y^\beta N,\quad
\partial_y^\beta\partial_\ell N,\quad
\partial_y^\beta T=O(1),\qquad |\beta|\le2,
$$
where $\beta$ is a law multi-index. Each differentiated inverse is a sum of products of bounded inverses and bounded differentiated forms in the form norm and its dual. The length derivatives here use the fixed core domain.

With the transfer factors of (6.1), write $P=(I+d_\ell N)^{-1}=I-d_\ell T$. The sector bounds for $\tanh$ and $\operatorname{sech}$ give $d_\ell=O(|s|^{1/2})$, $\partial_\ell d_\ell=O(|s|)$, $\partial_\ell(a_\ell^2)=O(|s|^{1/2})$, and $\partial_\ell b_\ell=O(1)$. Consequently $P$ and its first two law derivatives are $O(1+|s|^{1/2})$. Using
$$
\partial_\ell T=P(\partial_\ell N)P-(\partial_\ell d_\ell)T^2
$$
and differentiating in $y$ gives at most two factors of order $1+|s|^{1/2}$ per product in the first term. Substitution in (6.1) gives the uniform estimate
$$
\bigl\|\partial_y^\beta\partial_\ell\widehat R_{\rm tip}(s)\bigr\|
\le C(1+|s|),\qquad |\beta|\le2 .
$$
At each point on the contour of (6.4), (6.1) gives joint continuity down to $\ell=0$ with the collapsed-core interpretation there. On its rays the last estimate times the heat exponential is bounded by $C(1+\rho)e^{t_{\min}\rho\cos\theta}$ with $\rho=|s|$ and $t_{\min}>0$ the least age used. The finite connecting arc has a uniform bound. The same argument bounds the tip resolvent and its first two law derivatives there, either by trace and coercivity or by (6.1). Differentiation under (6.4) and dominated convergence yield the required continuity and uniform $O(\ell)$ differences from zero length for the heat matrix and its first two law derivatives. The positive real frequency formula gives the corresponding continuity for $G_\ell$.

*Persistence of the minima.* The observation minor on $(p,a)$ stays nonzero at the base law on both brackets, and the determinant of $d(O_{\ell,u},M_f)$ retains opposite endpoint signs on each bracket for small $\ell$. At each such length the determinant has an interior zero in each bracket. At a zero the observation rank is two and $dM_f$ vanishes on its one-dimensional kernel. Use $b$ as a local coordinate on the exact observation fiber through the base law. If $B_0$ denotes the $(p,a)$ observation Jacobian and $\xi$ is the fiber tangent with last coordinate one, the $(p,a)$ components of the velocity and acceleration are
$$
-B_0^{-1}\partial_b O_{\ell,u},
\qquad
-B_0^{-1}d_y^2O_{\ell,u}[\xi,\xi].
$$
Thus the fiber second derivative of $M_f$ at the base varies continuously with $\ell$ and $u$. If nonpositive curvature occurred at stationary ages for arbitrarily small positive lengths, compactness would give a limit age in one bracket with zero augmented determinant at zero length and nonpositive curvature. This contradicts the zero-length curvature identity. Therefore one sufficiently short positive length works at both stationary ages, for the same base law and shift. The two ages are distinct because their scaled brackets are disjoint. The steady formula for $E_\ell$ and multiplication by the common capacity $C_*$ preserve positivity of the curvature.

A regular change of fiber coordinate at a stationary point multiplies the Hessian by the square of its nonzero first derivative. Taylor's theorem gives the asserted quadratic expansion and $E'(z)=2cz+o(z)$. The derivative signs on the two sides give the two nearby preimages of every sufficiently small positive increment. Inverting the quadratic expansion on these branches gives their stated displacement. $\square$

## 17. Physical scope and sources of the mixed-fiber minima

The parameters, conductance lift and stationary-age construction come from the pinned Theory PR #151, commit b3890d29b8998acb2b9355633432530f8e8f564d. The curvature argument extends Proposition 14.1 using Theorem 1.1 for the zero-length heat series and §6 for the lead transfer, contour and steady pairing. [Theorem 1.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3890d29b8998acb2b9355633432530f8e8f564d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L15-L47) · [§6](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3890d29b8998acb2b9355633432530f8e8f564d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L178-L283) · [Proposition 14.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3890d29b8998acb2b9355633432530f8e8f564d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L509-L533)

The result is local in the ordered two-atom family of passive equilateral Kirchhoff cores with proportional leads and fixed total heat capacity. Each fiber fixes one positive Laplace shift and one exact impulse heat age in its own schedule, using full matrices at every lead tip. The DC target is dissipation for the prescribed balanced current.

This extension is a repository-derived mathematical proof. Codex audited the research draft proof.txt, with SHA-256 4861e6f61dc66af1fe5cc1370c3de1529a405ae08c89d6ef1ff0c7cd9e27e1b3 and prepared the append from that audit.

## 18. One arbitrary terminal heat age at the lead tips

**Theorem 18.1 (Terminal heat after adaptive frequencies at positive lead length).** Fix the design parameters of §§6 and 8, the nonzero balanced current $j$, and any common lead length $\ell>0$ satisfying $D_\ell=D_0-2\kappa\ell\sum_{i\in B}m_i/\sum_v m_v>4\Lambda$. Take the full Householder chart $\Omega$ of §8 with strictly positive weights of total mass one and distinct ordered atoms in the fixed interval $I$. A Borel protocol may acquire at most $2q-3$ informative positive-frequency orders under the prefix convention of §8 and then at most one full heat matrix at the lead tips, at any finite positive age selected from its frequency history and independent seed. The probability of exact recovery of $\mathcal D_j$ is zero under every absolutely continuous prior on $\Omega$. For each fixed deterministic policy, prior-almost every model has arbitrarily close physical siblings with the same full transcript and different $\mathcal D_j$. Both conclusions also hold for full DC admittance and equilibrium-normalized dissipation.

*Physical chart and frequency fibers.* The interval $I$ has closure in $(0,\Lambda)$ and radius smaller than the Householder conductance margin of §8. Thus $\|S\|<\Lambda$, every complete-core edge has positive conductivity, and each loop conductivity is at least $(D_\ell-\Lambda)m_v/2$. The leads have conductivity $\kappa m_i$, all capacity densities are $\tau$ times the corresponding conductivity, and the total capacity is $C_*=\tau D_0\sum_v m_v/2$. These inequalities and the lead formula apply throughout the stated length range. The measured tips are precisely the degree-one vertices. The analytic atom chart is equivalent to the analytic coefficient chart of coprime monic fractions
$$
m(h)=\frac{P(h)}{Q(h)}=\sum_{i=1}^q\frac{\alpha_i}{h+\lambda_i},
\qquad \deg P=q-1,\qquad \deg Q=q .
$$
Indeed the inverse reads the simple ordered roots of $Q$ and their positive residues, which sum to one. The coefficient image is open. By the full-matrix conversions in (6.1) and (8.2), freezing a prefix is equivalent to fixing the jets of $m$ at distinct positive shifts $\zeta_l=h_\ell(s_l)$ through order $k_l-1$, where $r=\sum_l k_l\le 2q-3$ counts the informative orders. These jets impose affine equations in the coefficients by equating the jets of $P$ and of $Q$ times the prescribed local Taylor polynomial. The DC coordinate is $\rho=m(0)$. On each frozen slice $\rho$ is a submersion by the everywhere augmented rank in §8.

*Pencils and response subtraction.* Fix a base point on a slice and set
$$
H(h)=h\prod_l(h-\zeta_l)^{k_l},\qquad d=\deg H=r+1\le 2q-2 .
$$
For an empty prefix the product is one. The map $(U,V)\mapsto UQ-PV$ with $\deg U\le q-2$, $\deg V\le q-1$ is an isomorphism onto the polynomials of degree at most $2q-2$ by coprimality and dimension. Solve $UQ-PV=H$ and take $P_u=P+uU$, $Q_u=Q+uV$. The difference of the fractions is $uH/(QQ_u)$. For small real $u$ the coefficient chart remains physical and the pencil fixes the entire frequency prefix and $\rho$.

Write $v=[h^{q-1}]V$ and $w=[h^{q-2}]U$. At the roots $\xi_i=-\lambda_i$, $P(\xi_i)=\alpha_i Q'(\xi_i)$, so Lagrange interpolation gives
$$
v=-\sum_i\frac{H(\xi_i)}{\alpha_i Q'(\xi_i)^2},
\qquad \operatorname{sgn}v=(-1)^{d+1}.
$$
Comparison of the coefficients in degree $2q-2$ gives $w=v$ when $d<2q-2$ and $w=v+1$ when $d=2q-2$. In the latter case $r=2q-3\ge1$, so $H(-\lambda_i)>\lambda_i^{2q-2}$. Interpolation of $h^{q-1}$ gives $\sum_i\xi_i^{q-1}/Q'(\xi_i)=1$. Cauchy–Schwarz with $\sum_i\alpha_i=1$ now yields
$$
-v>\sum_i\frac{\lambda_i^{2q-2}}{\alpha_iQ'(\xi_i)^2}
\ge \left(\sum_i\frac{\xi_i^{q-1}}{Q'(\xi_i)}\right)^2=1 .
$$
Thus $v+\gamma w$ has the sign of $v$ for every $\gamma>0$.

Let $z=\sqrt{\tau s}$, $x=e^{-z}$, $y=e^{-2\ell z}$, $c=D_\ell/2$, $h=h_\ell(s)$, and $K=d_\ell f^{-1}$. For real $s>0$, the normalized tip response on the fixed direction $e$ is the scalar
$$
r_\ell(s,u)=b_\ell+a_\ell^2 f^{-1}\frac{P_u(h)}{Q_u(h)+K P_u(h)} .
$$
It results from the lead delivering $a_\ell$ times the tip load minus $d_\ell$ times the old port temperature to the core, and the tip temperature being $b_\ell$ times the tip load plus $a_\ell$ times the old port temperature. With $Z_0=Q(h)+K P(h)$ and $Z_1=V(h)+K U(h)$, cross multiplication cancels the two terms involving $K P P_u$ and gives
$$
r_\ell(s,u)-r_\ell(s,0)=a_\ell^2 f^{-1}\frac{uH(h)}{Z_0(Z_0+uZ_1)} .
\tag{18.1}
$$
The block on $e^\perp$ is common to all laws, both for the response and for the heat matrix by (6.4).

The hyperbolic factors in (18.1) satisfy
$$
h=c x^{-1}(1-x)^2,\qquad
K=\frac{\kappa}{2}x^{-1}(1-x^2)\frac{1-y}{1+y},\qquad
a_\ell^2 f^{-1}=\frac{2}{z}y x^{-1}\frac{1-x^2}{(1+y)^2}.
$$
Write $Z_0=x^{-q}F_0(x,y)$, $Z_1=x^{-(q-1)}F_1(x,y)$ and $H(h)=x^{-d}F_H(x)$. These functions are analytic near the origin and
$$
F_0(0,0)=c^q+\frac{\kappa}{2}c^{q-1}>0,\quad
F_1(0,0)=c^{q-1}\left(v+\frac{\kappa}{2c}w\right),\quad
F_H(0)=c^d>0 .
$$
In particular $F_1(0,0)$ has sign $(-1)^{d+1}$. Thus the response difference is $z^{-1}y x^{2q-1-d}$ times a function holomorphic in $(u,x,y)$ near the origin. Its $k$th Taylor coefficient in $u$, for $k\ge1$, is
$$
[u^k](r_\ell(s,u)-r_\ell(s,0))
=B_k z^{-1}y x^{2q-1-d+k-1}W(x,y)G(x,y)^{k-1},
\quad
B_k=\frac{2F_H(0)}{F_0(0,0)^2}
       \left(-\frac{F_1(0,0)}{F_0(0,0)}\right)^{k-1},
\tag{18.2}
$$
where
$$
W=\frac{1-x^2}{(1+y)^2}\frac{F_H(x)}{F_H(0)}
       \left(\frac{F_0(0,0)}{F_0(x,y)}\right)^2,
\qquad
G=\frac{F_1(x,y)}{F_1(0,0)}\frac{F_0(0,0)}{F_0(x,y)} .
$$
Both $W$ and $G$ equal one at the origin. The coefficient $B_k$ has sign $(-1)^{d(k-1)}$.

*Gaussian inversion and dominance at fixed age.* For $L>0$ the Gaussian integral gives
$$
\int_0^\infty e^{-st}\frac{e^{-\tau L^2/(4t)}}{\sqrt{\pi\tau t}}\,dt
=\frac{e^{-L\sqrt{\tau s}}}{\sqrt{\tau s}}\qquad (s>0).
\tag{18.3}
$$
Expand the holomorphic factor of $z^{-1}y x^{2q-1-d}$ from (18.1) in $x,y$. On a fixed smaller closed parameter disk in $u$, its coefficients are holomorphic on a neighborhood of the disk and bounded by $C R^{-m-n}$ for some $R>0$. Each term has length $2\ell+2q-1-d+m+2\ell n$ for $m,n\ge0$. Since the increment is at least $\min(1,2\ell)(m+n)$, the resulting Gaussian series converges absolutely and uniformly on the closed parameter disk and each compact positive age interval. The series of exponentially weighted absolute integrals is finite for all sufficiently large real $s$, by (18.3) and $e^{-\sqrt{\tau s}},e^{-2\ell\sqrt{\tau s}}<R$. For real physical $u$, the actual scalar heat $A_t(u)=e^\top\widehat H_{\rm tip}(t;u)e$ is continuous for $t>0$. It is nonnegative by its spectral representation, with finite Laplace integral $r_\ell(s,u)$ for $s>0$ by the trace form argument of Theorem 1.1. Its difference at $u$ and zero is therefore exponentially integrable in absolute value. Uniqueness of the Laplace transform identifies $A_t(u)-A_t(0)$ with the Gaussian series at every $t>0$. Normal convergence gives a holomorphic germ in $u$ and justifies extraction of its Taylor coefficients.

Let $L_k=2\ell+2q-1-d+k-1\ge 2\ell+k$ and write $W G^{k-1}=\sum_{m,n\ge0}c_{mn}^{(k)}x^my^n$. On the bidisk of radii $\delta/k$ for sufficiently small fixed $\delta>0$, $W$ is bounded and $|G|\le 1+C\delta/k$. Cauchy's estimate therefore gives
$$
c_{00}^{(k)}=1,\qquad |c_{mn}^{(k)}|\le C_1(k/\delta)^{m+n}
$$
with $C_1$ independent of $k,m,n$. By (18.2)–(18.3),
$$
[u^k]\bigl(A_t(u)-A_t(0)\bigr)=
\frac{B_k}{\sqrt{\pi\tau t}}
\sum_{m,n\ge0} c_{mn}^{(k)}
   \exp\!\left[-\frac{\tau(L_k+m+2\ell n)^2}{4t}\right].
\tag{18.4}
$$
The pair $(0,0)$ uniquely gives the shortest length for each $k$. If $2\ell$ is rational, different pairs can give the same larger length. The absolute estimates apply to the individual terms and hence also to any grouping by length. Relative to the absolute value of the $(0,0)$ term, the absolute sum of all the other terms is at most
$$
C_1\sum_{m+n>0}
  \left(\frac{k}{\delta}e^{-\tau L_k/(2t)}\right)^m
  \left(\frac{k}{\delta}e^{-\tau\ell L_k/t}\right)^n .
$$
Both geometric ratios tend to zero as $k\to\infty$ for every fixed finite $t>0$ and every fixed $\ell>0$. Thus the coefficients in (18.4) are nonzero for all sufficiently large $k$ at every base law and age. In particular $A_t$ is nonconstant on each local physical pencil preserving the frequencies and $\rho$.

*Analytic rank and adaptive recovery.* At fixed positive $\ell$, the edge intervals and continuous edgewise $H^1$ form domain are fixed. Near any real model the positive edge conductivities are analytic in the law and extend to complex parameters. On the contour of (6.4) a small complex perturbation changes the shifted form by a uniformly small relative amount in the base energy-plus-$|s|$-mass norm. Rotation by $e^{-i\arg(s)/2}$ gives coercivity at the real base and keeps a uniform positive coercivity constant after shrinking the parameter neighborhood. The tip traces are bounded in the same norm for $|s|\ge1$. The inverse form operator is locally holomorphic by its Neumann series, and the resulting tip response is uniformly bounded on the contour. Exponential decay on the rays makes (6.4) locally holomorphic in the law for every positive age, with the heat and its law derivatives continuous in positive age by local domination.

A frozen frequency fiber is relatively open in its affine coefficient space and has dimension $2q-1-r\ge2$. On each connected component the nonconstant pencil gives a point where $dA_t$ is nonzero on a tangent direction annihilated by $d\rho$. Since $\rho$ is a submersion on the fiber, $(\rho,A_t)$ has rank two there. Some analytic two-row minor is therefore nontrivial on that component, and the set where the pair drops rank has intrinsic volume zero. The components are countable.

Fix the seed and replay the frequency protocol as in §8, using the unseen scalar orders and caching repeats. If the frequency stage terminates early, pad to $2q-3$ orders at fresh shifts and retain the original stop decision and chosen age. The replay and padding use frequency data alone, with the cache-only replay convention of §8 for infinite transcripts with finitely many acquisitions. Conditional on the padded numerical history, (8.3) gives an intrinsic density on the frozen fiber and fixes the presence or absence of heat and the age on the heat branch. On that branch the pushforward by $(\rho,A_t)$ is absolutely continuous in the plane. This follows by covering its regular set by countably many submersion charts and integrating in the remaining local coordinates. The estimator is a Borel function of the scalar heat and frozen history because the complementary heat block is common to the family. Its graph in the plane has measure zero. On the branch without heat a level of $\rho$ is already null by submersion. These are Borel events of the history and model. The coarea kernels of §8 and Fubini give probability zero, first for the fixed seed and then jointly with the independent seed.

For each deterministic policy, at almost every encountered model both scalars are regular as a pair on the frequency fiber on the heat branch. There $\rho$ varies locally at a fixed heat value. Without heat it varies locally on the frequency fiber itself. The resulting arbitrarily close siblings are physical and replay the original full transcript, including the chosen age, by equality of the scalar prefixes and heat when present. Equation (8.1) converts the variation of $\rho$ into different ordinary dissipation. Multiplication by $C_*$ gives the equilibrium-normalized result. Full DC admittance determines the prescribed balanced-load dissipation by its inverse on the balanced subspace. $\square$

This extension uses the pinned physical and full-frequency constructions and extends the terminal experiment of §13 to the stated positive lengths. The ordinary proof was independently audited from *proof.txt* (SHA-256 093c39b283ff317a47b0b16652423011f9bb9c02563c9a6a314e3b7988470c83). [§6](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3890d29b8998acb2b9355633432530f8e8f564d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L178-L283) · [§8](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3890d29b8998acb2b9355633432530f8e8f564d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L293-L373) · [§13](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3890d29b8998acb2b9355633432530f8e8f564d/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L477-L507)

## 追加锚（本行以下为增补区）

## 19. Exact reconstruction from frequencies and early heat at the lead tips

**Theorem 19.1 (Mixed and heat-only exact recovery).** Fix the physical $q$-atom Householder chart of §8 and a common lead length $\ell>0$ with $D_\ell>4\Lambda$. Prescribe full positive-frequency prefixes of total informative order $0\le r\le 2q-2$ under the convention of §8. Set $k=2q-1-r$ and fix $0<\tau_1<\cdots<\tau_k$. There is an $\varepsilon_*>0$ such that, for each $0<\varepsilon\le\varepsilon_*$, the prescribed prefixes and the full tip heat matrices at ages $t_i=\varepsilon\tau_i$ determine the entire ordered law and hence the full DC tip admittance. The exact decoder is Borel. The threshold is uniform over the entire chart and can be chosen uniformly for core shifts in a fixed compact subset of $(0,\infty)$ with total order $r$, including coincident shifts specified by a single prefix of the combined order. The case $r=0$ uses $2q-1$ heat ages alone.

*Proof.* For two laws, write $m_b=P_b/Q_b$, $b=0,1$, with $P_b,Q_b$ monic of degrees $q-1,q$. Let $\zeta_l=h_\ell(s_l)$ be the distinct core shifts with prefix orders $k_l$. By (8.2), equal frequency data give equal jets of $m_b$ at these shifts. Hence
$$
H=P_1Q_0-P_0Q_1=A\sum_{j=0}^{k-1}\beta_j h^j,\qquad
A(h)=\prod_l(h-\zeta_l)^{k_l}.
$$
Indeed $Q_0Q_1$ is nonzero at the shifts, and monicity gives $\deg H\le 2q-2$. For an empty prefix $A=1$. With $K=d_\ell f^{-1}$ and $h=h_\ell(s)$, subtract (6.2) for the two laws to obtain the scalar response difference on the fixed unit direction $e$,
$$
\Delta r(s)=a_\ell^2 f^{-1}
 \frac{H(h)}{(Q_0(h)+K P_0(h))(Q_1(h)+K P_1(h))}.
$$
The terms involving $K P_0P_1$ cancel, and the block on $e^\perp$ is common. For this pair of laws both denominator factors are fixed when we expand $H$ in the basis $A(h)h^j$.

Put $z=\sqrt{\tau s}$, $x=e^{-z}$, $y=e^{-2\ell z}$ and $c=D_\ell/2$. Set $X=c(1-x)^2$ and $B=(\kappa/2)(1-x^2)(1-y)/(1+y)$. Then $h=X/x$, $K=B/x$ and $a_\ell^2 f^{-1}=2yx^{-1}(1-x^2)/(z(1+y)^2)$. The rescaled denominator for law $b$ is
$$
F_b(x,y)=x^q(Q_b(h)+K P_b(h))
=\prod_a(X+\lambda_{b,a}x)+B\sum_a\alpha_{b,a}\prod_{a'\ne a}(X+\lambda_{b,a'}x).
$$
Both factors have the common constant term $F_*=c^q+(\kappa/2)c^{q-1}>0$. The formula is analytic on a common bidisk near zero and jointly continuous for atoms in $[0,\Lambda]$ and weights in the closed probability simplex. Compactness gives a smaller closed bidisk of radius $R>0$ on which $|F_b-F_*|\le F_*/2$ for every law. This bound persists as atoms coalesce or weights tend to zero.

The response column for $A(h)h^j$ is $C_j z^{-1}y x^{2q-1-r-j}W_j(x,y)$, where
$$
C_j=\frac{2c^{r+j}}{F_*^2},\qquad
W_j=\frac{1-x^2}{(1+y)^2}\,
     \frac{X^j\prod_l(X-\zeta_l x)^{k_l}}{c^{r+j}}\,
     \frac{F_*^2}{F_0F_1}.
$$
Here $C_j>0$ and $W_j(0,0)=1$. Cauchy's bound gives $|[x^my^n]W_j|\le C R^{-(m+n)}$ uniformly in $j$, both laws and the stated compact shift lists. Each monomial has Gaussian length $L_j+m+2\ell n$, where $L_j=2\ell+2q-1-r-j\ge 2\ell+1$. By the Laplace pair (18.3), its inverse has Gaussian factor $(\pi\tau t)^{-1/2}\exp[-\tau(L_j+m+2\ell n)^2/(4t)]$. The series converges absolutely and locally uniformly in $t>0$ by the coefficient bound and linear growth of the lengths. The absolute Laplace integrals are summable for large real $s$ since $x,y<R$. By the trace spectral representation in Theorem 1.1 and §6, each actual scalar heat is nonnegative and has finite Laplace integral $r_b(s)$. The heat difference and the Gaussian sum are therefore absolutely integrable with an exponential weight. Their Laplace transforms agree for large $s$, so uniqueness and continuity identify them for all $t>0$.

Thus the heat difference at $t_i$ is $\sum_j M_{ij}\beta_j$, with
$$
M_{ij}=\frac{C_j}{\sqrt{\pi\tau\varepsilon\tau_i}}\,
e^{-\tau L_j^2/(4\varepsilon\tau_i)}(1+E_{ij}),\qquad
\max_{i,j}|E_{ij}|=O(e^{-\gamma/\varepsilon})
$$
for some $\gamma>0$, uniformly in both laws and the stated shift lists. In fact, with $\delta=\min(1,2\ell)>0$, the squared length increment is at least $2(2\ell+1)\delta(m+n)$. After division by the shortest Gaussian the tail is bounded by $C\sum_{m+n>0}v^{m+n}$, where $v=R^{-1}\exp[-\tau(2\ell+1)\delta/(2\varepsilon\tau_k)]$. The shortest term is unique, even when longer lengths coincide.

Remove the positive row and column factors of $M$ and write $S_\pi=\sum_i L_{\pi(i)}^2/\tau_i$ for the cost of an assignment of columns to rows. For $i<i'$ and $L_{\pi(i)}>L_{\pi(i')}$, exchanging the two columns decreases the cost by $(1/\tau_i-1/\tau_{i'})(L_{\pi(i)}^2-L_{\pi(i')}^2)>0$. Since the columns are ordered by increasing $j$ and hence decreasing length, the unique minimum is the reverse assignment $\pi(i)=k-i$. Its sign is $(-1)^{k(k-1)/2}$. For $k\ge2$, the gap $\Delta=\min_{\pi\ne\mathrm{rev}}(S_\pi-S_{\mathrm{rev}})$ is positive. If $\eta=\max_{i,j}|E_{ij}|<1$, the sum of the absolute values of the other determinant terms divided by the absolute value of the reverse term is bounded by
$$
(k!-1)\left(\frac{1+\eta}{1-\eta}\right)^k e^{-\tau\Delta/(4\varepsilon)}.
$$
For all sufficiently small $\varepsilon$ this is strictly less than one, uniformly in the two laws. For $k=1$ the sole entry is positive when $\eta<1$. Thus $\det M$ has sign $(-1)^{k(k-1)/2}$ in the stated orders. Equal full heat matrices give $M\beta=0$ and hence $H=0$. Equality of the rational transforms gives equality of the ordered poles and positive residues.

The frequency and heat observations are continuous on the chart by (6.1), (8.2) and (6.4). On each set of a countable compact exhaustion the injective observation map has a continuous inverse on its compact image. These inverses give a Borel decoder on the union of the images. The recovered law determines the core and thus the DC tip admittance with the fixed leads. $\square$

**Proposition 19.2 (Matching lower count for fixed early schedules).** On the chart of Theorem 19.1, prescribe positive-frequency prefixes of total informative order $r$ and $k\ge0$ heat ages $\varepsilon\tau_i$ with fixed $0<\tau_1<\cdots<\tau_k$. If $r+k\le 2q-2$, then for all sufficiently small $\varepsilon>0$ the exact observation map has rank $r+k$ everywhere on the chart. Appending ordinary DC dissipation $\mathcal D_j$ at the fixed nonzero balanced load raises the rank by one. Every model has arbitrarily close physical models with the same full observations and different dissipation. Any Borel decoder has probability zero of recovering the exact dissipation under every absolutely continuous prior on the coefficient chart, also with an independent private seed.

*Proof.* At $(P,Q)$ the map from monic coefficient variations $(U,V)$ to $UQ-PV$ is an isomorphism onto the polynomials of degree at most $2q-2$. Its kernel is zero by coprimality and the degree bounds $\deg U\le q-2$, $\deg V\le q-1$, and the dimensions agree. By (8.2) the frequency rows differentiate to the prescribed jets of $(UQ-PV)/Q^2$, up to an invertible change of data coordinates. Hermite interpolation gives rank $r$. Their kernel corresponds to numerators $A(h)\sum_{j=0}^{2q-2-r}\beta_j h^j$ with $A$ as in Theorem 19.1. On this kernel the DC derivative is $\gamma A(0)\beta_0/Q(0)^2$ by (8.1), where $\gamma=\|M^{-1/2}Jj\|^2$ and $A(0)\ne0$.

For a kernel numerator $A(h)h^j$, take the affine coefficient pencil with variations $(U,V)$ supplied by the isomorphism. It stays physical locally and preserves the frequency prefixes exactly. Its two-law numerator is the pencil parameter times $A(h)h^j$. Divide the two-law heat formula by that parameter and take the limit. The Gaussian series converges locally uniformly in the coefficient pair by the bidisk bounds in Theorem 19.1, so the derivative is the column from that theorem with the two denominators equal at $(P,Q)$. The columns $j=1,\ldots,k$ all have zero DC derivative, and their heat matrix is invertible by the same strict reverse pairing of the distinct lengths $2\ell+2q-1-r-j$ with the distinct ages. The error bound is uniform over the chart. Column $0$ raises the rank by one because its DC derivative is nonzero. For $k=0$ only the frequency and DC rows are needed. The scalar rows give the stated ranks for full observations by the smooth frequency conversions and the fixed heat block on $e^\perp$.

The submersion theorem gives nearby physical models on each observation level where dissipation varies. In local coordinates for the augmented submersion, a decoder's success set is a graph over the observation coordinates in the DC coordinate, with the remaining chart coordinates free. It has zero volume by Fubini on a countable cover of such charts. Integrating over an independent seed preserves probability zero. $\square$

Theorem 2 of the separately audited companion *Sharp causal heat horizons at the tips of positive-length leads* (2026-12-01) proves the same two rank statements for arbitrary distinct ages in a uniform early interval, including arbitrarily small spacings. It also gives the zero-success result for Borel causal policies interleaving exact heat with positive-frequency prefixes in a compact transformed-shift range under the same total informative budget. Theorem 18.1 concerns one terminal heat readout at any finite positive age. [§18](#18-one-arbitrary-terminal-heat-age-at-the-lead-tips) · [§20](#20-sharp-deterministic-noise-modulus-for-early-mixed-lead-tip-data)

## 20. Sharp deterministic noise modulus for early mixed lead-tip data

**Theorem 20.1 (Minimax error from early mixed heat data).** Fix the physical $q$-atom Householder chart of §8, a nonzero balanced load $j$, and a common lead length $\ell>0$ with $D_\ell>4\Lambda$. Let $\mathcal B$ be any closed Euclidean ball of positive radius contained in the open monic coefficient chart. Use the fixed schedule of Theorem 19.1, with exact positive-frequency prefixes of total informative order $0\le r\le 2q-2$ and $k=2q-1-r$ heat ages $t_i=\varepsilon\tau_i$, where $0<\tau_1<\cdots<\tau_k$. At each age the normalized scalar heat value on the fixed direction $e$ is observed with arbitrary additive error of absolute value at most $\delta$.

For all sufficiently small $\varepsilon>0$ and all $\delta\ge0$, the minimax expected absolute error for ordinary DC dissipation $\mathcal D_j$ on $\mathcal B$ is bounded above and below by fixed positive constants times
$$
\min\{1,\ \delta\sqrt{\varepsilon}\,e^{E/\varepsilon}\},
\qquad
E=A_0b_k+\sum_{j=1}^{k-1}A_j(b_{k-j}-b_{k-j+1}),
$$
where
$$
L_j=2\ell+2q-1-r-j,\qquad A_j=\frac{\tau L_j^2}{4}\quad (0\le j<k),
\qquad b_i=\tau_i^{-1}\quad (1\le i\le k).
$$
Here $1/\tau$ is the common diffusivity. The constants depend on the fixed chart ball and design, independently of $\varepsilon$ and $\delta$. The infimum is over measurable estimators with an optional independent private seed, and the supremum is over models in $\mathcal B$ and admissible error vectors fixed before that seed. The expectation is over the seed. The same order holds with additive errors of norm at most $\delta$ per full tip heat matrix in any fixed matrix norm. Equilibrium normalization multiplies the risk by the fixed total capacity.

*Two-law heat differences and the DC coordinate.* The physical chart has positive weights of mass one, distinct ordered atoms in $I$, and the complete-core conductance margin of §§6, 8 and 12. The core edges, loops and leads have the fixed lengths of those sections and positive conductivity. The normalized tip heat matrix $\widehat H_{\rm tip}=M_B^{1/2}H_{\rm tip}M_B^{1/2}$ has a common block on $e^\perp$ by (6.1) and (6.4). Write $g_i(y)=e^\top\widehat H_{\rm tip}(\varepsilon\tau_i;y)e$ for the variable scalar at model $y$. The two monic polynomials in $m_y=P_y/Q_y$ have degrees $q-1,q$. Simple negative roots and their positive residues give the inverse of the coefficient chart, so a neighborhood of $\mathcal B$ is physical. In particular $Q_y(0)=\prod_a\lambda_a$ is bounded above and away from zero on $\mathcal B$.

At the prescribed transformed shifts $\zeta_l=h_\ell(s_l)>0$, equality of the exact full prefixes is equivalent by (8.2) to equality of the scalar jets of $m$ up to order $k_l-1$. The convention of §8 counts only the longest prefix at each distinct shift. For two laws $y_0,y_1$ with common prefixes, put
$$
A(h)=\prod_l(h-\zeta_l)^{k_l},
\qquad
P_1Q_0-P_0Q_1=A(h)\sum_{j=0}^{k-1}\beta_j h^j .
$$
Here $A=1$ for $r=0$ and $A(0)\ne0$ in all cases. Equation (8.1) gives
$$
\mathcal D_j(y_1)-\mathcal D_j(y_0)=
\frac{\gamma A(0)}{Q_0(0)Q_1(0)}\,\beta_0,
\qquad \gamma=\|M^{-1/2}Jj\|^2>0.
\tag{20.1}
$$

The two-law calculation of Theorem 19.1 gives $g(y_1)-g(y_0)=M(y_0,y_1)\beta$, where the column associated with $A(h)h^j$ satisfies
$$
 M_{ij}=\varepsilon^{-1/2}p_i C_j\,e^{-A_jb_i/\varepsilon}
            \bigl(1+O(e^{-c_0/\varepsilon})\bigr),
 \qquad p_i=(\pi\tau\tau_i)^{-1/2},\qquad
 C_j=\frac{2(D_\ell/2)^{r+j}}
 {\bigl((D_\ell/2)^q+(\kappa/2)(D_\ell/2)^{q-1}\bigr)^2}.
\tag{20.2}
$$
We use this matrix for every pair, including coincident laws. Indeed, in the two-law Laplace formula the columns are defined with numerator $A(h)h^j$ and the pair's two fixed denominators $Q_b(h)+d_\ell f^{-1}P_b(h)$. With $z=\sqrt{\tau s}$, $x=e^{-z}$ and $y=e^{-2\ell z}$ as in the proof of Theorem 19.1, the rescaled denominator factors have a common positive constant term that is independent of both monic coefficient vectors. A common small bidisk in $(x,y)$ keeps the factors bounded away from zero uniformly on a complex coefficient neighborhood of $\mathcal B\times\mathcal B$. Thus the Gaussian series for each column converges normally in these parameters at each positive age, by the uniform Cauchy bounds and the quadratic decay in the lengths $L_j+m+2\ell n$. This gives smooth dependence of $M$ at each fixed $\varepsilon$. For (20.2) the relative tail is bounded by the sum of $C R^{-(m+n)}\exp[-\tau L_j(m+2\ell n)/(2\varepsilon\tau_i)]$ over $m+n>0$, where $R>0$ is the common Cauchy radius. Since $L_j\ge 1+2\ell$ and $m+2\ell n\ge\min(1,2\ell)(m+n)$, the tail is exponentially small uniformly over the pairs, rows and columns.

*Inverse row and the earliest heat age.* Both sequences of exponent weights strictly decrease in their respective index orders. Factoring the positive row and column factors in (20.2) gives a unique minimizing reverse pairing for any square submatrix, with a fixed positive cost gap to the other permutations when the size exceeds one. For a size-$n$ minor, the reverse term has sign $(-1)^{n(n-1)/2}$, and all other terms divided by its absolute value have exponentially small absolute sum. Its magnitude is therefore comparable to $\varepsilon^{-n/2}$ times the exponential of minus the reverse cost divided by $\varepsilon$, uniformly on $\mathcal B\times\mathcal B$. The empty minor has determinant one and cost zero.

The full reverse cost is $F=\sum_{j=0}^{k-1}A_j b_{k-j}$. Let $G_i$ be the reverse cost of the minor that deletes row $i$ and column $0$. Deleting row $1$ leaves the componentwise smallest list of retained $b_i$, and hence minimizes $G_i$ because every remaining $A_j$ is positive. In particular $G_1=\sum_{j=1}^{k-1}A_j b_{k-j+1}$ and $F-G_1=E>0$. The cofactor formula gives
$$
 \|(M^{-1})_{0,*}\|_1\asymp \sqrt{\varepsilon}\,e^{E/\varepsilon},
 \qquad
 \left|\frac{\det M}{\det M_{2:k,\,1:k-1}}\right|
   \asymp \varepsilon^{-1/2}e^{-E/\varepsilon}.
\tag{20.3}
$$
Indeed the $i$th inverse entry in row $0$ has magnitude of order $\sqrt{\varepsilon}\,e^{(F-G_i)/\varepsilon}$, and the entry at $i=1$ gives the matching lower bound on the row norm. These formulas include $k=1$, in which case $E=A_0b_1$.

*Upper bound.* For fixed $\varepsilon,\delta$, a model in $\mathcal B$ is feasible if its frequency data equal the observed prefixes and each heat prediction is within $\delta$ of the corresponding reading. Feasibility is closed in data and model. Its projection onto data is closed because $\mathcal B$ is compact. The same argument with the additional closed model constraints $\mathcal D_j\le a$ or $\mathcal D_j\ge a$ gives Borel minimum and maximum feasible values of $\mathcal D_j$ on the valid data, for every real threshold $a$. The estimator takes the midpoint of those two values and uses a fixed default outside the valid data. Any two feasible models have common exact frequencies and heat differences bounded by $2\delta$ in each coordinate. Equations (20.1) and (20.3) bound their DC gap by $C\delta\sqrt{\varepsilon}\,e^{E/\varepsilon}$. The DC range on $\mathcal B$ also bounds their gap by a fixed constant. This gives the upper bound since the true model is feasible.

*Physical alternatives.* Fix an interior point $y_*=(P_*,Q_*)$ of $\mathcal B$. On pairs of polynomials with $\deg U\le q-2$ and $\deg V\le q-1$, the map $(U,V)\mapsto UQ_*-P_*V$ is an isomorphism onto the polynomials of degree at most $2q-2$, by coprimality and equal dimensions. Use it to define $(U(\beta),V(\beta))$ from $A(h)\sum_j\beta_j h^j$, and write $y_\beta=(P_*+U(\beta),Q_*+V(\beta))$. This affine parametrization lies in the exact frequency fiber. Fix a closed ball $\|\beta\|\le R_\beta$ about zero with an open neighborhood that maps into the interior of $\mathcal B$.

For a direction $w$ at $\beta$, the cross numerator of $y_{\beta+t w}$ and $y_\beta$ is exactly $t(U(w)Q_\beta-P_\beta V(w))$. Both laws preserve the prefixes, so this tangent polynomial is divisible by $A$. Define the matrix $S(\beta)$ by
$$
 U(w)Q_\beta-P_\beta V(w)=A(h)\sum_j (S(\beta)w)_j h^j.
$$
It is smooth and equals the identity at zero. Shrink the fixed ball if needed so that $S^{-1}$ is uniformly bounded there and defined on a neighborhood. Taking the difference quotient in the exact two-law formulas yields
$$
 d g(y_\beta)[w]=M(y_\beta,y_\beta)S(\beta)w,\qquad
 d\mathcal D_j(y_\beta)[w]=\frac{\gamma A(0)}{Q_\beta(0)^2}(S(\beta)w)_0 .
\tag{20.4}
$$
The brackets denote derivatives in the $\beta$ coordinates.

At each $\beta$ use $M=M(y_\beta,y_\beta)$ and choose the vector $\nu$ with $\nu_0=1$ and $(M\nu)_i=0$ for $2\le i\le k$. The minor in (20.3) is invertible. If $k>1$, each Cramer numerator for $\nu_j$, $j\ge1$, replaces column $j$ of that minor by column $0$. Its sorted column weights increase componentwise, with total increment $A_0-A_j$. Since every retained row weight is at least $b_k$, its reverse cost increases by at least $b_k(A_0-A_j)>0$. No power of $\varepsilon$ remains in the ratio of these same-size minors. Thus $\nu_j=O(e^{-b_k(A_0-A_j)/\varepsilon})$ uniformly. For $k=1$ set $\nu=(1)$.

The field $\beta'=S(\beta)^{-1}\nu(\beta)$ is smooth at each fixed sufficiently small $\varepsilon$ and has uniformly bounded speed $K_0$ on the chosen ball. The solution from $\beta(0)=0$ exists on $[0,s_*]$ with $s_*=R_\beta/(2\max(1,K_0))$. Indeed it stays within half the radius there by the speed bound. Any earlier finite maximal endpoint would have an interior limit by that same bound, at which local existence extends the solution. Along the curve all later heat values and the exact frequencies remain constant. The DC derivative in (20.4) has constant sign and its absolute value is bounded below. Block elimination gives $(M\nu)_1=\det M/\det M_{2:k,\,1:k-1}$. Consequently the models at times $0$ and $s$ have DC gap at least $c_Ds$, and their earliest heat values differ by at most $C_Hs\,\varepsilon^{-1/2}e^{-E/\varepsilon}$.

Set $u=\delta\sqrt{\varepsilon}\,e^{E/\varepsilon}$ and take $s=a\min(1,u)$ for a fixed $a>0$ with $a\le s_*$ and $C_Ha\le2$. The earliest heat gap is at most $2\delta$. Assign the midpoint of the two heat data vectors to both models by choosing separate permissible error vectors. Their exact prefixes already agree. These two physical inputs and their errors are fixed before the seed. The estimator therefore has the same output law on both inputs, and the sum of its two expected absolute errors is at least their DC gap by the triangle inequality. The larger expected error is at least $c_D a\min(1,u)/2$, giving the lower bound.

For full physical heat matrices, the model-dependent difference at each age is a scalar times $T=M_B^{-1/2}ee^\top M_B^{-1/2}$. The scalar projection $E\mapsto e^\top M_B^{1/2}EM_B^{1/2}e$ is bounded in any fixed matrix norm, so the upper bound applies after scaling the scalar error budget by a fixed constant. For the lower bound, a scalar midpoint perturbation of size $|\eta|$ is realized by $\eta T$ of norm $|\eta|\|T\|$. Rescaling the scalar budget by $\|T\|^{-1}$ gives the claimed matrix rate. $\square$

Sections 19 and 20 use the same fixed-mass equilateral Kirchhoff model as Theory #157 at `3dddd3b0c497de807abe1958b679d146b08a9c0c`. The core has unit edges of conductivity $-L_{uv}$, unit loops of conductivity $(D_\ell m_v-L_{vv})/2$, and leads of length $\ell$ and conductivity $\kappa m_i$. Here $D_\ell=D_0-2\kappa\ell\sum_{i\in B}m_i/\sum_v m_v>4\Lambda$, each interval has capacity density $\tau$ times its conductivity, and the common total capacity is $C_*=\tau D_0\sum_v m_v/2$. The constructions use the complete-core positivity margin over all distinct core vertices, the fixed mass congruence at the lead tips, and the DC and prefix identities (8.1)–(8.2). The Gaussian inversion uses (18.3). Section 20 applies the two-law matrix of Theorem 19.1 to bounded additive heat errors at the same fixed design. [Pinned Theory #157 source](https://github.com/the-omega-institute/trureturing-source-theories/blob/3dddd3b0c497de807abe1958b679d146b08a9c0c/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md) · [§1](#1-the-physical-lift-and-the-port-observables) · [§6](#6-mixed-heat-and-resolvent-data-at-every-lead-tip) · [§8](#8-sharp-exact-frequency-recovery-at-the-lead-tips) · [§12](#12-sharp-bounded-frequency-error-at-the-lead-tips) · [§19](#19-exact-reconstruction-from-frequencies-and-early-heat-at-the-lead-tips)

The archived drafts for the two theorems are `metric-positive-lead-all-terminal-ages-20261201/mixed-attainment.txt` (SHA-256 `b01e4ccede3c9aa898176aa7c30fc3a949c7b67a8b0bdf0f57c346a5f87c0469`) and `metric-early-heat-statistical-20261201/proof.txt` (SHA-256 `b69678482566dc90e43a576013f4caf853e90bb91f75790b3085decb2f80a127`). Proposition 19.2 comes from the independently checked `early-mixed-lower.txt` in the first archive (SHA-256 `1552ba4286ebd4857bfa1ef4fe2ea326615e2c4e0a285e00c416d000f536c768`). The causal companion is archived in `metric-horizon-heat-minimax-20261201/manuscript.txt` (SHA-256 `4b282c09782c051fc714f884cb0bdf8a908e4d9d9c5bb4013748a82f010db34d`). The corresponding independent Codex audits are `mixed-attainment-audit.txt` (SHA-256 `86144aec42b97d2a3221f9f2abcc1bba8f7df8907704e61c0984fa3d2eb72bfa`) and the two companion directories' `audit.txt` files (SHA-256 `371f58974b20372e504085c3a8cf894ae62c7b748cc9436087c559698d9bc689` and `ba565b30321a6b6e504d5ffaeb27dac1bfe839daeca6316bb7152493383e3911`, in the same order). All three audit sessions used `gpt-6.2-sol` with `xhigh` reasoning effort.

## 追加锚（本行以下为增补区）

## 21. Adaptive mixed DC inference at every lead tip

Fix the physical $q$-atom Householder family of §§6 and 8 with $q\ge 2$, $d=2q-1$, and a nonzero balanced load $j$ at the tips. Keep the design masses and physical parameters fixed, including any common lead length $\ell>0$ with $D_\ell>4\Lambda$. The atoms are distinct ordered rates in the fixed interval $I$ with closure in $(0,\Lambda)$, with the complete-core positivity margin of §8, and the weights are strictly positive and sum to one. Write $\Omega$ for the open chart in the monic coefficients of $m_x=P_x/Q_x$, with degrees $q-1,q$. Write $\rho(x)=m_x(0)$ and let $\mathcal D_j(x)$ be the ordinary DC dissipation in (8.1), a fixed affine function of $\rho$ with positive slope.

The measurements are exact full tip heat matrices at positive ages and exact full tip response or admittance jets at positive Laplace shifts $s$. Use the transformed core shift $\zeta=h_\ell(s)=D_\ell(\cosh\sqrt{\tau s}-1)$. One distinct heat age costs one informative order. Each distinct frequency costs the length of its longest acquired derivative prefix, including order zero. Repeated ages and acquired orders are served from the cache. A policy chooses the two kinds of measurement, their parameters and its stopping decisions by Borel functions of its actual data and an optional private seed independent of the model. Its estimate is a measurable function of the transcript and seed. Theory §8 gives Borel replay of an infinite cache-only tail from its finite informative history and fixed seed.

**Theorem 21.1 (One unrestricted heat age in any adaptive position).** Allow arbitrary positive core shifts and at most one distinct heat age at any finite positive time, with at most $d-1$ informative orders in total. Every policy in this experiment has joint prior-and-seed probability zero of exact recovery of $\mathcal D_j$ under every prior absolutely continuous in the chart $\Omega$. For each deterministic policy, at coefficient-Lebesgue-almost every model there are arbitrarily close physical models with the identical full transcript and different $\mathcal D_j$.

*Proof.* Positive lead elimination reduces each variable matrix block to the scalar in (1) of the companion proof. Frequency prefixes become scalar Hermite constraints and freeze affine coefficient slices. The §18 frequency-and-DC pencil rules out local heat constancy on those slices, which gives the intrinsic rank condition before heat. After heat, the next frequency row and DC restrict to the regular heat hypersurface. An open patch of restricted rank one would contain an open piece of a new affine frequency-and-DC level by the constant-rank theorem and equality of dimensions. This contradicts that same pencil. Analyticity gives intrinsic nullity of the defect set at each step. Successive scalar coarea weights the regular frozen history levels by the reciprocal Gram Jacobian and the history reachability indicator. The augmented rank makes the exact guess null on those levels, and the submersion theorem and replay give the sibling conclusion. The complete argument, including the measurable coarea kernels, is in §§1–3 of the companion. [Full proof](../metric-mixed-adaptive-unrestricted-20261202/proof.txt)

**Theorem 21.2 (Exponential band for early mixed inference and sharp DC risk).** Set $L=1+2\ell$ and $\beta=\tau(2L+1)/4$. There exist $\eta,T_0>0$ such that, for $0<T\le T_0$, allow any heat ages in $(0,T]$ and any transformed core shifts $0<\zeta\le\eta e^{\beta/T}$. For every frozen schedule with at most $d-1$ informative orders, the observation differential has rank equal to its informative count everywhere in $\Omega$, and appending $\rho$ increases the rank by one. Distinct ages require no minimum separation. In this regime arbitrary adaptive policies have joint exact success probability zero under every absolutely continuous prior, and each deterministic policy has arbitrarily close different-DC physical siblings with identical transcripts at every model in $\Omega$.

For the quantitative statement, choose one sufficiently small closed monic coefficient ball $\mathcal B\subset\Omega$ of positive radius and fix its uniform prior before the seed or query parameters. Impose a frequency-order cap $R\in\{0,\dots,d-1\}$ and a lower shift $a$ with $0<a\le1$ and $a\le\eta e^{\beta/T}$. There exist $c_1,c_2,c_3>0$, independent of $a,T,R$ and the policy, such that every allowed policy with a measurable real estimate $\widehat{\mathcal D}$, including estimates defined by cache replay, satisfies

$$
\Pr\bigl(\lvert\widehat{\mathcal D}-\mathcal D_j(X)\rvert>c_1 a^R\bigr)\ge c_3 .
$$

The minimax expected absolute loss on $\mathcal B$ satisfies

$$
c_1c_3 a^R\le
\inf_{\text{allowed policies}}\sup_{x\in\mathcal B}
\mathbb E_{\rm seed}\lvert\widehat{\mathcal D}-\mathcal D_j(x)\rvert
\le c_2 a^R .
$$

The same ball and uniform prior work for all bands and caps, with $a^0=1$.

*Proof.* A two-law numerator of degree $b$ has shortest Gaussian length $2\ell+d-b$. In the frequency-kernel columns the loss in exponent for each degree below the top is at least $\beta/t$. This controls the expanding shift band in derivative norms in $1/t$. Iterated row differences turn the exponential evaluation determinants into integrals over interlacing nodes. The comparison with pure exponentials stays relative as distinct ages coalesce. The highest heat columns give an invertible block and have zero DC derivative. The remaining constant numerator factor supplies the extra DC rank. For the lower bound, two-law elimination on each frozen level writes its portion in the prior ball as a Lipschitz graph over the free affine frequency coordinates. Relative heat determinants and the affine frequency coarea identity bound the conditional density ratio uniformly. Sections in the coordinate controlling DC have small success volume, with scale bounded below by $\prod_\zeta(\zeta/(1+\zeta))\ge 2^{-R}a^R$ when shifts are counted with their multiplicities. The inner ball has prior mass $2^{-d}$. A prefix of length $R$ at $\zeta=a$ and the finite geometric expansion of $1/\lambda$ give the upper bound, with a constant estimate for $R=0$. The complete estimates, including uniformity of the graph and conditional density, are in §§2, 4 and 5 of the companion. [Full proof](../metric-mixed-adaptive-unrestricted-20261202/proof.txt)

**Proposition 21.3 (Physical DC fold at the exponential shift scale).** Fix any model in $\Omega$ and any collection of frozen positive-frequency prefixes of total order $2q-4$. For every sufficiently small $t>0$ one can add a new shift $\zeta(t)>0$, distinct from those already used, with $\zeta(t)\sim (D_\ell/2)e^{\beta/t}$, and one heat value at $t$. At the fixed model the resulting observation map has rank $d-1$. The augmented map including $\mathcal D_j$ also has rank $d-1$ there, and $\mathcal D_j$ has a nondegenerate strict local minimum on the one-dimensional regular mixed level through the model. With $t=T$, every band with upper cutoff of order $e^{(\beta+\epsilon)/T}$ for $\epsilon>0$, or cutoff $\eta e^{\beta/T}$ with fixed $\eta>D_\ell/2$, therefore contains a schedule where the everywhere augmented-rank conclusion of Theorem 21.2 fails for sufficiently small $T$.

*Proof.* Let $B_*$ be the product of the old shift factors with their multiplicities. For the tangent numerators $B_*h^j$, $j=0,1,2$, the corresponding heat derivatives $K_j^*$ have Gaussian lengths $L+2-j$. The exact quotient $\zeta=K_2^*/K_1^*$ kills the heat derivative along $B_*h(h-\zeta)$, which preserves DC on its affine line. In the other direction $B_*(h)(h-\zeta)$ the heat derivative is positive and the DC derivative is negative. The quadratic coefficient of heat along the DC-preserving line is positive by the pencil expansion, whose shorter Gaussian dominates at the chosen quotient. The implicit heat level therefore has positive second derivative of DC at the base point. The companion proves the coefficient sign and physicality in §6. [Full proof](../metric-mixed-adaptive-unrestricted-20261202/proof.txt)

## 22. Sources and scope of the adaptive mixed results

Theorem 21.1 extends the terminal positive-lead result of §18 by proving the rank condition on the history fiber after heat. It uses the pencil and inversion from Theory #157 and the causal frequency coarea of §8. Section 10 treats a predeclared countable menu with its own admissible-length quantifier. [Pinned §18](https://github.com/the-omega-institute/trureturing-source-theories/blob/3dddd3b0c497de807abe1958b679d146b08a9c0c/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#18-one-arbitrary-terminal-heat-age-at-the-lead-tips) · [Pinned §§8–10](https://github.com/the-omega-institute/trureturing-source-theories/blob/281aeaea497f89110f21e6481b0a0f3a51e4c6a9/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#8-sharp-exact-frequency-recovery-at-the-lead-tips)

Theorem 19.1 and Proposition 19.2 supply the two-law Gaussian expansion and fixed early rank. The audited causal horizon companion cited in §19 already gives arbitrary distinct early ages and adaptive interleaving for compact transformed-shift ranges. Theorem 21.2 adds the exponential cutoff, relative determinant estimates and quantitative mixed conditional density. Theorem 20.1 supplies the moving tangent coordinates and treats the deterministic noise modulus for a fixed full schedule. The direct statistical antecedent is §12, including the fixed prior, (12.1), the inner-ball mass and the geometric-series estimator. The hidden-Betti experiment of Theory #199 provides context for the prior quantifiers. [Pinned §12](https://github.com/the-omega-institute/trureturing-source-theories/blob/281aeaea497f89110f21e6481b0a0f3a51e4c6a9/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#12-sharp-bounded-frequency-error-at-the-lead-tips) · [Pinned §§19–20](https://github.com/the-omega-institute/trureturing-source-theories/blob/281aeaea497f89110f21e6481b0a0f3a51e4c6a9/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#19-exact-reconstruction-from-frequencies-and-early-heat-at-the-lead-tips) · [Theory #199](https://github.com/the-omega-institute/trureturing-source-theories/pull/199)

Proposition 21.3 extends the earlier two-atom early-unbounded-shift fold, which supplied the exact quotient and exponent, to arbitrary $q$ with an arbitrary fixed old prefix of the specified size. Sections 14 and 16 give earlier two-atom stationary ages and minima. The unrestricted adaptive exact-success question with two arbitrary distinct heat ages remains open. The fold establishes a local differential obstruction. [Pinned §§14–16](https://github.com/the-omega-institute/trureturing-source-theories/blob/281aeaea497f89110f21e6481b0a0f3a51e4c6a9/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#14-two-mixed-rank-degeneracies-at-a-single-positive-length-model)

The results are derived for the local physical model. Dörfler–Bullo §2.1 and Lemma 2.1 supply the finite Schur complement. Post Lemma 5.5 and Theorem 5.7 supply the equilateral Weyl parameter and boundary-triple resolvent formula. The weighted lift and proportional lead formulas are derived in §§1 and 6. The tree inverse problems discussed in companion §7 provide scope context. [Dörfler–Bullo](https://arxiv.org/pdf/1102.2950v1) · [Post](https://arxiv.org/pdf/0712.1501v2) · [Avdonin–Mikhaylov–Nurtazina](https://arxiv.org/abs/2505.07466v1)

The companion contains the full proof of Theorems A and B and Proposition C, numbered here as 21.1–21.3. The independent audit of 2 December 2026 identifies the submitted draft by SHA-256 `092f555ad6b537d36ef7ff889134303a15b5ed941928df87bac197239fc78392` and cites its line numbers. The published proof incorporates the audit's §6 clarifications and the compact feasibility argument recorded in its §4. [Published companion proof](../metric-mixed-adaptive-unrestricted-20261202/proof.txt) · [Independent audit](../metric-mixed-adaptive-audit-20261202/audit.txt)

## 追加锚（本行以下为增补区）

## 23. Conditional incidence with two heat ages at the lead tips

Use the physical chart $\Omega$, the dissipation coordinate $\rho=P(0)/Q(0)$ and the informative-order convention of §21. Fix $q\ge2$, $d=2q-1$ and any admissible $\ell>0$ with $D_\ell>4\Lambda$. Write $A_t$ for the scalar variable block of the full tip heat matrix, $\zeta=h_\ell(s)$ for the transformed shift, and $\Pi(h)=\prod_i(h-\zeta_i)^{k_i}$ for a frequency prefix of total order $r=\sum_i k_i$. For an empty prefix take $\Pi=1$. The scalar DC dissipation at the fixed nonzero balanced load is an affine function of $\rho$ with positive slope.

**Theorem 23.1 (Componentwise exceptional actions).** Freeze a numerical prefix of $r$ frequency orders and $k$ distinct heat ages, with $m=r+k\le d-2$. If $F$ is its scalar observation map and $y$ the observed tuple, let $C$ be a nonempty connected component of $\{F=y,\ \operatorname{rank}D(F,\rho)=m+1\}$ in $\Omega$. Then $C$ is an analytic manifold of dimension $d-m$ and $\rho|_C$ is a submersion. For the answer $f_a$ to one new scalar action $a$, call $a$ exceptional on $C$ when $d(f_a|_C)\wedge d(\rho|_C)$ vanishes identically. A nonexceptional action increases the observation rank and the augmented rank by one at intrinsic almost every point of $C$. Among its regular answer levels, at most countably many replies have a relatively open piece of constant DC. At a point of full augmented rank, arbitrarily close physical siblings on the new level have different DC. An exceptional answer is locally an analytic function of $\rho$. It is either constant on $C$ or locally invertible in $\rho$ at intrinsic almost every point of $C$.

The exceptional heat ages are discrete on $C$, finite in each compact positive age interval and bounded away from zero for this component. The exceptional transformed frequency locations number at most $k$, with fresh values and next-order extensions at old locations counted together. The same frequency bound holds for pointwise augmented rank defect. In particular, after two heat readings it gives at most two locations per component whenever the budget permits another order.

*Proof.* In analytic coordinates $(\rho,v)$ on $C$ the wedge vanishes exactly when the $v$-derivatives vanish. Analytic identity and the analytic zero-set theorem give the rank and local inverse assertions. In a product chart with the new answer as a coordinate, a fixed transverse derivative of $\rho$ that is nontrivial as a function of the answer has discrete zeros. An open DC-constant piece forces this derivative to vanish on that slice by analytic identity. Countably many charts give the reply bound. The submersion theorem yields the siblings.

Choose one nonzero tangent $W\in T_xC\cap\ker d\rho$. The linearized tip response for $W$ has a nonzero shortest Gaussian after Laplace inversion, with length $2\ell+d-\deg H$ for its tangent numerator $H=UQ-PV$. The longer lengths have increments $m'+2\ell n'>0$. This witness is nonzero for sufficiently small positive ages and analytic at every positive age. All exceptional ages on $C$ zero the witness. For frequency actions the tangent numerators satisfy $h\Pi\mid H$. On $T_xC\cap\ker d\rho$ the next row is evaluation of $H/(h\Pi)$ at its transformed location up to a nonzero factor. This includes a derivative extension because the old factors remove the prescribed vanishing order. The image has dimension $d-r-k-1$ in a polynomial space of dimension $d-r-1$. More than $k$ distinct common roots contradict that dimension. Equivalently, the positive roots of the monic greatest common divisor of a basis of the image give exactly the pointwise defective locations. Testing these roots at one point suffices to find the componentwise list using Theorem 23.2. [Proof §§1–2](../metric-restricted-rank-to-adaptive-20261202/proof.txt)

**Theorem 23.2 (Analytic incidence along numerical histories).** Fix a coincidence and order pattern of frozen prefixes as in Theorem 23.1. In countably many analytic product charts $x=X(p,u,v)$ of the regular history relation, $p$ consists of the parameters and replies of the prefix and $u=\rho$. Exceptional actions have the exact test

$$
I(p,a)=\int_S \sum_j \bigl(\partial_{v_j} f_a(X(p,u,v))\bigr)^2\,du\,dv=0
$$

on each chart, where $S$ is a fixed compact interior rectangle with nonempty interior. On this zero set, the integral using the squared $u$-derivative characterizes a constant answer. For a variable age or a fresh frequency location the exceptional locus is covered by countably many local real-analytic graphs of the action over $p$, with membership on a graph still given by $I=0$. An old-shift extension uses the direct test at its prescribed location and order. For Borel feedback the exceptional event on the reached component is Borel after substituting the actual history and seed. At a fixed history the union of exceptional actions across regular components is countable.

If the earlier parameters are analytic functions of a numerical history on an open domain where the history law has a density, a positive-probability exceptional age or fresh frequency action there agrees with one analytic branch on a set of positive measure. The pulled-back identity $I=0$ holds on a connected open portion of that branch. In particular, this applies to $q=2$ with a fixed first age and a second age chosen from its single scalar answer.

*Proof.* The implicit function theorem gives the charts from a nonzero model minor of $D(F,\rho)$. Compactness of $S$ gives local holomorphic bounds for the integrand in the parameters, and nonnegativity plus analytic identity makes the integral test exact. For each $p$, the age and fresh-frequency witness arguments in Theorem 23.1 make the integral nontrivial as a function of the action. At a zero of order $j$, apply the implicit function theorem to $\partial_a^{j-1}I$. The graphs obtained in this way give a countable cover by second countability. Substituting Borel histories needs only evaluation on these charts. In the analytic-history case one graph meets the policy on a set of positive measure. Analytic identity then extends the vanishing of the pulled-back $I$ on a connected open domain, while the policy's agreement is asserted on the measured subset. [Proof §3](../metric-restricted-rank-to-adaptive-20261202/proof.txt)

**Theorem 23.3 (Conditional classification for Borel feedback).** Fix an absolutely continuous prior on $\Omega$ and a Borel policy with an optional independent private seed, at most two distinct positive heat ages and total cost at most $d-1$. For almost every reached history, the conditional model law before the first nonconstant exceptional answer has intrinsic densities on a countable measurable family of regular local charts. The charts retain independent rows and keep any omitted constant replies fixed. An action that is nonexceptional on a reached chart adds a row by coarea. A constant exceptional answer adds no retained row. A nonconstant exceptional answer gives an almost-everywhere local analytic inverse for $\rho$ on its exceptional chart. Some Borel estimator of DC based on the actual transcript and seed has positive exact success probability if and only if a nonconstant exceptional action is reached with positive probability. The componentwise frequency bound with redundant rows is $m_{\mathrm{ret}}-r\le k$, where $m_{\mathrm{ret}}$ counts retained rows and $r$ counts all acquired frequency orders, and $k$ counts the acquired distinct heat ages.

*Proof.* Theorem 21.1 supplies the one-heat rank input up to the second distinct heat reading. Freeze the seed information and numerical history that fix the next action. Scalar coarea multiplies the old row Gram Jacobian by the restricted gradient norm of the next row. The implicit charts make these kernels Borel in the frozen parameters. Refining to countably many nested local charts restricts the densities by indicators and keeps omitted replies fixed. A constant reply conditions within its chart without a new differential constraint. Without a nonconstant exceptional action, terminal conditional coarea for the DC submersion makes every fixed guess null. When such an action is reached with positive probability, one acquisition index and one local inverse from a countable cover succeed on a set of positive probability. Fixing that inverse uses only recorded actions and replies as parameters. The construction allows finite unrolling of a jet batch with its shift fixed and the cache replay of §21. For the frequency bound, the retained tangent still annihilates every actual frequency row, so the quotient-polynomial image has dimension $d-m_{\mathrm{ret}}-1$. [Proof §4](../metric-restricted-rank-to-adaptive-20261202/proof.txt)

**Corollary 23.4 (Sharp count for avoidance designs).** Under the budget and observation conventions of Theorem 23.3, suppose the policy almost surely avoids exceptional actions from the second distinct heat acquisition onward on each regular component of positive conditional weight. Below $d$ informative orders, the resulting histories have full augmented rank almost surely and every Borel estimator has zero exact DC success. At an augmented full-rank history, physical siblings with different DC replay the same full noiseless transcript with the same fixed seed. The sharp minimum count in the class of positive observation designs maintaining this avoidance is $d$, attained by $d$ fixed distinct positive resolvent values.

Fresh atomless draws for the second age and subsequent fresh frequency locations attain avoidance at those steps, provided the new draw is independent of the model conditional on the full numerical past and retained randomness. Each old-shift jet extension requires its own exclusion by the direct incidence test at the prescribed order. Its location is fixed by the current history, even if originally chosen by an atomless draw. A deterministic Borel selector also achieves avoidance for the second age and fresh locations in any prescribed nonempty positive open windows with Borel endpoints.

*Proof.* Countability gives conditional avoidance for the fresh draws. For the deterministic selector the graph cover gives a countable list of forbidden values. Nested rational closed subintervals inside the allowed window give a Borel limit avoiding the list and the locations already used. Nonexceptional steps preserve augmented regularity almost surely, and Theorem 23.3 gives zero exact recovery. At a full-rank history the submersion theorem gives siblings on the frozen level, and successive equality of replies replays the action and stop decisions. For the upper count, two monic laws agreeing at $d$ distinct shifts have a cross numerator of degree at most $d-1$ with $d$ distinct roots. The rational laws therefore agree and determine DC. [Proof §4](../metric-restricted-rank-to-adaptive-20261202/proof.txt) · [Audit §3](../metric-restricted-rank-to-adaptive-20261202/audit.txt)

## 24. Separation on the physical frequency-and-DC pencil

**Theorem 24.1 (Distinct heat ages on the prescribed physical pencil).** Fix a frozen positive-frequency prefix of order $r\le d-2$ and a physical base $(P,Q)\in\Omega$. Use the affine pencil $x(u)=(P+uU,Q+uV)$ with the unique monic-coefficient variation satisfying

$$
UQ-PV=H,\qquad H(h)=h\Pi(h).
$$

This pencil fixes the prefix and $\rho$ on its local physical segment. For every finite positive age $t$, $A_t(x(u))$ extends to an entire function of the complex pencil parameter $u$. For every finite list of distinct positive ages $t_1,\ldots,t_n$, the germs $1,A_{t_1}(x(u)),\ldots,A_{t_n}(x(u))$ are linearly independent over $\mathbb C(u)$. For distinct $a,b>0$ and constants $c_1,c_2\in\mathbb C$, the meromorphic quotient $(A_b(x(u))-c_2)/(A_a(x(u))-c_1)$ is transcendental over $\mathbb C(u)$.

*Proof.* The rational difference has numerator $uH$ and preserves the old jets and DC. The interpolation formula for the top coefficient of $V$, with weighted Cauchy–Schwarz at top degree, makes the normalized leading pencil denominator coefficient nonzero. Write $b_H=\deg H$. The unique shortest length of the $j$th heat Taylor coefficient is $L_j=2\ell+d-b_H+j-1$. The coefficient is asymptotic at fixed $t$ to

$$
\frac{C_0\gamma^{j-1}}{\sqrt{\pi\tau t}}\,e^{-\tau L_j^2/(4t)},
\qquad C_0>0,\quad \gamma\ne0 .
$$

Cauchy estimates on a bidisk of radii proportional to $1/j$ control the relative Gaussian tail. For any bounded complex $u$-disk the normalized denominator is a unit on a sufficiently small fixed bidisk in the two exponential variables. The inverted series converges there uniformly in $u$ by quadratic Gaussian decay and agrees with physical heat differences by Laplace uniqueness. The resulting functions on the $u$-disks glue. After clearing denominators in a putative linear relation, the largest age and its highest multiplier degree dominate all other terms in the high Taylor coefficients. The resulting contradiction proves independence even at base points where first derivatives vanish. An algebraic meromorphic function on the plane has finitely many possible finite poles and polynomial growth outside a disk by the polynomial root bound. Clearing those poles and using Cauchy estimates would make the quotient rational, contradicting independence. [Proof §5](../metric-restricted-rank-to-adaptive-20261202/proof.txt) · [Audit §4](../metric-restricted-rank-to-adaptive-20261202/audit.txt)

**Proposition 24.2 (Analytic division at exceptional actions).** If a second distinct heat age $b$ is exceptional on a regular history component with first age $a$ and answer $c_1$, then the local identity $A_b=\psi(\rho)$ on that level has the analytic division form $A_b-\psi(\rho)=(A_a-c_1)R$ on the old affine frequency slice. At every base point of the level the germ of $R$ on the prescribed $H=h\Pi$ pencil is transcendental over $\mathbb C(u)$. If the next frequency row $g$ after two distinct heat ages is exceptional on a regular component, fix DC at its base value and impose the resulting constant $g$ in the affine frequency slice. The common heat level there is locally the regular hypersurface of one of the two heat scalars. The other heat deficit is analytically divisible by the defining heat deficit. On the pencil $H=h\Pi_{\mathrm{new}}$ for the enlarged prefix, the cofactor again gives the transcendental quotient of Theorem 24.1.

*Proof.* For a second-age incidence, integrate the derivative in the first-heat coordinate with $\rho$ and the free coordinates fixed. For a frequency incidence, the relation $dg-\psi'(\rho)d\rho\in\operatorname{span}(dA_a,dA_b)$ and independence of $dg,d\rho$ on the old affine slice force the two restricted heat rows to have rank one after imposing $g$ and DC. The common regular heat-and-DC level and the surviving heat hypersurface have equal dimensions, so the inclusion is locally open. Integrating in that heat coordinate gives division. On each prescribed pencil the fixed DC turns the numerator into a constant heat deficit. The quotient is the meromorphic germ from Theorem 24.1, including when the pencil is tangent at the base point. [Proof §5](../metric-restricted-rank-to-adaptive-20261202/proof.txt) · [Audit §4](../metric-restricted-rank-to-adaptive-20261202/audit.txt)

## 25. Sources and open question for the two-age result

The conditional classification builds on the physical chart, lead elimination and frequency coarea of §§6 and 8, the one-age pencil of §18, and the unrestricted one-age result of Theory #203, §21.1. The early-time band in §21.2 concerns a different set of schedules. Sections 23–24 treat all finite positive ages and transformed shifts at each fixed admissible lead length, with the stated componentwise, conditional and subthreshold quantifiers. [Theory #203](https://github.com/the-omega-institute/trureturing-source-theories/pull/203) · [Pinned predecessor](https://github.com/the-omega-institute/trureturing-source-theories/blob/ea142768b5be2ea7a71f2e3a386af704f89d9d57/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#21-adaptive-mixed-dc-inference-at-every-lead-tip)

The companion proof and independent audit are archived verbatim. The audit of 2 December 2026 identifies the proof by SHA-256 0321f69ae74b4a438d317da90b36f6e075d4fb56ed39c188039bf49e9802a0b5. The fresh-location qualification in Corollary 23.4 and the prescribed pencil in Theorem 24.1 and Proposition 24.2 apply the audit's two clarifications. Whether unrestricted arbitrary Borel feedback with two distinct heat ages can reach a nonconstant exceptional action with positive probability below $d$ informative orders remains open. The incidence identities and pencil separation allow the possibility of a common nonlinear analytic level. [Audited proof](../metric-restricted-rank-to-adaptive-20261202/proof.txt) · [Independent audit](../metric-restricted-rank-to-adaptive-20261202/audit.txt)

## 追加锚（本行以下为增补区）

## 26. Exact positive spectral lift to four degree-one tips

Use the four-vertex graph sector of *Zero-net control and heat spectral inversion* §27. Thus $M>0$, $0<\gamma\le M/256$, $0<q\le\gamma^2/M$, $\lambda=M/8$ and $a=\sqrt2\gamma$. The symmetric Laplacians $L_+$ and $L_-=UL_+U^\top$ kill constants and have strictly negative off-diagonals. Write $P=I-\mathbf1\mathbf1^\top/4$, $b=e_0$, $x=(-3,0,1,2)/\sqrt{14}$ and use the centered basis
$\zeta=(3,-1,-1,-1)/\sqrt{12}$, $u_*=(0,1,-2,1)/\sqrt6$, $h_0=(0,-1,0,1)/\sqrt2$. The matrix and reflection are

$$
J=L_+|_{\mathbf1^\perp}=
\begin{pmatrix}
\lambda&-a&0\\
-a&\lambda-\gamma/2&q\\
0&q&\lambda+\gamma/2
\end{pmatrix},\qquad U=I-2u_*u_*^\top .
$$

The reflection fixes $\mathbf1,b,x$. [Four-vertex source §27](https://github.com/the-omega-institute/trureturing-source-theories/blob/c0a66ecbd9982d70f18c6fef43026de502e6e835/docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#27-exact-four-age-minimax-recovery-with-mass-proportional-calibration)

**Theorem 26.1 (Positive exact tip realization).** For both labels $i\in\{+,-\}$ there are connected metric graphs $\Gamma_i$ of common topology with four degree-one tips and strictly positive edge conductivities and heat-capacity densities. The capacities are purely edgewise and sum to four on each graph. Their passive self-adjoint heat operators $A_i$ admit linear maps $E_i$ into the operator domains with $E_ip\ge0$ pointwise for every $p\ge0$, including the boundary of the nonnegative cone. For all $p\in\mathbb R^4$ and $t\ge0$,

$$
\begin{gathered}
A_iE_i=E_iL_i,\qquad \operatorname{Tr}_{\rm tips}E_i=I,\qquad E_i\mathbf1=1,\\
\int_{\Gamma_i}E_ip\,d\mu_i=\mathbf1^\top p,\qquad
\operatorname{Tr}_{\rm tips}(e^{-tA_i}E_ip)=e^{-tL_i}p.
\end{gathered}
$$

*Proof.* Fix a common spectral bound $\Lambda$ and a sufficiently small $\tau>0$ for this graph pair, with $\sqrt{\tau\Lambda}<\pi/2$. Set $d_*=\tau^{-1}$ and $c_*=(2\tau)^{-1}$. For $z=\sqrt{\tau\nu}$ put

$$
h_\tau(\nu)=d_*(1-\cos z)+c_*\sin z\tan z,\qquad B_i=h_\tau(L_i).
$$

Since $h_\tau(0)=0$ and $h_\tau(\nu)=\nu+O(\tau\nu^2)$ uniformly for $0\le\nu\le\Lambda$, $B_i$ kills constants, has strictly negative off-diagonals and has diagonal entries less than $d_*$ for small $\tau$. Use unit intervals for the core edges of conductivity $-(B_i)_{vw}$, a loop of conductivity $(d_*-(B_i)_{vv})/2$ at each core vertex $v$, and a lead of conductivity $c_*$ at each vertex. The free ends of the leads are the tips. A loop may be subdivided at degree-two vertices. With $d\mu_i=\tau c_e\,dr$ on edge $e$, the total capacity is $\tau(2d_*+4c_*)=4$. The form $\mathfrak a_i(u,v)=\sum_e c_e\int_e u'_e v'_e$ on continuous edgewise $H^1$ functions is dense and closed by the trace inequality and has the Markov truncation property. Its operator is $-\tau^{-1}\partial_r^2$ with weighted Kirchhoff balance and zero tip flux.

For an eigenvector $f$ of eigenvalue $\nu>0$ set $w=f\cos z$. On the interval from core $v$ to $w'$ use
$[w_v\sin((1-r)z)+w_{w'}\sin(rz)]/\sin z$, and on the lead from $v$ use $f_v\cos((1-r)z)$. The lead gives tip trace $f_v$ and zero tip derivative. The total core incidence conductivity, with the loop counted twice, is $d_*$. The outgoing derivative sum at each core vertex is the corresponding entry of $(z/\sin z)[-B_iw+h_\tau(\nu)w]=0$. Extend the zero mode constantly. Linear extension gives the eigenvalue and trace identities.

The endpoint matrix on a core interval, with interpolation parameter $s\in[0,1]$, is the function of $\tau L_i$ obtained from $s\cos\sqrt v\,\operatorname{sinc}(s\sqrt v)/\operatorname{sinc}(\sqrt v)$. It equals
$s[I-(2+s^2)\tau L_i/6+O_{\rm op}(\tau^2\Lambda^2)]$, uniformly after factoring out $s$. On a lead at distance $u=1-r$ from its tip the matrix is $I-u^2\tau L_i/2+O_{\rm op}(u^4\tau^2\Lambda^2)$. The strictly negative off-diagonals of both $L_i$ give positive off-diagonal entries in the core bracket and for $u>0$ on the lead, uniformly for a single small $\tau$. The diagonals are positive by the same estimates. At $s=0$ the endpoint matrix is zero and at $u=0$ the lead matrix is the identity. These matrices preserve the entire nonnegative cone. Testing lifted positive modes against $1$ gives zero heat integral. The constant mode and capacity four give the mass identity, and finite spectral expansion gives the full trace identity including $t=0$. [Proof §1](../four-vertex-dc-pde-transfer-next/proof.txt)

## 27. Mass-coupled one-tip observation and causal risk

**Theorem 27.1 (Exact equality of calibrated experiments).** On $\Gamma_i$ start from $E_ip$ with $p\ge0$ and $m=\int E_ip\,d\mu_i$. Require $m\in[m_0,H]$, $0\le m_0\le H$, $H>0$, and fixed $\epsilon_0,\epsilon_1,\rho>0$, with
$0\le\alpha_0\le\epsilon_0 m$, $0\le\alpha_1\le\epsilon_1m$ and $|\alpha_2|\le\rho m$.
The single sensor at tip $0$ reads its temperature plus $\alpha_0+\alpha_1t+\alpha_2t^2+e(t)$ on $[0,T]$, for one Borel error curve with $\|e\|_\infty\le\delta$. The physical input, label and curve are fixed before the independent private seed. For the target $x^\top p$, the finite and metric-graph experiments have equal minimax expected absolute risk for every $T,\delta$, for every pathwise hard cap and for whole-record access. This holds with either label convention and also for varying mass windows. Policies may use arbitrary Borel ages, repeated ages and early stopping.

For a fixed mass window let $\mathcal A$ be the native set above and set $\mathcal A_+=\mathcal A$, $\mathcal A_-=\{(Up,\alpha):(p,\alpha)\in\mathcal A\}$. Use $\mathcal C=\mathcal A_i-\mathcal A_i$ for known label $i$ and the union of the four ordered-pair chord sets for unknown label. For a chord $(d,D)$ let $\ell_j$ be the order-$j$ coefficient of $b^\top e^{-tL_+}d+D_0+D_1t+D_2t^2$ and set
$D_N=\tfrac12\max\{x^\top d:(d,D)\in\mathcal C,\ \ell_j=0\ (j<N)\}$.
For $1\le N\le6$ and $\delta=o(T^{N-1})$ the risk tends to $D_N$ as $T\downarrow0$. Write $\kappa=x^\top v>0$, where $v\in\mathbf1^\perp$ has centered heat jets of orders $3,4,5$ equal to $0,0,1$. Then $D_5>0$. For $\delta/T^5\to c\in[0,\infty)$ as $T\downarrow0$, the five-query limit is $D_5$ and the whole-record limit is $\min(D_5,512\kappa c)$. The six shifted degree-five Chebyshev extrema attain the latter limit, and six queries are necessary below $c=D_5/(512\kappa)$. The complete all-scale and finer-noise results of source §§28–29 and the finite-time four-age result under the reserve and compact positive cubic ratio interval of source Theorem 27.1 also transfer.

*Proof.* Theorem 26.1 preserves the entire record pointwise and recovers $p$ by tip trace. With the seed frozen, equality of replies gives equality of the next age, all repeats, stopping and estimation by induction. Repeated ages return the same error value. The same input bijection applies to full-record Borel estimation with the uniform norm. The minus chart retains the native constraint $Up'\ge0$ for its plus-coordinate state $p'=Up$. Thus taking expectation and then supremum preserves the risks. The finite experiment lower bound uses physical priors chosen before the seed. Its mass-zero jet perturbations preserve each endpoint's own mass, and its uniform divided-difference and conditional Gaussian comparison permits arbitrarily clustered ages. Pushing forward those priors preserves all transcript laws. The cited finite results supply the risk constants, positivity of $\kappa$ and the fixed-mass extension. A small chord in the mass-zero right-inverse direction of jet five is feasible about a positive state with relative interior gain slack, which gives $D_5>0$. [All scales and causal caps](https://github.com/the-omega-institute/trureturing-source-theories/blob/c0a66ecbd9982d70f18c6fef43026de502e6e835/docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#28-all-noise-scales-and-causal-query-budgets-for-the-mass-coupled-four-vertex-port) · [Fixed mass and finer noise](https://github.com/the-omega-institute/trureturing-source-theories/blob/c0a66ecbd9982d70f18c6fef43026de502e6e835/docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#29-fixed-mass-calibration-and-the-sharp-finer-noise-coefficient) · [Proof §2](../four-vertex-dc-pde-transfer-next/proof.txt)

## 28. Polarized DC target and indistinguishable full histories

**Proposition 28.1 (Physical DC target on the lifted graph).** Let $v_p$ be the steady field with balanced tip currents $Pp$ and $w_x$ the harmonic field with prescribed tip temperatures $x$. With $\mathcal D_i(v)=\mathfrak a_i(v,v)$,

$$
x^\top p=\mathfrak a_i(v_p,w_x)
=\frac{\mathcal D_i(v_p+w_x)-\mathcal D_i(v_p-w_x)}4 .
$$

Both harmonic fields in the difference have balanced terminal currents. In the probability-normalized equilibrium convention the polarized energy is multiplied by four when those applied currents are held fixed.

*Proof.* The steady equation is $\mathfrak a_i(v_p,\phi)=(Pp)^\top\operatorname{Tr}_{\rm tips}\phi$. Test with the Dirichlet energy minimizer $w_x$ and use polarization. For the normalized heat measure the equilibrium mobility on edge $e$ is $c_e/4$. Minimizing dissipation over edge currents with the same imposed loads multiplies the energy by four. [Proof §3](../four-vertex-dc-pde-transfer-next/proof.txt)

**Theorem 28.2 (Identical full one-tip histories and different fixed-current DC).** The two graphs can be chosen with equal total capacity and the same native initial vector $p=m\mathbf1/4+\varepsilon x$ at any admissible $m>0$ and sufficiently small $\varepsilon>0$. With common admissible calibration and zero error they have identical tip-$0$ histories for every $t\ge0$. For the same applied current $j=\zeta+u_*$, their steady dissipations $\mathcal D_i(j)$ differ strictly. The unknown-label minimax expected absolute error for this fixed-current observable is at least half their gap, even with the whole one-tip record.

*Proof.* The loops are constant at DC and the four leads contribute $\|j\|^2/c_*$. The core equation is $B_iw=j$, giving $\mathcal D_i(j)=j^\top(B_i^\dagger+c_*^{-1}I)j$. By reflection the plus-minus gap is $4\zeta^\top B_+^\dagger u_*$. Its limit as $\tau\downarrow0$ is $4a(\lambda+\gamma/2)/\det J>0$ by the inverse cofactor. Choose the fixed $\tau$ in Theorem 26.1 small enough for this separation. Since $Up=p$ and $Ub=b$, the complete raw readings agree by the trace identity. The inputs are fixed before the seed. The triangle inequality for the two targets therefore gives the half-gap bound. [Proof §3](../four-vertex-dc-pde-transfer-next/proof.txt)

## 29. Sharp fresh Gaussian coefficient at one tip

**Theorem 29.1 (Gaussian minimax mean-square coefficient).** Keep the graph pair, fixed mass window and fixed positive calibration widths of Theorem 27.1. Replace the deterministic curve by independent $N(0,\sigma_T^2)$ innovations at every query, including repeated ages. Allow Borel causal policies with an independent private seed, early stopping and a pathwise cap $N$. For either label convention, for the polarized target of Proposition 28.1 in the joint limit $T\downarrow0$, $N\to\infty$ and $0<\sigma_T^2/(NT^{10})\to0$,

$$
R_N^{\rm Gauss}(T)=\bigl((512\kappa)^2+o(1)\bigr)\frac{\sigma_T^2}{NT^{10}} .
$$

The six fixed shifted Chebyshev extrema with replication fractions proportional to the absolute values of the highest-degree interpolation weights attain the coefficient.

*Proof.* Cyclicity of $Pb$ and invertibility of $J$ make centered heat jet rows $3,4,5$ independent. Solving these and then setting jets $0,1,2$ by the three gain directions gives a fixed mass-zero right inverse $\mathcal R$ of all six jets. For a parameter direction $v$ denote its mean response by $G_v$ and its target by $X(v)$. The normalized features $F_j(T,s)=T^{-j}G_{\mathcal R e_j}(Ts)$ equal $s^j+O(T^{6-j})$ uniformly on $[0,1]$. The full response and target factor through the six jets. The target is a linear combination of jets $3,4,5$ with coefficient $\kappa$ at degree five.

Write the monic shifted Chebyshev polynomial $C_5(2s-1)/512=\sum_{j=0}^5 a_j s^j$ and use $v_T=\mathcal R((T^{5-j}a_j)_j)$. It satisfies $X(v_T)=\kappa+O(T)$ and $\sup_s|G_{v_T}(Ts)|\le T^5(1/512+O(T))$. The unit-target direction $v_T/X(v_T)$ is bounded and has zero mass. About a positive relative interior point with gain slack in one native polytope, it gives a fixed physical target interval $[-a_0,a_0]$ of shifts. At each selected age the conditional Gaussian score has variance at most $T^{10}((512\kappa)^{-2}+O(T))/\sigma_T^2$. Scores are martingale differences and padded slots after stopping have score zero. Total information under the hard cap is bounded by $N$ times the per-slot bound. Draw the shift before the seed with density $a_0^{-1}\cos^2(\pi\theta/(2a_0))$. Clipping the estimator to the target interval, integrating by parts and applying Cauchy–Schwarz give a Bayes risk lower bound of $(I_T+\pi^2/a_0^2)^{-1}$, where $I_T$ is the total information bound. Prior information is negligible in the stated limit. A single-label lower bound also applies to the unknown-label risk. [Measured Gaussian design §12](https://github.com/the-omega-institute/trureturing-source-theories/blob/7fe76ac0ffa00f260e00d9964f6f761d6cb2eccc/docs/develop/theory/CALDERON_DISJOINT_BOUNDARY_ZERO_FREQUENCY.md#12-gaussian-calibration-and-optimal-acquisition-on-disjoint-calder%C3%B3n-patches)

For the upper bound take $s_i=(1-\cos(i\pi/5))/2$, $0\le i\le5$. Inverting the normalized feature matrix, an $O(T)$ perturbation of the Vandermonde matrix, gives exact target weights $w_i(T)=T^{-5}(\kappa\omega_i+O(T))$, where $\omega_i=1/\prod_{k\ne i}(s_i-s_k)$. Their limiting signs match $C_5(2s_i-1)$, and interpolation of its leading coefficient gives $\sum_i|\omega_i|=512$. Round $N|\omega_i|/512$ to integers $n_i$ summing to $N$ with $n_i/N=|\omega_i|/512+O(N^{-1})$. The weighted sample means are unbiased on both labels by the common-coordinate signal and target identities. Their variance $\sigma_T^2\sum_i w_i(T)^2/n_i$ attains the claimed limit. [Proof §4](../four-vertex-dc-pde-transfer-next/proof.txt) · [Independent audit](../four-vertex-dc-pde-transfer-next/audit.txt)

## 30. Sources and audit of the four-vertex lift

The spectral construction uses the equilateral interval reduction and the weighted Kirchhoff form of §1. Adjusting the core conductances and adding the leads realizes the prescribed finite eigenvalues exactly. The uniform endpoint estimates give positivity on the full physical cone. The causal bounds use the finite four-vertex results in source §§27–29, and the fresh Gaussian result uses the selected-score argument from the measured Calderón design together with the physical six-jet direction above. [Post, *Equilateral quantum graphs and boundary triples*, v2, Theorem 5.7](https://arxiv.org/pdf/0712.1501v2) · [Weighted interval source and equilibrium convention](https://github.com/the-omega-institute/trureturing-source-theories/blob/663154457f73b17f77fffbc6dac1b58be0711377/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#L31-L47)

The independent audit identifies the earlier research draft by SHA-256 and records two qualifications. The corrected proof and the present statements use the joint short-horizon Gaussian limit and hold applied currents fixed in the equilibrium normalization. The experiment uses the lifted initial states $E_ip$ and exact real-valued readings at the chosen ages. [Corrected proof](../four-vertex-dc-pde-transfer-next/proof.txt) · [Independent audit](../four-vertex-dc-pde-transfer-next/audit.txt)

## 追加锚（本行以下为增补区）

## 31. Exact positive realization for finite reversible sparse heat lists

This append extends the complete, unit-mass four-vertex construction of §§26–30 to an arbitrary finite list with missing conductances and common positive reversible masses. It preserves the earlier statements and numbering. The construction is fixed before the initial state, horizon and observation policy. [Theory #237](https://github.com/the-omega-institute/trureturing-source-theories/pull/237) · [Proof](../reversible-positive-metric-lift-20261202/proof.txt) · [Audit](../reversible-positive-metric-lift-20261202/audit.txt)

**Theorem 31.1 (Common-mass positive metric realization).** Let $V$ be a finite nonempty vertex set, $m_v>0$, $M=\operatorname{diag}(m_v)$, and $L_1,\ldots,L_s$, $s\ge1$, a finite list of connected weighted graph Laplacians acting on temperatures. Thus $L_i\mathbf1=0$, $(L_i)_{vw}\le0$ for $v\ne w$, and $ML_i$ is symmetric. The positive-conductance supports may differ and be sparse. There are connected metric graphs $\Gamma_i$ with common interval topology and lengths, one labelled degree-one Neumann tip per $v$, and strictly positive edge conductivities and heat-capacity densities. Their edge diffusion ratio, labelled lead conductivities and total capacity are common across the list. Each has total capacity $\sum_v m_v$, with an edge-capacity allocation of $m_v$ to vertex $v$ as specified below. For their passive self-adjoint heat operators $A_i$ there are positive unital linear maps $E_i:\mathbb R^V\to\operatorname{Dom}(A_i)$ such that, for every signed $p$ and $t\ge0$,

$$
\begin{gathered}
A_iE_i=E_iL_i,\qquad \operatorname{Tr}_{\rm tips}E_i=I,\qquad E_i\mathbf1=1,\\
\int_{\Gamma_i}E_ip\,d\mu_i=m^\top p,\qquad
e^{-tA_i}E_i=E_ie^{-tL_i},\qquad
\operatorname{Tr}_{\rm tips}(e^{-tA_i}E_ip)=e^{-tL_i}p.
\end{gathered}
$$

Positivity holds on the entire closed cone $p\ge0$. The assertion concerns the invariant initial-state family $E_i\mathbb R^V$.

*Proof.* Let $D$ be the largest diameter of the positive-conductance supports, with $D=0$ for a singleton, and let $\Lambda$ bound all spectra in the $m$ inner product. We choose a lead length $\ell$, then $\varepsilon\in(0,1)$, then $\tau>0$. Put

$$
\begin{aligned}
d&=\frac{2(1-\varepsilon)}\tau,& c&=\frac{\varepsilon}{\ell\tau},& z&=\sqrt{\tau\nu},\\
h_\tau(\nu)&=d(1-\cos z)+c\sin z\tan(\ell z),& B_i&=h_\tau(L_i).
\end{aligned}
$$

Choose $\sqrt{\tau\Lambda}<\min(\pi,\pi/(2\ell))$. The functional calculus is analytic at zero; $h_\tau(0)=0$ and $h_\tau(\nu)=\nu+O(\tau\nu^2)$ on the common spectral interval. Detailed balance gives $m_v(B_i)_{vw}=m_w(B_i)_{wv}$.

For distinct $v,w$ at support distance $k$, $(L_i^r)_{vw}=0$ for $r<k$, while

$$
\beta_{ivw}:=(-1)^k(L_i^k)_{vw}>0.
$$

Indeed a product contributing to the $k$th power must use $k$ off-diagonal steps; a diagonal step would leave too few steps to connect $v$ to $w$. Every such product has sign $(-1)^k$, and at least one shortest path contributes. Unequal positive masses do not change these signs.

The first simultaneous sign choice controls the physical core. Set

$$
H(y)=\tau h_\tau(y/\tau)=2(1-\varepsilon)(1-\cos\sqrt y)
+\frac{\varepsilon}{\ell}\sin\sqrt y\tan(\ell\sqrt y).
$$

For fixed $\ell$, at $\varepsilon=0$ its coefficient $H_k=[y^k]H$ is $2(-1)^{k+1}/(2k)!$. One sufficiently small positive $\varepsilon$ preserves $(-1)^{k+1}H_k>0$ for every $1\le k\le D$ simultaneously; $H_1=1$ for every $\varepsilon$. The shortest-path calculation and analytic remainder give

$$
(B_i)_{vw}=-|H_k|\beta_{ivw}\tau^{k-1}+O(\tau^k)<0
$$

for one sufficiently small $\tau$ across all models and pairs. Also $(B_i)_{vv}<d$ since $B_i\to L_i$ and $d\to\infty$.

Join every pair of core vertices by a unit interval of conductivity $-m_v(B_i)_{vw}$. At $v$ add a unit-length loop of conductivity $m_v(d-(B_i)_{vv})/2$, and a lead of length $\ell$ and conductivity $cm_v$. Give each edge capacity density $\tau$ times its conductivity. A loop can be subdivided into three positive-length edges of total length one and the same conductivity. The total core incidence conductivity at $v$, counting its loop twice, is $dm_v$. Allocating half of each ordinary core edge's capacity to each endpoint, and the whole loop and lead capacities to their host, gives

$$
\left(\frac{\tau d}{2}+\tau c\ell\right)m_v=m_v.
$$

This is an allocation of distributed edge capacity, with no vertex point masses. Summing proves the stated total capacity. All diffusion ratios equal $1/\tau$.

The energy form $\mathfrak a_i(u,v)=\sum_e c_e\int_e u'_ev'_e$ on continuous edgewise $H^1$ functions in $L^2(\mu_i)$ is dense, nonnegative and closed: the finite-edge trace estimates preserve the continuity constraints under the form norm. Normal contractions preserve the domain and decrease the energy. Its self-adjoint operator is $-\tau^{-1}\partial_r^2$, with weighted Kirchhoff balance and zero tip derivative.

For an eigenvector $q$ of $L_i$ with eigenvalue $\nu>0$, prescribe core values $w_v=q_v\cos(\ell z)$. On the unit edge from $v$ to $w'$ put

$$
\frac{w_v\sin((1-r)z)+w_{w'}\sin(rz)}{\sin z},\qquad 0\le r\le1,
$$

including $w'=v$ for a loop. On its lead put $q_v\cos((\ell-r)z)$, $0\le r\le\ell$. Extend the zero mode constantly. The sum of conductivity-weighted derivatives directed from core vertex $v$ into its unit edges and loop is

$$
m_v\frac z{\sin z}\big[-B_iw+d(1-\cos z)w\big]_v.
$$

The lead adds $cm_vz\tan(\ell z)w_v$, so the sum is zero by $B_iw=h_\tau(\nu)w$. These are derivatives into the edges; Fourier flux has the opposite sign, leaving the zero-balance equation unchanged. The tip derivative vanishes. Integration by parts puts each lift in the operator domain and proves its eigenvalue equation. Spectral extension defines $E_i$, independent of eigenbasis, with tip trace $q$ and constant lift $1$.

The second simultaneous sign choice controls positivity of the whole lift, independently of the first. For $a\in[0,1]$ the endpoint multiplier on a core interval is

$$
f_a(y)=a g_a(y),\qquad
g_a(y)=\cos(\ell\sqrt y)\frac{\operatorname{sinc}(a\sqrt y)}{\operatorname{sinc}(\sqrt y)},
\qquad \operatorname{sinc}z=\frac{\sin z}{z},\quad \operatorname{sinc}0=1.
$$

For $1\le k\le D$,

$$
[y^k]g_a(y)=\frac{(-1)^k\ell^{2k}}{(2k)!}+P_{k,a}(\ell),
\qquad \deg P_{k,a}\le2k-2.
$$

The coefficients of $P_{k,a}$ are bounded uniformly on $[0,1]$, because the sinc quotient has coefficients continuous in $a$. Choose one sufficiently large $\ell$ so $(-1)^k[y^k]g_a>0$ with a uniform positive margin for every $a$ and $1\le k\le D$. Choose $\varepsilon$ by the first sign argument only after fixing this $\ell$. Then choose $\tau$ small enough for both arguments. At distance $k$, the first nonzero off-diagonal entry of $g_a(\tau L_i)$ is $([y^k]g_a)(-1)^k\beta_{ivw}\tau^k>0$. The remainder is $O(\tau^{k+1})$ uniformly in $a$: a common complex disk below the first sinc zero bounds the analytic functions, and finite spectral calculus and Cauchy estimates control the tail. Operator norms in the fixed $m$ inner product control each entry. The diagonals tend uniformly to $1$. Thus $f_a(\tau L_i)$ is entrywise nonnegative, including the exactly zero matrix at $a=0$. Summing the two endpoint contributions proves positivity on each core edge and loop.

At distance $u$ from a tip, $0\le u\le\ell$, the lead multiplier is $\cos(u\sqrt{\tau L_i})$. With $s=u^2\tau$, its distance-$k$ entry is $\beta_{ivw}s^k/(2k)!+O(s^{k+1})$, uniformly for $0<s\le\ell^2\tau$. Its diagonals tend to $1$, and at $u=0$ it is the identity. This proves positivity everywhere, even at the boundary of the input cone. Finiteness makes all choices common across the list. For $D=0$ use any $\ell,\varepsilon$ and lift the sole constant mode.

Finally, testing a lifted positive-eigenvalue mode against $1$ gives zero integral; its discrete eigenvector has zero $m$ mean. The constant mode and total capacity give $\int E_ip\,d\mu_i=m^\top p$ for every signed $p$. Finite spectral expansion proves invariance, semigroup intertwining and the exact terminal records, including $t=0$. [Proof §§1–3](../reversible-positive-metric-lift-20261202/proof.txt)

## 32. Physical observation transfer and fixed-current DC

**Theorem 32.1 (Equality of the corresponding observation experiments).** On the invariant families in Theorem 31.1, identify $(i,p)$ with $(i,E_ip)$, restrict to $p\ge0$, and impose the same parameter restrictions, targets and losses on corresponding inputs. Observe any common labelled subset of tips through the same Borel observation rule applied to their temperature records. Use the same admissible calibration parameters and their dependence on the preserved mass $m^\top p$, and the same noise rules, including their dependence on histories and corresponding physical inputs. Physical unknowns and nuisance parameters are chosen before an independent private seed. Then causal Borel policies have identical transcript laws, stopping decisions and risks, with arbitrary ages, repeated ages, early stopping and any pathwise hard query cap. The same holds for whole-record observation under a common measurable record rule. Consequently the corresponding minimax risks agree, for known or unknown labels; label identifiability is not required.

*Proof.* The terminal record identity is pointwise for all $t\ge0$. Tip trace inverts $E_i$ on its range and the mass identity preserves all mass-dependent admissibility and calibration constraints. Couple the private seeds and the complete noise mechanism. At each common history the next action agrees, its underlying temperature and calibration agree, and its conditional reply law agrees. Induction, including stopping, gives the same finite transcripts and their consistent full histories. A fixed Borel error curve returns the same error at repeated ages; independent innovations remain fresh at repeated queries. These are two distinct common noise rules, each transferred as specified. The whole-record map is likewise identical. Applying corresponding estimators and losses, then expectations, suprema and infima proves equality of risks. This scope is passive temperature observation from $E_ip$ under the common rules. Interior measurements, graph inspection, loads applied during observation or additional metric-graph preparations enlarge the experiment and are outside this equivalence. [Proof §3](../reversible-positive-metric-lift-20261202/proof.txt) · [Audit, decision equivalence](../reversible-positive-metric-lift-20261202/audit.txt)

**Proposition 32.2 (Fixed physical load and exact DC formula).** For a specified balanced tip current $j\in\mathbb R^V$, $\mathbf1^\top j=0$, the steady dissipation on the same graph is

$$
\mathcal D_i(j)=j^\top(MB_i)^\dagger j+\frac\ell c\sum_v\frac{j_v^2}{m_v}.
$$

Here the dagger is the Euclidean inverse on $\mathbf1^\perp$, extended by zero on constants. A unit dipole gives effective resistance. For two labels and the same fixed $j$, a strict discrete gap between $j^\top(ML_i)^\dagger j$ survives in $\mathcal D_i(j)$ at sufficiently small common $\tau$.

*Proof.* The loops have constant DC temperature. The core equation is $MB_iw=j$ modulo constants, while the tip-to-core drop on lead $v$ is $\ell j_v/(cm_v)$. Pairing the injected currents with tip temperatures gives the formula and agrees with the conductivity energy. The symmetric core Laplacian $MB_i$ is connected and tends to $ML_i$, so its inverse on $\mathbf1^\perp$ converges. The common lead term cancels in a difference with $j$ held fixed. If corresponding inputs for the two labels have identical allowed observed records but different values of this DC target, Theorem 32.1 preserves that pair of transcript laws; the triangle inequality gives a whole-record expected absolute-error lower bound of half their DC gap. This includes the fixed-current pair of Theorem 28.2. [Proof §3](../reversible-positive-metric-lift-20261202/proof.txt)

**Proposition 32.3 (Obstruction to the specified unit-lead choice).** The choice $\ell=1$, $\varepsilon=1/2$ from the complete four-vertex construction does not give the above positive core construction for every sparse graph. On the three-vertex path with unit conductances and unit masses it gives $(B_i)_{13}>0$ for all sufficiently small positive $\tau$.

*Proof.* Expansion gives

$$
H_2=\frac{\varepsilon(4\ell^2-1)-1}{12}=\frac1{24},\qquad
L=\begin{pmatrix}1&-1&0\\-1&2&-1\\0&-1&1\end{pmatrix},\qquad (L^2)_{13}=1.
$$

Since $L_{13}=0$, $B_{13}=\tau/24+O(\tau^2)>0$, forcing the assigned conductivity $-B_{13}$ to be negative. The interpolation also fails positivity for these parameters: at the midpoint of the loop at vertex $1$ its multiplier is

$$
\frac{\cos\sqrt y}{\cos(\sqrt y/2)}=1-\frac{3y}{8}-\frac{y^2}{128}+O(y^3).
$$

Applied to $e_3$, its vertex-$1$ value is $-\tau^2/128+O(\tau^3)<0$. These are failures of this specified small-$\tau$ parameter choice. The independent choices of $\ell$ and $\varepsilon$ in Theorem 31.1 handle both signs at arbitrary fixed finite diameter. [Proof §3](../reversible-positive-metric-lift-20261202/proof.txt) · [Audit, three-vertex obstruction](../reversible-positive-metric-lift-20261202/audit.txt)

## 33. Sources, audit and scope of the reversible extension

Olaf Post's original *Equilateral quantum graphs and boundary triples*, arXiv:0712.1501v2, supplies sine interpolation, the boundary-triple reduction and the equilateral $1-\cos\sqrt\lambda$ spectral parameter in Lemmas 5.4–5.5 and Theorem 5.7. Sections 1, 6 and 8 of this volume supply the weighted interval and DC framework. Theory #237, merged at `502f2eb7b3ecefb3d096a8fbe1ae6016de309cc0`, supplies the direct exact positive four-vertex lift and causal experiment transfer in §§26–30. The present extension uses two separate simultaneous shortest-path Taylor sign choices to allow arbitrary common positive masses, missing conductances and any fixed finite list. No bound on a single geometry uniform over unbounded lists or diameters is asserted. [Post v2, original primary source](https://arxiv.org/pdf/0712.1501v2) · [Theory #237](https://github.com/the-omega-institute/trureturing-source-theories/pull/237) · [Immutable predecessor](https://github.com/the-omega-institute/trureturing-source-theories/blob/502f2eb7b3ecefb3d096a8fbe1ae6016de309cc0/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#26-exact-positive-spectral-lift-to-four-degree-one-tips)

The supplied research proof and independent audit are archived byte for byte. The audit identifies an earlier draft by SHA-256 `9ae4d0c708218b845f6d8ec70c38ea7125605a0a86cb4a59c4e096191403e6c4`. The supplied corrected proof has SHA-256 `ab4e583383c6519af3c70fc775dcd3832e671029a6835802797c868eabbdb251`; it explicitly uses derivatives into the edges and unit masses in the path example. The audit file has SHA-256 `0880d439e751c9ed3a9a9c05dc05582e1c56568000cd90bcb76f0b4ab9ce34af`. Its reported source comparison is limited to the versions it checked. The present mathematical proofs are source claims for formalization; no Lean proof or frozen declaration is claimed. Exact experiment equality is limited to the invariant lifted states and corresponding observation, noise and calibration rules of Theorem 32.1. [Supplied proof](../reversible-positive-metric-lift-20261202/proof.txt) · [Independent audit](../reversible-positive-metric-lift-20261202/audit.txt)

## 追加锚（本行以下为增补区）

## 34. Two-atom adaptive inference at the half and unit leads

This continuation settles the unrestricted mixed exact count for the positive $q=2$ Householder family of §§6, 8 and 21 at the two specified ratios $\ell=1/2$ and $\ell=1$ of lead length to unit core-edge length. It supplements the open question in §25 at these two ratios and this atom count. Sections 26–33 and all earlier statements retain their original numbering and bytes. The half-integer extension beyond these two leads is outside this continuation.

Fix the design masses $M=\operatorname{diag}(m_v)>0$, the old ports $B$, their inclusion $J$, a nonzero balanced physical tip current $j$ with $\sum_{i\in B}j_i=0$, and positive $\tau,\kappa,D_0$. Set

$$
D=D_\ell=D_0-2\kappa\ell\frac{\sum_{i\in B}m_i}{\sum_v m_v}>4\Lambda,
\qquad C_*=\frac{\tau D_0}{2}\sum_v m_v,
\qquad \Gamma=\|M^{-1/2}Jj\|^2>0.                 \tag{34.1}
$$

Each lead ratio is treated as a fixed experiment; $D_{1/2}$ and $D_1$ need not agree. All comparisons within either experiment keep every parameter in (34.1), the topology, the physical load and the complete-core positivity interval fixed before sampling.

The open three-dimensional law chart is

$$
m(h)=\frac{P(h)}{Q(h)}
=\frac{\alpha}{h+\lambda_1}+\frac{1-\alpha}{h+\lambda_2},
\quad 0<\alpha<1,\quad \lambda_1<\lambda_2\text{ in }I\Subset(0,\Lambda),
\quad P=h+p,\quad Q=h^2+bh+c.                    \tag{34.2}
$$

Here $P,Q$ are monic and coprime. The Householder realization puts this law at the unit vector $v=M^{-1/2}Jj/\sqrt\Gamma$ in a reducing subspace of $w^\perp$, where $w=M^{1/2}\mathbf1/\|M^{1/2}\mathbf1\|$. The other eigenvalues and normalized port blocks are fixed. Choose $I$ about a fixed spectator rate $\lambda_0$ with radius less than $\lambda_0\min_{u\ne v}w_uw_v$, as in §8. The perturbation of $\lambda_0(I-ww^\top)$ then has norm smaller than each reference off-diagonal margin. Thus $L=M^{1/2}SM^{1/2}$ has $L_{uv}<0$ for every pair of distinct core vertices throughout the chart.

**Proposition 34.1 (Exact physical capacity, load and scalar observations).** For either fixed admissible $\ell\in\{1/2,1\}$, realize the complete core by unit intervals of conductivity $-L_{uv}$ and unit loops of conductivity $(Dm_v-L_{vv})/2$, and attach a length-$\ell$ lead of conductivity $\kappa m_i$ at every old port. Every interval has capacity density $\tau$ times its conductivity. All coefficients are strictly positive; the tips are precisely the degree-one vertices. Every law has exactly the common total capacity $C_*$ in (34.1). With $\rho=m(0)$, ordinary and equilibrium-normalized fixed-current dissipation are

$$
\mathcal D_j=\ell\sum_{i\in B}\frac{j_i^2}{\kappa m_i}+\Gamma\rho,
\qquad \mathcal E_j=C_*\mathcal D_j.             \tag{34.3}
$$

For $s>0$, put $z=\sqrt{\tau s}$, $h=D(\cosh z-1)$ and $f_0=z/\sinh z$. In the fixed normalized variable direction, the full tip resolvent has scalar block

$$
B_\ell(s)=b_\ell+a_\ell^2 f_0^{-1}\frac{m(h)}{1+K_\ell m(h)},
\quad a_\ell=\operatorname{sech}(\ell z),\quad
b_\ell=\frac{\tanh(\ell z)}{\kappa z},\quad
K_\ell=\kappa\sinh z\tanh(\ell z).              \tag{34.4}
$$

The other blocks are common, so one full heat matrix or one new matrix frequency order contains exactly one variable scalar order. Response and admittance prefixes are reversibly equivalent at every positive shift.

*Proof.* The interval conormal matrix is $cz\left(\begin{smallmatrix}\coth z&-\operatorname{csch}z\\-\operatorname{csch}z&\coth z\end{smallmatrix}\right)$ for a unit edge. The loops make the core vertex matrix exactly $f_0(L+hM)$. Since $L_{vv}\le\Lambda m_v$ and $D>4\Lambda$, each loop conductivity is positive. Summing the core conductivities gives core capacity $\tau D\sum_v m_v/2$; the leads add $\tau\kappa\ell\sum_{i\in B}m_i$. Their sum is exactly $C_*$. Lead elimination in each reducing block gives (34.4). It preserves all common blocks and the fixed variable direction. Heat follows by inverse Laplace transform in the same direction. At DC the loops carry no current, each lead contributes resistance $\ell/(\kappa m_i)$, and balancedness removes the stationary mode of $S$. The core energy is $\Gamma m(0)$, proving (34.3). Equilibrium normalization multiplies by $C_*$. At $s>0$ the response is positive definite, so matrix Taylor inversion exchanges its jets and those of its inverse triangularly and invertibly. The chain rule with $h'(s)>0$ preserves prefix length. These are identities of the physical full matrices, rather than a scalar observation added to them. $\square$

The informative-order convention is exactly §21: a distinct positive finite heat age costs one; a frequency prefix through derivative order $k-1$ at a positive finite shift costs $k$, counting only orders not already acquired there. The same data returned as response or admittance are cached. The policy may choose type, ages, shifts, prefix lengths and stopping by arbitrary Borel functions of the actual full transcript and an independent private seed. A two-order batch may be unrolled while its chosen shift remains fixed. There is no compact age or shift window, no separation requirement and no restriction to a countable parameter menu.

## 35. The half lead: a positive moment chart and intrinsic rank

**Proposition 35.1 (Half-lead coordinates).** Fix $\ell=1/2$, $\eta=\kappa/D$ and $c_0=(1+\eta)^{-1}$. The coefficient change

$$
\widehat P=P,\qquad \widehat Q=\frac{Q+\eta hP}{1+\eta},\qquad
\widehat m=\frac{(1+\eta)m}{1+\eta hm}
=\sum_{i=1}^2\frac{w_i}{h+\mu_i}                \tag{35.1}
$$

is analytic and invertible onto an open part of the ordinary positive two-atom probability chart $0<\mu_1<\mu_2$, $w_i>0$, $w_1+w_2=1$. On that image,

$$
B_{1/2}(s)=b_{1/2}(s)+c_0\frac{2\tanh(z/2)}z\widehat m(h),
\qquad \rho=c_0\sum_i\frac{w_i}{\mu_i}.        \tag{35.2}
$$

After subtracting known common data and dividing by $c_0$, the heat is $M_{\phi_t}=\sum_iw_i\phi_t(\mu_i)$, where

$$
\mathcal L[\phi_t(x)](s)=\frac{2\tanh(z/2)}{z(h(s)+x)}.        \tag{35.3}
$$

Every new order in a positive frequency prefix converts triangularly to $M_{(x+\zeta)^{-k}}$, $\zeta=h(s)>0$, $k=1,2,\ldots$.

*Proof.* Use $\sinh z\tanh(z/2)=\cosh z-1$ and $\operatorname{sech}^2(z/2)\sinh z=2\tanh(z/2)$ in (34.4). The inverse coefficient change is $Q=(1+\eta)\widehat Q-\eta h\widehat P$, with monicity preserved. For positivity let $T=\operatorname{diag}(\lambda_1,\lambda_2)$, $e=(\sqrt\alpha,\sqrt{1-\alpha})^\top$ and $A=I+\eta ee^\top$. Sherman–Morrison gives

$$
\frac m{1+\eta hm}=e^\top(T+hA)^{-1}e
=c_0e^\top(A^{-1/2}TA^{-1/2}+hI)^{-1}e.
$$

The middle matrix is positive definite. Also $\gcd(P,Q+\eta hP)=1$, and its denominator has degree two. Its scalar spectral measure therefore has two distinct visible positive nodes, positive residues and mass one after multiplication by $1+\eta$. Simple nodes and residues are analytic coordinates with analytic inverse to coefficients. This proves openness and preserves absolute continuity of chart priors. Inverting (35.2) in time gives (35.3). The positive scalar multiplier and $h'(s)>0$ make derivative conversion triangular with nonzero diagonal. $\square$

**Lemma 35.2 (Half-lead heat and rational independence).** For every finite $t>0$, $\phi_t$ is entire in its node variable. Any finite family consisting of $1$, heat kernels at distinct positive finite ages, distinct positive-shift rational prefixes and $1/x$ is linearly independent on every positive open interval.

*Proof.* Put $a_0=D/2$ and $\xi=e^{-z}$, so $h=a_0(1-\xi)^2/\xi$. Expanding (35.3) at $x=0$ gives

$$
[x^n]\mathcal L[\phi_t(x)]
=2(-1)^na_0^{-n-1}z^{-1}\xi^{n+1}W_n(\xi),\qquad
W_n(\xi)=\frac{(1-\xi)^{-2n-1}}{1+\xi}=\sum_{k\ge0}d_{nk}\xi^k,
\quad d_{n0}=1.
$$

Since $\mathcal L^{-1}[e^{-Lz}/z](t)=(\pi\tau t)^{-1/2}e^{-\tau L^2/(4t)}$,

$$
[x^n]\phi_t(x)=\frac{2(-1)^na_0^{-n-1}}{\sqrt{\pi\tau t}}
\sum_{k\ge0}d_{nk}e^{-\tau(n+1+k)^2/(4t)}
=\frac{2(-1)^na_0^{-n-1}}{\sqrt{\pi\tau t}}
e^{-\tau(n+1)^2/(4t)}(1+o(1)).                  \tag{35.4}
$$

For completeness, on $|\xi|=\delta/(n+1)$ with fixed small $\delta>0$, $W_n$ is uniformly bounded, hence $|d_{nk}|\le C((n+1)/\delta)^k$. Relative to $k=0$, its tail is bounded by

$$
C\sum_{k\ge1}\left(\frac{n+1}{\delta}e^{-\tau(n+1)/(2t)}\right)^k
e^{-\tau k^2/(4t)}\longrightarrow0.
$$

The coefficient bound gives infinite radius of convergence. Identification with the actual inverse transform is also valid on every bounded complex $x$-disk: choose a small $\xi$-disk on which $1+x\xi/[a_0(1-\xi)^2]$ is a unit. The exact transform has an exponentially bounded $\xi$-series there. Its Gaussian inverse series converges locally normally in $x$ and positive $t$, and also for nearby complex $t$ with $\operatorname{Re}(1/t)>0$. For sufficiently large real $s$ its termwise Laplace integrals converge absolutely and give (35.3). These diskwise functions agree near zero and glue.

In a constant-coefficient relation among $1$ and distinct heat kernels, the largest age with nonzero coefficient dominates the large-$n$ coefficient in (35.4); each smaller-age ratio decays as $e^{-\gamma n^2+O(n)}$, $\gamma>0$. This is impossible. In a relation also containing rational prefixes and $1/x$, meromorphic continuation first removes the principal parts at every negative shift and then the pole at zero. The remaining entire relation is the one just excluded. This proves linear independence, without asserting a Chebyshev zero bound. $\square$

**Lemma 35.3 (Every regular first level in the two-atom chart).** Let $f,g,r$ be real analytic on a connected positive interval and suppose $1,f,g,r$ are independent. On the positive two-atom chart, or any open part of it, set $F=M_f$, $G=M_g$, $R=M_r$. For every numerical $y$, on every connected component of the regular part of $F=y$, the map $(G,R)$ has tangent rank two at intrinsic area-almost every point. In particular, adjoining $F,G,R$ gives ambient rank three there.

*Proof.* Write the law as $w\delta_u+(1-w)\delta_v$, $0<w<1$, $u<v$, and put $C(x)=(f(x),g(x),r(x))^\top$. Direct differentiation gives

$$
\det D(F,G,R)=w(1-w)\Delta(u,v),\quad
\Delta(u,v)=\det[C(u)-C(v),C'(u),C'(v)].          \tag{35.5}
$$

The zero condition is independent of $w$. Moreover

$$
\Delta(u,u+\varepsilon)
=\frac{\varepsilon^4}{12}\det[C'(u),C''(u),C'''(u)]+O(\varepsilon^5).
$$

If $\Delta$ vanished identically, the analytic Wronskian of $f',g',r'$ would vanish identically. Independent analytic germs can be put by Taylor elimination into distinct finite vanishing orders; their leading Wronskian coefficient is a nonzero Vandermonde in these orders. Thus identically zero Wronskian forces derivative dependence, which integrates to a dependence among $1,f,g,r$, a contradiction. Analytic continuation rules out vanishing on any open ordered node set.

Every nonempty relatively open patch of a regular first level contains a point with $f(u)\ne f(v)$. Otherwise $f(u)=f(v)=y$ there; a nonconstant analytic function has isolated solutions to $f(x)=y$, so locally both nodes would be fixed and only $w$ could vary. This cannot contain an open patch of a regular two-dimensional level. Near a point with unequal values the level is the graph

$$
w=\frac{y-f(v)}{f(u)-f(v)}
$$

over an open set of node pairs. Rank failure throughout such a patch would make $\Delta$ vanish on that open set. It follows that the analytic tangent two-form $dG\wedge dR$ is nontrivial on every connected regular level component. A nontrivial real analytic tensor has an intrinsic null zero set in a countable atlas, proving the assertion. The same determinant argument also gives ambient full rank almost everywhere and hence regularity and rank two of $(F,R)$ almost everywhere before conditioning. $\square$

Apply these lemmas with $r=1/x$ and the actual half-lead kernels. They apply to two distinct heat ages, either order of heat and frequency, two distinct positive frequencies, and a first frequency value followed by its next prefix order. They exclude identities $M_g=\psi(R)$ on any open regular first-history patch. In particular no exceptional two-heat identity with an arbitrary analytic division cofactor survives; no restriction to rational cofactors or to a single physical pencil has entered the argument.

## 36. The unit lead: three nodes with both physical moment constraints

**Proposition 36.1 (Exact constrained unit-lead chart).** Fix $\ell=1$ and $\gamma=\kappa/D>0$. Put

$$
\mathcal Q(h)=(h+D)Q(h)+\gamma h(h+2D)P(h),\qquad
\nu(h)=\frac{(1+\gamma)(h+D)P(h)}{\mathcal Q(h)}.
$$

Then $\nu=\sum_{i=1}^3w_i/(h+x_i)$ is a positive three-atom probability Stieltjes law satisfying

$$
0<x_1<p<x_2<D<x_3<2D,\qquad
\sum_i\frac{w_i}{x_i-D}=0,\quad
\sum_i\frac{w_i}{(x_i-D)^2}=C=\frac{1+\gamma}{\gamma D^2}.       \tag{36.1}
$$

Set $V=C^{-1}=\gamma D^2/(1+\gamma)$ and $\sigma_i=w_i/[C(x_i-D)^2]$. These constraints and probability mass one are equivalent to

$$
\sum_i\sigma_i=1,\qquad \sum_i\sigma_ix_i=D,\qquad
\sum_i\sigma_i(x_i-D)^2=V.                     \tag{36.2}
$$

Writing $S(h)=\sum_i\sigma_i/(h+x_i)$, the exact actual response, heat and DC conversions are

$$
\begin{aligned}
S(h)&=\frac{Q(h)+\gamma(h+D)P(h)}{\mathcal Q(h)},\\
B_1(s)&=\frac D\kappa f_0(s)^{-1}S(h(s)),\\
H_t^{\rm variable}&=\frac D\kappa M_{\Phi_t},\qquad
\rho=\frac D\kappa M_{1/x}-\frac1\kappa,\\
\Phi_t(x)&=\frac1{D\sqrt{\pi\tau t}}
\left[1+2\sum_{n\ge1}e^{-\tau n^2/(4t)}T_n(1-x/D)\right].
\end{aligned}                                                    \tag{36.3}
$$

The physical image is open in the three-node chart with weights

$$
\sigma_i=\frac{(D-x_j)(D-x_k)+V}{(x_i-x_j)(x_i-x_k)},\qquad
\{i,j,k\}=\{1,2,3\}.                              \tag{36.4}
$$

*Proof.* In (34.4), $K_1=\gamma h(h+2D)/(h+D)$. For $T=\operatorname{diag}(\lambda_1,\lambda_2)$ and $e=(\sqrt\alpha,\sqrt{1-\alpha})^\top$, the matrices

$$
A=\operatorname{diag}(I+\gamma ee^\top,1),\qquad
K=\begin{pmatrix}T+\gamma Dee^\top&D\sqrt\gamma e\\D\sqrt\gamma e^\top&D\end{pmatrix}
$$

are positive definite: the bottom-entry Schur complement of $K$ is $T$. The scalar resolvent of $K+hA$ at $(e,0)$ is $(h+D)P/\mathcal Q$ and its mass is $1/(1+\gamma)$. Coprimality and $P(-D)\ne0$ exclude cancellation, since $\mathcal Q(-D)=-\gamma D^2P(-D)\ne0$. Its reduced cubic denominator therefore has three distinct visible positive poles, with strictly positive residues. Stieltjes interlacing gives $0<x_1<p<x_2<D<x_3$. Since

$$
\mathcal Q(-2D)=-DQ(-2D)<0,\qquad \mathcal Q(-D)>0,
$$

and there is only one node above $D$, it lies below $2D$. Evaluation of $\nu$ and $\nu'$ at $-D$ gives both equations in (36.1); the derivative has the negative Stieltjes sign.

Reweighting gives (36.2) exactly. Conversely $w_i=C(x_i-D)^2\sigma_i$ recovers normalization and both rational constraints. Polynomial division yields

$$
\nu(h)=C\big((h+D)^2S(h)-(h+D)\big).
$$

Substitution in (34.4), using $h+D=D\cosh z$, cancels its known additive term and gives (36.3). Thus the heat there includes the actual contribution of that cancellation; it is not obtained by discarding a time-dependent common term without accounting for it. Formula (36.4) solves the nonsingular Vandermonde system for mass, mean and second moment. Finally the three nonleading cubic coefficients of $\mathcal Q$ have Jacobian matrix

$$
\begin{pmatrix}\gamma&1&0\\2\gamma D&D&1\\0&0&D\end{pmatrix}
$$

in $(p,b,c)$, of determinant $-\gamma D^2\ne0$. Simple ordered-root coordinates are locally analytic and invertible. Hence the physical image is open, and all coordinate changes preserve absolute continuity. Both physical moment constraints remain imposed. $\square$

## 37. The unit-lead heat sign and the mixed scalar families

**Lemma 37.1 (Strict sign at every finite positive age).** The entire function $\Phi_t$ in (36.3) satisfies $(-1)^k\Phi_t^{(k)}(x)>0$ for every integer $k\ge0$, every finite $t>0$ and every real $x<2D$. In particular $\Phi_t'''<0$ on $J=(0,2D)$, with no early-time restriction.

*Proof.* The Chebyshev series converges locally normally in complex $x$. Put $u=\tau/(4t)>0$ and $q_0=e^{-u}\in(0,1)$. The normally convergent Laurent product

$$
P_{q_0}(w)=\prod_{n\ge1}(1+q_0^{2n-1}w)(1+q_0^{2n-1}/w)
$$

satisfies $P_{q_0}(q_0^2w)=q_0^{-1}w^{-1}P_{q_0}(w)$. Its Laurent coefficients therefore satisfy $c_{n+1}=q_0^{2n+1}c_n$, giving $P_{q_0}=c_0\sum_{n\in\mathbb Z}q_0^{n^2}w^n$ with $c_0>0$ by evaluation at $w=1$. Substitute $w+w^{-1}=2(1-x/D)$. Each factor pair becomes $(1+q_0^{2n-1})^2(1-x/\zeta_n)$, where

$$
\zeta_n=D\big[1+\cosh((2n-1)u)\big]>2D.
$$

Thus, first on the trigonometric interval and then by entire continuation,

$$
\Phi_t(x)=K_t\prod_{n\ge1}(1-x/\zeta_n),\qquad K_t>0.
$$

Since $\sum_n1/\zeta_n<\infty$, the products and their derivatives converge locally normally. For $x<2D$ all factors are positive and the product is nonzero. Differentiating gives

$$
(-1)^k\Phi_t^{(k)}(x)
=k!\Phi_t(x)\sum_{i_1<\cdots<i_k}\prod_{j=1}^k(\zeta_{i_j}-x)^{-1}>0
$$

for $k\ge1$; the sum converges and has positive terms. The case $k=0$ is product positivity. $\square$

**Lemma 37.2 (Independence for every fresh two-order mixed pair).** Let $f$ be either $\Phi_a$ at any $a>0$ or $(x+\zeta)^{-1}$ at any $\zeta>0$. A fresh second row $g$ may be a distinct heat age, a value at a different positive shift, or $(x+\zeta)^{-2}$ extending the first frequency value. For every such pair, $f'''<0$ on $J$ and $1,x,x^2,f,g,1/x$ are linearly independent on every open subinterval of $J$.

*Proof.* The heat sign is Lemma 37.1; the rational first row has third derivative $-6(x+\zeta)^{-4}<0$. In a relation, meromorphic continuation removes the coefficient of $1/x$ at zero and the rational coefficients by principal parts at the negative shifts, including the order-two part at a repeated shift. The remaining functions are entire. Substitute $x=D(1-\cos\theta)$: the polynomial of degree at most two has no Fourier orders $n\ge3$. At these orders two distinct heat ages give coefficients proportional to $a^{-1/2}e^{-\tau n^2/(4a)}$ and $b^{-1/2}e^{-\tau n^2/(4b)}$. The larger age dominates as $n\to\infty$, removing both coefficients successively. With one heat the same argument removes its coefficient directly. The remaining polynomial is zero. $\square$

## 38. Intrinsic conditional rank in the unit-lead constrained chart

**Theorem 38.1 (Every first level with both moments fixed).** Fix $D,V>0$ and the positive node domain

$$
\Omega=\left\{0<l<z<D<h<2D:\quad
\frac V{D-l}<h-D<\frac V{D-z}\right\},           \tag{38.1}
$$

with weights (36.4). Let $f,g,r$ be analytic on $J=(0,2D)$, with $f'''<0$ and $1,x,x^2,f,g,r$ independent. Put $F=M_f$, $G=M_g$, $R=M_r$, retaining mass, mean $D$ and variance $V$ exactly. Then $F$ is a submersion. On every connected component of every nonempty $F=y$ level, including after restriction to any open physical subchart, $(G,R)$ has tangent rank two at intrinsic area-almost every point. Equivalently $D(F,G,R)$ has rank three there.

*Proof.* The inequalities (38.1) are exactly positivity of (36.4) when two nodes lie below $D$. Let $p_f$ be the quadratic interpolant to $f$ at the three nodes. Differentiating the three fixed polynomial moments gives

$$
\partial_{x_i}M_f=\sigma_i\big(f'(x_i)-p_f'(x_i)\big)
=\sigma_i\prod_{j\ne i}(x_i-x_j)f[x_1,x_2,x_3,x_i].       \tag{38.2}
$$

The order-three repeated-node divided difference is negative by the mean-value formula and $f'''<0$. Thus $(F_l,F_z,F_h)$ has signs $(-,+,-)$; in particular $F_h<0$ and every first level is a regular analytic surface.

All two-node probability laws with mean $D$ and variance $V$, one node on either side of $D$, have the form

$$
u(s)=D-s,\quad v(s)=D+V/s,\quad
\alpha(s)=\frac V{s^2+V},\quad \beta(s)=\frac{s^2}{s^2+V},\quad
T_f(s)=\alpha(s)f(u(s))+\beta(s)f(v(s)).           \tag{38.3}
$$

For nodes in $J$,

$$
T_f'(s)=-V(1+V/s^2)f[u,u,v,v]>0.                \tag{38.4}
$$

Indeed the derivative functional is supported on the two values and first derivatives and annihilates every quadratic, so it is a multiple of this divided difference. Its value on $x^3$, whose moment is $D^3+3DV+V(V/s-s)$, fixes the displayed coefficient.

Start at any $(l_0,z_0,h_0)\in\Omega$ with $F=y$. Put $s_-=V/(h_0-D)$ and $s_+=D-l_0$. Positivity gives $D-z_0<s_-<s_+$, and

$$
T_f(s_-)<y<T_f(s_+).                            \tag{38.5}
$$

Here are the signs, including the exterior interpolation points. At $s_-$ the lower node $D-s_-$ lies between $l_0,z_0$ and the upper node is $h_0$. The quadratic Hermite interpolant with a double node at $D-s_-$ and simple node at $h_0$ has error $f'''(\xi)(x-(D-s_-))^2(x-h_0)/6$, positive at $l_0,z_0$. Equality of the first two polynomial moments gives the first strict inequality. At $s_+$, interpolate simply at $l_0$ and doubly at $D+V/(D-l_0)\in(D,h_0)$. The error $f'''(\xi)(x-l_0)(x-v)^2/6$ is negative at $z_0,h_0$, giving the second inequality. The repeated-node Rolle remainder holds on the full hull including exterior evaluation points, and every hull used here lies in $J$.

Equations (38.4)–(38.5) give a unique $s_0\in(s_-,s_+)$ with $T_f(s_0)=y$. Its two nodes satisfy

$$
l_0<u=D-s_0<D-s_-<z_0<D<v=D+V/s_0<h_0<2D.       \tag{38.6}
$$

The same connected first level reaches this two-node boundary law. Hold $z=z_0$ and increase $l$ from $l_0$ to $u$. Put $H_{\min}(l)=D+V/(D-l)$. For $l<u$, $F(l,z_0,h_0)\le y$, while at $h=H_{\min}(l)$ the middle weight is zero and the first moment is $T_f(D-l)>y$. Strict decrease in $h$ gives a unique analytic $h(l)$ with

$$
H_{\min}(l)<h(l)\le h_0,\qquad F(l,z_0,h(l))=y.
$$

By (38.2), $h'(l)<0$. Its limit is $v$: a larger limit $h_*>v$ would imply $F(u,z_0,h_*)<F(u,z_0,v)=y$, contradicting continuity along the level. The middle weight tends to zero and the outer weights tend to $\alpha(s_0),\beta(s_0)>0$. The path stays in $\Omega$ until its endpoint. This is an auxiliary analytic continuation, not a claim that the boundary law itself is an original physical $q=2$ graph.

Suppose now that $\det D(F,G,R)$ vanished on a nonempty relatively open first-level patch in a physical open subchart. The analytic identity theorem extends the vanishing along its connected regular level in $\Omega$, including the path just constructed. Near the limiting law, allow a small signed middle weight $\varepsilon$ at $z$ near $z_0$ and write

$$
\mu_{\varepsilon,z}=\varepsilon\delta_z
+A(\varepsilon,z)\delta_{U(\varepsilon,z)}
+B(\varepsilon,z)\delta_{W(\varepsilon,z)}.
$$

Impose all four equations $M_1=1$, $M_x=D$, $M_{x^2}=D^2+V$, $M_f=y$. At $\varepsilon=0$ take $(A,B,U,W)=(\alpha,\beta,u,v)$. Their derivative matrix in these four variables is the value and weighted-derivative Hermite matrix of $1,x,x^2,f$ at $u,v$. It is invertible: a left null vector would give $p_2+\lambda f$ with double zeros at both nodes; repeated Rolle forces $\lambda f'''$ to vanish between them, hence $\lambda=0$, and then the quadratic is zero. The analytic implicit function theorem solves the four equations. For small $\varepsilon>0$ and $z$ in an interval about $z_0$ inside $(u,D)$ the three weights are positive and the nodes are in $\Omega$. The parameters $(\varepsilon,z)$ are level coordinates: extraction of the middle weight and middle node is a local inverse. This connected rectangle meets the previous path by uniqueness of the endpoint solution, so it lies on the same connected level component. No global connectedness of all first levels is assumed.

Let $V_f=\operatorname{span}(1,x,x^2,f)$. For analytic $k$ let $I_k\in V_f$ match $k,k'$ at both $u,v$, and set $A_k(z)=k(z)-I_k(z)$. The same invertible Hermite matrix proves existence and uniqueness. Differentiating the four exact moment equations yields

$$
M_k(\mu_{\varepsilon,z})=M_k(\mu_0)+\varepsilon A_k(z)+O(\varepsilon^2).       \tag{38.7}
$$

To see the coefficient, the first variation is $k(z)$ plus a linear combination of the four endpoint jets; it annihilates $V_f$. Subtracting $I_k$ therefore leaves precisely $k(z)-I_k(z)$. The remainder and its $z$ derivatives are locally analytic. Consequently

$$
\det D_{\varepsilon,z}(G,R)
=\varepsilon\big(A_gA_r'-A_g'A_r\big)+O(\varepsilon^2).       \tag{38.8}
$$

Its vanishing for all small positive $\varepsilon$ forces $A_gA_r'-A_g'A_r=0$ on that interval. The residual $A_r$ is not identically zero, by the assumed six-function independence. On a smaller interval with $A_r\ne0$, $(A_g/A_r)'=0$, so $g-kr=I_g-kI_r\in V_f$ for a constant $k$. Analytic continuation contradicts independence. Hence the determinant cannot vanish on any open first-level patch. Its analytic zero set is area-null in a countable atlas on each connected surface. Restriction back to every physical open subchart proves the result. Both fixed polynomial moments were retained along the path and the boundary perturbation. $\square$

Lemmas 37.1–37.2 apply this theorem to every numerical first heat or frequency choice and every genuinely fresh allowed second row, with $r=1/x$. In particular it holds for every positive pair $a\ne b$ and every nonempty first-heat level, not just almost every pair or generic first answers. Individual rank-defect points and curves remain allowed. The physical mixed-rank defects noted in the half-and-unit audit therefore do not contradict this intrinsic assertion. A nonconstant exceptional identity on an open history component would contradict (38.8), even with an arbitrary analytic division cofactor.

## 39. All Borel choices, mixed sampling and conditional atomlessness

**Theorem 39.1 (Universal two-order lower bound).** In either fixed admissible physical experiment $\ell=1/2$ or $\ell=1$, let the prior be absolutely continuous in the original three-dimensional law chart. Every Borel mixed policy of total informative cost at most two, with an arbitrary independent private seed and any Borel real estimate, has probability zero of exact recovery of $\mathcal D_j$ or $\mathcal E_j$. DC has an atomless conditional law at almost every reached terminal transcript. For each deterministic policy, at coefficient-Lebesgue-almost every model there are arbitrarily close original positive graphs with different DC and the identical full transcript, including actions and stopping information.

*Proof.* Fix a seed value, so the policy is deterministic. Both coordinate changes are analytic diffeomorphisms onto physical open subcharts and preserve prior absolute continuity. After the known physical conversions, write $F=M_f$ for the first informative row, $G=M_g$ for a fresh second row and $R=M_{1/x}$ for the DC coordinate. At half lead, Lemmas 35.2–35.3 show ambient rank two of $(F,R)$ almost everywhere and tangent rank two of $(G,R)$ almost everywhere on every regular first level for every frozen fresh choice. At unit lead, $F$ is a submersion everywhere by Theorem 38.1, and Lemma 37.2 supplies its hypotheses for each mixed pair. The ambient full-rank locus is nonempty in every open physical chart, so its analytic complement is null. The initial DC coordinate itself is a submersion at unit lead by (38.2) applied to $1/x$, whose third derivative is $-6/x^4<0$; at half lead $\partial_w R=1/u-1/v\ne0$.

Scalar coarea/disintegration now gives, for almost every first answer $y$, a conditional model law $K_y$ with an intrinsic area density on the regular part of $F=y$. No positivity assumption on the prior density is required. At this numerical answer and fixed seed, the Borel policy selects one numerical type and parameter for its next informative action. Thus $g=g_y$ is a fixed analytic scalar function on this fiber. The preceding intrinsic statements hold for this very choice on every regular connected component, for every $y$ and every fresh allowed parameter. No uncountable union of fixed-schedule null sets is used.

On the first level the map $T_y=(G,R)$ has nonzero two-dimensional Jacobian at $K_y$-almost every point. The regular locus has countably many local inverse charts; smooth change of variables on these charts shows that $(T_y)_*K_y$ is absolutely continuous in the plane. The discarded rank-defect set has $K_y$ mass zero. For any Borel estimate $\widehat R(y,G)$, its graph has planar Lebesgue measure zero by Fubini, because every vertical section is a singleton. Its conditional exact-success probability is therefore zero. Equivalently, after the second answer the conditional DC law is atomless almost surely. Integrating over $y$ proves the fixed-seed conclusion.

If the policy stops after one informative row, choose any auxiliary fresh second row in the same lemmas. Their tangent rank assertion makes $dR$ nonzero almost everywhere on the first level; scalar coarea on that level makes $R$ atomless already. With no informative row the initial DC submersion gives the same result. Repeated heat ages, old frequency orders and equivalent response/admittance data are cached; stopping decisions add no model information once the answers and seed are fixed. A countable cache-only tail is Borel-replayable from the finite informative history. The finite index of a second actual acquisition, if present, is handled by a countable partition. This covers estimates based on such tails as well as finite stopping.

All mixed possibilities at cost two are exhausted: heat then distinct heat, heat then frequency value, frequency value then heat, two values at distinct shifts, or a frequency value and its first derivative at the same shift. A two-order frequency batch is unrolled with its chosen shift frozen; allowing extra feedback between its rows only enlarges the policy class already bounded. Prefix conversion follows by differentiating (35.2) or (36.3). Its diagonal coefficients are nonzero because the scalar prefactors and $h'(s)$ are nonzero. Full matrix Taylor inversion permits mixing response and admittance without changing the information or cost.

Measurability requires no derivative of the policy. The kernels and node derivatives are jointly continuous in finite positive ages and shifts. Composition with the selected Borel parameters gives Borel success and defect events. Regular conditional kernels integrate these parameterized Borel events measurably. One can equivalently use countable parametric implicit charts and a Borel partition for the coarea construction. The seed is independent of the model, so conditioning on it leaves the physical prior unchanged; joint measurability and Tonelli integrate the zero success probabilities. No claim is made about a chosen version of a conditional law at a null or unreached transcript.

At almost every reached model with two fresh rows, $(F,G,R)$ is locally invertible. Varying $R$ while fixing $F,G$ gives arbitrarily close points in the original physical open image with different dissipation. With one or no informative row, use the corresponding submersion. Equal earlier full answers replay exactly the same Borel actions, cached replies and stopping decisions, giving full transcript siblings. Applying this argument with a strictly positive chart density, or countably many bounded such densities covering the chart, gives the stated coefficient-Lebesgue-almost-everywhere deterministic conclusion. $\square$

## 40. Three values, a Borel decoder and the exact count

**Proposition 40.1 (Three fixed positive frequencies reconstruct every physical law).** In either experiment, any three fixed distinct positive shifts suffice to reconstruct $P,Q$, $\rho$ and both dissipations at every model, by a Borel decoder.

*Proof.* At each shift (34.4) is an invertible known fractional linear transform of $m(h)$, with positive physical denominator and nonzero derivative. Thus the full response gives $y_i=m(\zeta_i)$ at three distinct positive transformed shifts. Two monic laws agreeing there have cross numerator $P_1Q_0-P_0Q_1$ of degree at most two, since their cubic leading terms cancel. Three distinct zeros force it to be zero; coprimality and monicity identify both polynomials.

Explicitly solve for $(b,c,p)$ in

$$
y_i\zeta_i b+y_ic-p=\zeta_i-y_i\zeta_i^2,\qquad i=1,2,3.       \tag{40.1}
$$

A homogeneous solution would make $\delta p\,Q-P(\delta b\,h+\delta c)$ a quadratic with those three zeros, hence the zero polynomial. Coprimality forces $\delta p=\delta b=\delta c=0$. The system is nonsingular on valid physical data and its inverse is rational, hence Borel. It returns $\rho=p/c$ and (34.3). Set the decoder to any value where this solve or its physical admissibility check fails; nonsingularity and the recovered chart conditions define a Borel valid-data set. $\square$

**Corollary 40.2 (Sharp unrestricted mixed count at both specified leads).** On the fixed positive $q=2$ family, for each $\ell\in\{1/2,1\}$ with $D_\ell>4\Lambda$, the minimum informative-order budget for exact fixed-current DC reconstruction is three. Three values recover DC at every model; every policy with budget at most two has exact success probability zero under every absolutely continuous chart prior, even with arbitrary Borel adaptation, mixed full heat/response/admittance prefixes and an independent seed.

*Proof.* Combine Theorem 39.1 with Proposition 40.1. The upper bound is deterministic and holds pointwise. The lower bound is the stated prior-and-seed exact-risk assertion, not an assertion about singular priors or every individual model. $\square$

**Proposition 40.3 (One design realizing both admissible ratios with the same capacity and current).** Take two ports and two hidden vertices, $M=I_4$, $\lambda_0=1$, $I=(0.9,1.1)$, $\Lambda=2$, $\tau=\kappa=1$, $D_0=33/2$ and the fixed physical tip current $j=(1,-1)$. Both ratios are admissible and every graph in either family has capacity $33$. The two ordinary dissipation formulas are $1+2\rho$ at the half lead and $2+2\rho$ at the unit lead; equilibrium normalization multiplies each by $33$.

*Proof.* The stationary vector has entries $1/2$, so the radius $0.1$ of $I$ is below the reference off-diagonal margin $1/4$. Thus all complete-core conductivities remain positive. Here $D_\ell=33/2-\ell$, giving $D_{1/2}=16$ and $D_1=31/2$, both greater than $4\Lambda=8$. Loops are strictly positive, each lead has conductivity one, $C_*=(33/2)4/2=33$ and $\Gamma=2$. The lead contribution is $2\ell$, proving the formulas by (34.3). All parameters are chosen before observation; no data-dependent physical design or unit rescaling is used. $\square$

## 41. Sources, independent review and the remaining boundary

This continuation was prepared by Codex as an ordinary mathematical manuscript from the following complete companions, preserving the separate author and referee contributions. The half-lead construction and conditional argument are in [the exceptional-pencil proof](../next-metric-two-heat-exceptional-pencil-20261203/proof.txt), SHA-256 `ac0c03605ae3612c5db87ad00fcb59243fe7414f76e344d45764df449de32826`. The independent [half-and-unit-lead audit](../next-metric-half-and-unit-lead-audit-20261203/proof.txt), SHA-256 `9196429a3e75d715398b008b1b1f2bad42a25a75f4bb08854568f5591a4724f6`, accepts the half-lead result, checks both unit-lead constraints and records physical pointwise rank defects; it explicitly did not settle unit-lead conditional feedback. The later [unit-lead conditional proof](../next-metric-unit-two-heat-conditional-20261203/proof.txt), SHA-256 `fc5df5583d3a50f61c8f1d17218a4aec0c69ff370dd415075fc24816436866f2`, supplies the boundary continuation and transverse residual argument. Its [independent audit](../next-metric-unit-two-heat-independent-audit-20261203/proof.txt), SHA-256 `7c19db5a3e10c946bbb3aaf94ea41889226e4a1a19ec2e5c435db42c8f35966b`, explicitly identifies that submitted hash and accepts the ordinary proof, with conditional atomlessness qualified almost surely. That audit is not a fresh independent review of the editorial continuation itself.

The physical antecedents are §§1, 6, 8, 21 and 23–25 of this volume. The current published volume was compared at source commit `fa590e38427577aeea2ae4d2a08a907beea5c1c7`, file SHA-256 `b20caf913a84223aa7068d18399c75a15cdda3c1282987f1e1a3a253f07d261d`, with its existing 1,257 lines and final append anchor preserved. [Immutable predecessor](https://github.com/the-omega-institute/trureturing-source-theories/blob/fa590e38427577aeea2ae4d2a08a907beea5c1c7/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md) · [Theory #203](https://github.com/the-omega-institute/trureturing-source-theories/pull/203) · [Theory #233](https://github.com/the-omega-institute/trureturing-source-theories/pull/233).

The equilateral reduction has the primary antecedent Olaf Post, *Equilateral quantum graphs and boundary triples*, arXiv:0712.1501v2, Lemmas 5.4–5.5 and Theorem 5.7, as documented in §33. The fixed-load Schur complement, positive spectral realization and observation-cost experiment are reused from this volume. The additional two special lead transformations, constrained level continuation, and Borel mixed count are derived above from the supplied proofs and audits using analytic moment geometry, Hermite interpolation, the theta product and coarea. No claim that these adaptive results already occur in Post, no new exhaustive literature search and no global priority claim is made. [Post primary source](https://arxiv.org/pdf/0712.1501v2).

Only the main trureturing pin `a7207ff3c8e732eb6a72a3cb3a6dcce4658bc388` was used for shared main-repository reads. No theorem here is presented as Lean-verified, kernel-accepted or frozen, and no new formal-library consequence is attributed to a source read. The source proofs and their independent ordinary audits support the mathematical claims; numerical examples in the companions are supplementary and do not establish the universal quantifiers.

The general open question in §25 is narrowed here only for $q=2$ at $\ell=1/2,1$. Arbitrary other lead ratios, larger-atom unrestricted thresholds, noise stability and singular priors are not settled by this continuation. Broader half-integer-lead material awaiting independent review is excluded even if a companion discusses related general directions. The conclusion is intrinsic almost-everywhere rank on each frozen regular first level and almost-sure conditional atomlessness at reached transcripts; it is not everywhere rank, nor a statement about conditional-law versions at null histories.

## 追加锚（本行以下为增补区）

## 42. Finite-shift continuation in the positive three-atom half-lead experiment

This batch continues §41 on the fixed $q=3$ family, with literal lead length $\ell=1/2$. It proves finite common-curvature ranges for every pair of positive heat ages, exhibits an actual mixed-curvature failure of the four-function Chebyshev criterion, and proves regular prefixes and conditional fourth-order exclusion on a neighborhood of that example. The final policy class allows both remaining prefix settings to depend on the first reply and an independent seed; the seed fixes the first input. The fully adaptive third-setting case remains open. All predecessor bytes and numbering are retained.

Keep the fixed positive Householder graph, topology, diagonal vertex masses, physical current, $\tau,\kappa,D_0$ and positivity interval of §§8, 21 and 34. The same rank-one calculation as Proposition 35.1 applies to three visible atoms. Write $\mu=\sum_{i=1}^3w_i\delta_{x_i}$ for the transformed spectral probability law, with $0<x_1<x_2<x_3<\Lambda$, $w_i>0$ and $\sum_iw_i=1$. This spectral mass one is distinct from the fixed graph heat capacity

$$
D=D_0-\kappa\frac{\sum_{i\in B}m_i}{\sum_vm_v}>4\Lambda,
\qquad C_*=\frac{\tau D_0\sum_vm_v}{2}.
$$

Put $\eta=\kappa/D$, $c_0=(1+\eta)^{-1}$, $z=\sqrt{\tau s}$ and $A=h(s)=D(\cosh z-1)$. The actual variable response block, the calibrated heat moments and the physical DC target are

$$
\begin{aligned}
B_{1/2}(s)&=\frac{\tanh(z/2)}{\kappa z}
+c_0\frac{2\tanh(z/2)}z F_A,
&F_A&=M_{(x+A)^{-1}}(\mu),\\
H_t&=M_{\phi_t}(\mu),
&\mathcal D_j&=\frac12\sum_{i\in B}\frac{j_i^2}{\kappa m_i}
+\Gamma c_0M_{1/x}(\mu),\qquad \mathcal E_j=C_*\mathcal D_j.
\end{aligned}                                                    \tag{42.1}
$$

Here the physical heat block is its known common contribution plus $c_0H_t$, and all other matrix blocks are common. Thus these are invertible calibrations of measured replies, not additional measurements. Response/admittance Taylor inversion and $h'(s)>0$ convert each acquired frequency prefix triangularly, with nonzero diagonal, to $M_{(x+A)^{-k}}$. One finite positive heat age costs one; a frequency prefix costs its number of previously unseen orders. A frequency derivative without its required preceding orders is not a free fourth action.

The exact kernels from Theorem 1.1 and (35.3) are

$$
\begin{aligned}
\Phi_t(x)&=\frac{1+2\sum_{n\ge1}e^{-n^2\tau/(4t)}T_n(1-x/D)}{D\sqrt{\pi\tau t}},\\
\phi_t(x)&=\frac{2D[\Phi_t(x)-\Phi_t(2D)]}{2D-x},
&\mathcal L[\phi_t(x)](s)&=\frac{2\tanh(z/2)}{z(h(s)+x)}.
\end{aligned}                                                    \tag{42.2}
$$

All ages below are arbitrary finite positive numbers unless a local design region is expressly specified. With $w=2D-x$ the theta product gives

$$
\phi_t(2D-w)=c_tQ_t(w),\quad c_t=2D\Phi_t(2D)>0,\quad
Q_t(w)=\frac{P_t(w)-1}{w},\quad
P_t(w)=\prod_{n\ge1}(1+\lambda_n(t)w),
$$

$$
\lambda_n(t)=\frac1{D[\cosh((2n-1)\tau/(4t))-1]}
=\frac{2q_t^{2n-1}}{D(1-q_t^{2n-1})^2},\qquad q_t=e^{-\tau/(4t)}.       \tag{42.3}
$$

These products and derivatives converge normally on compact sets. Their positive coordinate lists increase strictly with age. The product derivation and original three-atom physical reduction are retained in the [model companion](../next-metric-half-lead-q3-four-orders-20261203/proof.txt); the exact two-heat conditional boundary argument is in the [prefix companion](../next-metric-half-lead-q3-four-orders-20261203/two-heat-prefix-chebyshev.txt). Their other claims are not added to this batch merely by attaching the complete originals.

## 43. Strict divided products and the finite common-curvature cones

**Lemma 43.1 (Strict translated divided-product inequality).** Let $B(w)=\prod_n(1+\beta_nw)$ have infinitely many positive coordinates with an exponential tail. For $H=(B-1)/w$, $w\ge0$, and $c_j=H^{(j)}(w)/j!$, put $a=c_1^2-c_0c_2$, $b=c_2^2-c_1c_3$. Then

$$
a>0,\qquad b>0,\qquad
4ab-(c_1c_2-c_0c_3)^2>0,
$$

and $bL^2+(c_0c_3-c_1c_2)L+a>0$ for every real $L$.

*Proof.* The classical Pólya–Schur multiplier theorem applies to $\gamma_k=1/k!$: its Jensen polynomials are $L_n(-z)$, whose zeros are negative by Laguerre orthogonality. The exponential Borel transform of a finite product has negative real zeros; its derivative is the Borel transform of the divided product. Translation before the Borel transform needs a further argument. For a polynomial $H$ set

$$
F_w(z)=\sum_{k\ge0}\frac{H^{(k)}(w)}{(k!)^2}z^k,
\qquad \partial_wF_w=zF_{w,zz}+F_{w,z}.
$$

For simple zeros $-y_i<0$, the root equations are $y_i'=1+2y_iS_i$, $S_i=\sum_{j\ne i}(y_i-y_j)^{-1}$. Direct differentiation gives

$$
\frac d{dw}\log\prod_{i<j}(y_i-y_j)^2=4\sum_i y_iS_i^2\ge0,
\qquad \frac d{dw}\sum_i y_i=n^2.
$$

Thus no collision occurs, roots remain bounded on finite intervals, and no first contact with zero occurs because its velocity would be $1$. Approximation handles repeated roots. For the infinite product, finite transforms converge locally uniformly, dominated by $H(w+|z|)$. Exponential tails give logarithmic maximum growth $O(\log^2(2+|z|))$. The limit is an entire function of order zero with positive coefficients in every degree. Hurwitz and Hadamard factorization give

$$
F_w(z)=c_0\prod_i(1+\alpha_i z),\qquad
\alpha_i>0,\quad\sum_i\alpha_i<\infty,
$$

with infinitely many factors. Put $p_j=\sum_i\alpha_i^j$. Differentiation at zero yields $c_1/c_0=p_1$, $c_2/c_0=p_1^2-p_2$, $c_3/c_0=p_1^3-3p_1p_2+2p_3$. Hence $a/c_0^2=p_2>0$ and

$$
\frac{4ab-(c_1c_2-c_0c_3)^2}{c_0^4}=4(p_2^3-p_3^2)>0.
$$

Strictness follows from at least two positive factors. It also forces $b>0$ and a negative quadratic discriminant, proving the assertion without losing strictness in the infinite limit. The full translation and factorization argument is in the [finite-shift proof](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/proof.txt). $\square$

**Theorem 43.2 (Every finite pair in the common-curvature cones).** Fix $0<a<b$, $J=(0,\Lambda)$, $\Lambda<D/4$, and $f_t(x)=(x+A)\phi_t(x)$. Set $R_t=Q_t'/Q_t''$, $T_t=Q_t'''/Q_t''$, evaluated at $2D-x$, and $L=A+x$. Then $R_a>R_b$, $T_a<T_b$, and

$$
\left(\frac{f_b''}{f_a''}\right)'<0
\quad\text{if }L>2R_a\text{ or }L<2R_b.                    \tag{43.1}
$$

In particular this holds throughout $J$ whenever

$$
A\ge A_{\rm cvx}:=2R_a(2D),
\qquad\text{or}\qquad
0<A\le A_{\rm low}:=2R_b(2D-\Lambda)-\Lambda
\quad(A_{\rm low}>0).                                    \tag{43.2}
$$

These are exactly the everywhere common-convexity and common-concavity ranges, respectively. Endpoint equality is valid on open $J$. There is no intermediate failure window within either common-curvature cone.

*Proof.* Remove one coordinate $\lambda$ from a product and write $Q=H+\lambda B$. Lemma 43.1 gives

$$
\partial_\lambda R=\frac{2(c_0c_2-c_1^2)}{(Q'')^2}<0,
\qquad \partial_\lambda T=\frac{12(c_2^2-c_1c_3)}{(Q'')^2}>0,
\qquad RT<\frac32.
$$

For $C=A+2D$, $U=(C-w)H$, $V=(C-w)B$, one has $V=wU+C-w$ modulo the displayed affine term, and

$$
U''V'''-U'''V''=3(U'')^2-2U'U'''
=12[bL^2+(c_0c_3-c_1c_2)L+a]>0.
$$

Since $x=2D-w$, $\partial_\lambda(f'''/f'')<0$ wherever $f''\ne0$. In either stated cone, $L-2R$ keeps one nonzero sign along every coordinatewise interpolation between the age lists. The first coordinate increase is strict; all subsequent increases preserve that strict loss. Normal convergence dominated by the larger exponential list passes it to the infinite product. Thus $f_b'''/f_b''<f_a'''/f_a''$, and their same-sign curvatures imply (43.1). Finally $h_t(x)=2R_t(2D-x)-x$ has $h_t'=2R_tT_t-3<0$. Its endpoint extrema give precisely (43.2). $\square$

**Corollary 43.3 (Conditional fourth-order exclusion in the finite cones).** On the same positive three-atom physical chart, fix a numerical prefix containing $H_a,H_b,F_A$ satisfying (43.2). Every fixed genuinely fresh admissible fourth scalar order has intrinsic joint rank two with DC almost everywhere on every nonempty connected regular prefix-history component. For a Borel fourth action chosen from such a reached history and an independent seed, exact DC success has probability zero under every absolutely continuous physical-chart prior, with conditional assertions made almost surely.

*Proof.* The [prefix companion](../next-metric-half-lead-q3-four-orders-20261203/two-heat-prefix-chebyshev.txt) proves this implication from $f''>0$ and a strictly signed derivative of $k''/f''$. In the convex cone take $f=f_a$, $k=-f_b$; in the concave cone take $f=-f_a$, $k=f_b$, negating the respective recorded moments. Then $f''>0$ and $(k''/f'')'>0$. These invertible row changes preserve positive weights, normalization and history fibers. Its ordered Hermite interpolation, history-preserving two-atom continuation and transverse residual argument therefore apply. The independence of the six actual rows follows from Lemma 35.2 by division by $x+A$. No high-shift limit or early-time assumption is used here. $\square$

## 44. A physical mixed-curvature zero with exact infinite-product replay

**Proposition 44.1 (Quadratic classification and an actual order-four rank failure).** At each $x$ put $\Delta R=R_a-R_b>0$, $\Delta T=T_b-T_a>0$, $E=T_bR_a-T_aR_b>0$. Then

$$
\begin{aligned}
f_t''&=c_tQ_t''(L-2R_t),& f_t'''&=c_tQ_t''(3-LT_t),\\
W_4&:=f_a''f_b'''-f_b''f_a'''
=c_ac_bQ_a''Q_b''N,& N&=-\Delta T L^2+2EL-6\Delta R.
\end{aligned}                                                    \tag{44.1}
$$

All factors outside $N$ are positive. Let $d=E^2-6\Delta R\Delta T$. If $d<0$ there is no zero; if $d=0$ there is one double zero $L=E/\Delta T$; if $d>0$ the two positive roots are

$$
L_- =\frac{6\Delta R}{E+\sqrt d},\qquad
L_+ =\frac{E+\sqrt d}{\Delta T}.
$$

Every real zero lies strictly between $2R_b$ and $2R_a$. For the literal physical parameters

$$
D=\tau=1,\quad \Lambda=\frac15,\quad
a=\frac1{4\log4},\quad b=\frac1{4\log2},\quad
A=\frac{3665847}{50000}=73.31694,                          \tag{44.2}
$$

$f_a''<0<f_b''$ throughout $J$. There is exactly one simple zero $x_*$ of $W_4$ on $[0.09,0.11]$, with $0.0999981<x_*<0.0999982$. The leading osculating rank first fails at order four, dropping from four to three. A distinct four-node evaluation matrix also has rank three somewhere in that interval.

*Proof and exact certificate.* Expansion gives (44.1). Theorem 43.2 excludes zeros outside the opposite-curvature interval, and at its endpoints

$$
N(2R_a)=\Delta R(4R_aT_a-6)<0,\qquad
N(2R_b)=\Delta R(4R_bT_b-6)<0.
$$

The quadratic formula gives the classification. In (44.2), $q_a=1/4$ and $q_b=1/2$, so all product coordinates are rational. The [exact replay](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/replay.py) uses 28 factors and rational interval arithmetic, with the infinite tail bounded as follows. For $D=1$,

$$
\sum_{n>N}\lambda_n\le\varepsilon
=\frac{2q^{2N+1}}{(1-q)^2(1-q^2)}.
$$

Writing $P=P_NT$, positivity gives $T\le e^{\varepsilon w}$ coefficientwise. For $0\le v\le W$, $\varepsilon W<1$, and $r=k+1$,

$$
(P-P_N)^{(r)}(v)\le
\frac{P_N^{(r)}(W)\varepsilon W+
\sum_{j=1}^r\binom rjP_N^{(r-j)}(W)\varepsilon^j}{1-\varepsilon W}.
$$

Since $Q^{(k)}(w)=\int_0^1u^kP^{(k+1)}(uw)\,du$, division by $k+1$ bounds the omitted derivative. The [recorded replay](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/replay-output.txt) certifies outward enclosures

$$
\begin{aligned}
N(0.09)&\in[-0.580095660,-0.580095659],\\
N(0.11)&\in[0.580661458,0.580661459],\\
N_x([0.09,0.11])&\subset[57.868854383,58.207005178],\\
L-2R_a&\in[-439.595525564,-438.957981802]\quad(x\in J),\\
L-2R_b&\in[56.666703036,57.417746230]\quad(x\in J),\\
A_{\rm low}&\in[16.048384528,16.048384529],\\
A_{\rm cvx}&\in[512.874907157,512.874907158].
\end{aligned}                                                    \tag{44.3}
$$

These are bounds for the infinite kernels. Root bracketing and the positive derivative prove simplicity and uniqueness. At $x_*$ the leading Wronskians of $1,x,f_a,f_b$ are $1,1,f_a''\ne0,0$, so the osculating rank is exactly three. Four sufficiently close distinct nodes near each endpoint have opposite evaluation determinant signs by the confluent limit. Connectedness of the ordered four-node domain gives a zero determinant between them; its first three rows have rank three by strict concavity.

For physical realization take two ports, three hidden vertices, $M=I_5$, $j=(1,-1)$, $\kappa=10^{-4}$, $\ell=1/2$, $D_0=1+1/25000$, $\tau=1$, and the original core interval $I=(0.085,0.115)$ about $\lambda_0=0.1$. Its radius $0.015$ is below the off-diagonal margin $0.02$. Thus $D=1$, all core conductivities, loops and leads are positive, and every graph has capacity $C_*=5D_0/2=2.5001$. Every probability law on three distinct nodes of $[0.09,0.11]$ lifts back to this graph: with $e_i=\sqrt{w_i}$, $X=\operatorname{diag}(x_i)$, $G=I+10^{-4}ee^\top$, take $T=G^{1/2}XG^{1/2}$. Its spectrum is contained in $[0.09,0.110011]\subset I$, and the half-lead rank-one transform returns the prescribed law. The frequency is the finite positive $s_A=\operatorname{acosh}(1+A)^2$. The physical dissipation is $10000+2c_0M_{1/x}(\mu)$, and equilibrium normalization multiplies by $2.5001$. $\square$

The Wronskian and four-node evaluation failures disprove a global Chebyshev premise at every shift. They do not construct a DC-recovering policy or prove a rank defect on a positive three-atom history component. The following results address that separate conditional question locally.

## 45. Every local three-atom prefix remains regular

**Theorem 45.1 (Regular prefixes and individual node submersions).** For (44.2), restrict the nodes to $J_0=(0.09,0.11)$. The physical map $(F_A,H_a,H_b)$ has rank three at every positive three-atom law. On every numerical history fiber each node $x_i$ is individually a submersion, including when a node equals $x_*$.

*Proof.* Freeze $C=F_A>0$ and reweight

$$
\nu=\frac{\mu}{C(x+A)},\qquad M_1(\nu)=1,\quad
m=M_x(\nu)=C^{-1}-A,\quad
H_a=C M_f(\nu),\quad H_b=C M_k(\nu),
\quad f=(x+A)\phi_a,\ k=(x+A)\phi_b.                      \tag{45.1}
$$

Conversely $\mu=C(x+A)\nu$ has mass one. Strict concavity makes evaluation of $1,x,f$ invertible at every distinct triple: its determinant is a nonzero Vandermonde times $f[x_1,x_2,x_3]$. Equivalently evaluation of $1,(x+A)^{-1},\phi_a$ has determinant $-\det E(1,x,f)/\prod_i(x_i+A)$. Mass-preserving weight variations therefore give rank two for $(F_A,H_a)$. At fixed $m$ and $b=M_f(\nu)$, the positive weights $b_i$ are analytic functions of the three nodes.

Let $I_k\in\operatorname{span}(1,x,f)$ interpolate $k$ at the nodes and set $H=k-I_k$, $W=M_k(\nu)$. Differentiating the three fixed moment constraints gives the pointwise identity

$$
\partial_iW=b_iH'(x_i).                                  \tag{45.2}
$$

Put $r=k''/f''$. Since $r'=W_4/(f'')^2$ has one simple zero and changes from negative to positive, every level of $r$ has at most two zeros counted with multiplicity; its minimum level has one double zero. Thus $H''=f''(r-\gamma)$ has at most two zeros counted with multiplicity. Repeated Rolle bounds $H$ by four. Its three interpolation zeros imply that $H'$ can vanish at at most one node. Equation (45.2) gives $dW\ne0$ and full physical prefix rank. On its two-dimensional level, $dx_i$ could vanish only if it were a multiple of $dW$, forcing the other two partial derivatives of $W$ to vanish. That is excluded. $\square$

## 46. A local obstruction to the two-atom boundary argument

**Proposition 46.1 (Open histories with no two-atom realization in the local closed interval).** For every sufficiently small $h>0$, a nonempty open set of physical three-reply histories generated by distinct positive atoms in $(x_*-h,x_*+h)$ has no representation by any mass-one law on at most two nodes even in $[x_*-h,x_*+h]$.

*Proof.* Write $c=k''(x_*)/f''(x_*)$ and subtract an affine function from $k-cf$ to obtain $K$ vanishing with its first derivative at $x_*$. Then $K''(x_*)=K'''(x_*)=0$ and

$$
W_4'(x_*)=f''(x_*)K''''(x_*)\ne0.
$$

For $t=(x-x_*)/h$ the invertible row normalizations

$$
F_h(t)=\frac{2[f(x_*+ht)-f(x_*)-htf'(x_*)]}{h^2f''(x_*)},
\qquad K_h(t)=\frac{24K(x_*+ht)}{h^4K''''(x_*)}
$$

converge uniformly to $t^2,t^4$ on $[-1,1]$. In the reweighted probability chart take $u=9/10$, endpoint weights

$$
b_h=\frac1{2[F_h(-u)+F_h(u)]},
\qquad \nu_h=b_h\delta_{-u}+(1-2b_h)\delta_0+b_h\delta_u.
$$

Its mean is exactly zero, its $F_h$ moment is $1/2$, and $b_h\to25/81$, so every weight is positive. Its $K_h$ moment tends to $81/200$. A mean-zero two-atom probability on $[-1,1]$ has nodes $-l,r$, variance $v=lr$, and fourth moment

$$
v(l^2+r^2-v)\le v(1-v+v^2),
$$

because $(1-l^2)(1-r^2)\ge0$. At $v=1/2$ the bound is $3/8<81/200$, with gap $3/100$. Compactness, including colliding nodes and zero weights, and uniform convergence of $F_h,K_h$ exclude matching two-atom laws for all sufficiently small $h$.

In physical $x$ coordinates $M_x(\nu_h)=x_*$; this is the reweighted mean. Undoing (45.1) by $\mu=(x+A)\nu_h/(x_*+A)$ preserves physical spectral mass one and fixes $F_A=(x_*+A)^{-1}$. Proposition 44.1 lifts it to the original positive graph with capacity and current unchanged. At each fixed small $h$, all at-most-two-atom histories on the closed interval form a compact set. Theorem 45.1 supplies an open physical reply image near the constructed history; shrink it to avoid that compact set. $\square$

Consequently no history-preserving positive path confined to that closed interval can reach a two-atom limit, whether by vanishing weight or node collision. Continuation outside the interval is not excluded. This is a local obstruction to that proof mechanism, not a recovery theorem.

## 47. Uniform analytic incidence for the fourth action

**Theorem 47.1 (Exceptional histories lie on countably many analytic curves).** Fix the prefix specifications (44.2) on $J_0$. More generally fix any actual two-heat/one-frequency design on a fixed physical node interval for which $f''$ and $k''$ are nowhere zero and $(k''/f'')'$ has exactly one simple zero. For every such fixed design there is a Borel null envelope of a countable union of one-dimensional analytic images in three-dimensional numerical history space with this property: outside it, every genuinely fresh admissible fourth action has joint intrinsic rank two with DC almost everywhere on each nonempty connected history component. The exceptional set is uniform over the fourth-action parameters for that fixed design.

*Proof.* The zero-count argument of Theorem 45.1 applies to this hypothesis. Write the interpolant as

$$
I_k(z)=\gamma(x)+\alpha(x)z+\beta(x)f(z),\qquad
\mathcal C(x)=(\gamma,\alpha,\beta).
$$

With $E_{ij}=(1,x_i,f(x_i))_j$, differentiation gives $d\mathcal C=E^{-1}\operatorname{diag}(H'(x_i))$. At most one diagonal entry vanishes. At such an index $i$, $H''(x_i)\ne0$, since a triple zero there and the other two interpolation zeros would contradict the four-zero bound. Here $e_i$ is in $\ker d\mathcal C$ and tangent to the history by (45.2); $d(H'(x_i))[e_i]=H''(x_i)\ne0$. Hence the singular locus has no relative interior in a history surface. Every open history patch meets a chart where $\mathcal C$ is an analytic local diffeomorphism. In that chart the history $(m,b,h)=(M_x,M_f,M_k)$ is the plane

$$
\gamma=h-m\alpha-b\beta.                                 \tag{47.1}
$$

For a permitted analytic one-parameter family $g_t$ of fresh reweighted observation rows put $r(z)=(z+A)/z$. Let $D(t,x)$ be the value/first-derivative determinant of the six functions $1,z,f,k,g_t,r$ at the three nodes. The unrestricted six-variable weight/node Jacobian is $\prod_i b_i$ times this determinant. The four prefix rows have rank four, so $D\ne0$ is exactly intrinsic rank two of the last observation and DC on the fixed mass/history fiber.

The actual fourth-order families are a new heat value at any finite $t>0$ distinct from the old ages, a value at any different positive frequency shift, or the next first derivative at the already sampled shift $A$, after triangular prefix conversion. These are jointly analytic on their genuine domains. More generally each fixed integer derivative-order family is analytic when its preceding orders have actually been acquired; integer orders give only countably many families. No unacquired prefix is silently granted. Repeats are handled separately below.

For every frozen fresh parameter the six rows are independent. Dividing by $z+A$ reduces this to $1,(z+A)^{-1}$, the two old heat rows, the fresh heat or rational row, and $1/z$; Lemma 35.2 removes rational principal parts and then separates distinct ages by their entire Taylor-coefficient asymptotics. Analytic independence implies a nonidentically-zero six-function Wronskian: choose linear combinations with distinct initial Taylor orders and use the falling-factorial Vandermonde. The confluent limit at three nearby distinct double nodes then gives $D(t,\cdot)\not\equiv0$ on the connected ordered-node domain, hence on every open coefficient chart. Write its analytic transform as $\Delta(t,\gamma,\alpha,\beta)$.

Suppose $D$ vanishes on an open piece of a history surface for some parameter. In a small product box choose three noncollinear rational pairs $(\alpha_i,\beta_i)$ within the plane patch's open projection, such that each vertical function $\Delta(t,\cdot,\alpha_i,\beta_i)$ is not identically zero. Such pairs form an open dense set: failure on an open pair set would force $\Delta(t,\cdot)\equiv0$ in a three-dimensional box. At the intersection heights $\gamma_i=h-m\alpha_i-b\beta_i$ let their finite positive zero multiplicities be $k_i$. Fix these three multiplicities. The equations

$$
\partial_\gamma^{k_i-1}\Delta(t,\gamma_i,\alpha_i,\beta_i)=0
\qquad(i=1,2,3)
$$

have nonzero diagonal Jacobian in the three heights. On that multiplicity stratum the analytic implicit function theorem gives locally $\gamma_i=G_i(t)$. Noncollinearity recovers $(m,b,h)$ linearly from the three heights, so exceptional histories locally lie on one analytic curve. There are countably many position charts, rational triples, multiplicity triples and graph neighborhoods, by second countability. Taking their union and then the countable union over genuine action families proves the asserted incidence bound. Compact exhaustion of the analytic images supplies a Borel null envelope. This is a uniform argument over the last action, not an uncountable union of fixed-action null sets.

Outside that envelope no action determinant vanishes on an open history patch. Its analytic zero set is intrinsically null on each connected surface, also after restriction to any open physical subchart. The passage to calibrated replies preserves dimension: with $C=(m+A)^{-1}$,

$$
(m,b,h)\longmapsto(C,Cb,Ch),\qquad \det D\Phi=-C^4\ne0,      \tag{47.2}
$$

followed by known invertible physical calibrations and a possible permutation. $\square$

## 48. The proved Borel policy class

**Theorem 48.1 (Both later prefix settings may use the first reply).** Let an independent private seed fix the first actual input, one heat value or one frequency value. Both remaining prefix settings may be arbitrary Borel functions solely of that seed and the first measured reply. Almost surely the completed prefix must consist of two distinct finite positive heat ages and one finite positive frequency value, in a physical design region satisfying Theorem 47.1 on a fixed node interval. The fourth action may be any actual admissible next scalar order, selected by a Borel function of the seed and all three measured replies, including a cached repeat. Under every absolutely continuous original physical-chart prior supported in this interval, every Borel estimate has probability zero of exact recovery of either physical DC dissipation. Conditional DC is atomless at almost every reached terminal transcript.

There is a nonempty open region of such literal physical designs about (44.2). No continuity of the policy or uniform distance from the region's boundary is required. The theorem does not allow the third setting to be updated after the second numerical reply.

*Proof.* First freeze a complete prefix design. Theorem 45.1 and its zero-count proof give a rank-three prefix, hence a numerical history density and intrinsic conditional densities on its two-dimensional fibers by coarea. Theorem 47.1 gives, outside one history-null set, intrinsic rank two of every fresh fourth reply with DC. Its joint conditional law has a planar density, so the graph of a Borel estimator has measure zero by Fubini. For a repeat, DC already has an absolutely continuous marginal on the good fiber, obtained using any hypothetical fresh fourth action. All statements about conditional laws concern almost every reached transcript.

For the stated adaptive prefix first fix the seed and condition on the first reply $u$. That first scalar is a submersion: each heat row has $\phi_t'<0$ by the positive product, and the frequency row is strictly decreasing. Coarea gives a density on its four-dimensional physical level for almost every $u$. Both remaining settings are now fixed. For this frozen full prefix $Y$, rank three gives

$$
\operatorname{rank}d(Y_2,Y_3)|_{\ker dY_1}=2.
$$

Thus the remaining pair of replies has a two-dimensional conditional density. The exceptional histories of this very frozen design lie on countably many analytic curves after (47.2). Their intersection with every plane $Y_1=u$ has zero two-dimensional measure, even when an entire curve is contained in that plane. Consequently the selected pair avoids them almost surely. Coarea again supplies intrinsic densities on the final two-dimensional fibers, where the fixed-design fourth-action argument applies. This conditions before freezing the settings; it does not differentiate a Borel selection or require an exceptional set uniform over all prefix designs. Joint continuity of the analytic kernels and derivatives, countable parameterized implicit charts and regular conditional kernels give measurable defect and success events. Independence of the seed and Tonelli then integrate the zero probabilities. Known invertible reply calibrations preserve the selected Borel rules and the physical targets in (42.1).

Finally (44.3) separates both curvatures from zero, bounds $N_x$ strictly positively and gives strict opposite endpoint signs on $[0.09,0.11]$. Normal convergence makes these conditions persist on a common open neighborhood of $(a,b,A)$. Since $A=D(\cosh\sqrt{\tau s}-1)$ is a local diffeomorphism for $s>0$, this is also an open neighborhood in literal positive ages and physical frequency. The relation $b=2a$ is not imposed on the neighborhood. $\square$

If the third setting uses the second reply, the intermediate slice is only one-dimensional and can meet an exceptional curve in positive length. The preceding incidence argument does not settle that fully adaptive case. It also does not determine the unrestricted $q=3$ exact mixed count or assert everywhere conditional rank, a theorem at null histories, noise stability or conclusions for singular priors.

## 49. Sources, independent approvals and reproducibility of this batch

This is an ordinary analytic continuation assembled by Codex from the supplied author notes and separate independent reviews. The complete original companions are copied byte-for-byte under [the three-atom research packet](../next-metric-half-lead-q3-four-orders-20261203/): the [physical model and independence proof](../next-metric-half-lead-q3-four-orders-20261203/proof.txt), the [two-heat prefix dependency](../next-metric-half-lead-q3-four-orders-20261203/two-heat-prefix-chebyshev.txt), and the following finite-shift proof/review pairs. The [finite-shift proof](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/proof.txt) and [audit](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/audit/review.txt) support §§43–44; the [regular-prefix note](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/mixed-curvature-regular-prefix.txt) and [review](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/regular-prefix-audit/review.txt) support §45; the [local boundary-obstruction note](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/mixed-curvature-no-local-two-atom-boundary.txt) and [review](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/boundary-obstruction-audit/review.txt) support §46. The [fixed-prefix incidence proof](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/mixed-curvature-fixed-prefix-adaptive-fourth.txt) and [review](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/fixed-prefix-adaptive-fourth-audit/review.txt), followed by the [first-reply adaptive extension](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/one-reply-adaptive-prefix.txt) and [review](../next-metric-half-lead-q3-four-orders-20261203/finite-shift/one-reply-audit/review.txt), support §§47–48. The latter review explicitly requires that the seed fix the first input and that both remaining settings use only the seed and first reply. Their approvals concern those source texts; they are not represented as fresh reviews of this editorial append. No new referee call or nested dispatch was made.

Run `python3.12 -B replay.py` in the attached `finite-shift` directory for the exact rational infinite-product certificate; it uses SymPy for exact symbolic identities and standard-library `Fraction` intervals. Its original successful output is retained unchanged. The independent finite-shift audit separately used 30 factors and direct rational derivative sums. Computation supports the stated exact example and bounds; it does not replace the analytic proofs of the universal age quantifiers, incidence or Borel conditioning. Later notes narrow the writing-time open boundaries in the earlier companions only within their explicit local hypotheses.

The predecessor is the complete volume through §41 at Theory commit `fe03c739cbb90927168e7d864f5fff2ae490c369`; this batch appends after its final anchor. The supplied finite-shift proof records main-source pin `8bbdd4b53fefec3cbb60924395c2c7a5e15e9e77`, the model companion records `104ced6408e43bb25088d8a7e7a77d17202adc35`, and both identify the original Theory source at `95fc408921f00f0c99808b1278640d66ac4bdb85`. These are attributed read pins, not invented formal-acceptance receipts. Original source references and writing-time statements remain in the unchanged companions. The inherited equilateral reduction remains attributed to Olaf Post as in §41. Lemma 43.1 uses G. Pólya and J. Schur, “Über zwei Arten von Faktorenfolgen in der Theorie der algebraischen Gleichungen,” *J. reine angew. Math.* 144 (1914), 89–113, together with classical Laguerre orthogonality and Hadamard factorization; its translated-product argument is supplied explicitly here and in the proof. These additional results are repo-derived ordinary proofs, with no exhaustive literature-priority claim.

The local interval restriction in §§44–48 is substantive. The finite cones in §43 cover every distinct positive age pair in their stated ranges; they do not classify every intervening shift. The actual mixed-curvature failure is a criterion failure, while the local conditional theorem follows from incidence. The fully adaptive third-setting problem remains open, as do the broader unsettled cases inherited from §41. Native ingestion records source claims without Lean/kernel verification, freezing, coverage or remote acceptance. [Requests #1185](https://github.com/the-omega-institute/trureturing-requests/issues/1185) retains its outstanding broader problem.

## 追加锚（本行以下为增补区）

## 50. Fixed-capacity scalar diffusion for the coalescent heat fibre

**定理 50.1 (Calibrated heat convergence with exact static differences).** Let $K$ be a connected finite positive network stiffness, $M=\operatorname{diag}(m_v)>0$ its fixed masses, and $J_B$ its marked vertex inclusion. Put $S=M^{-1/2}KM^{-1/2}$, $B=M^{-1/2}J_B$, $H(t)=B^\ast e^{-tS}B$, and suppose $0\le S\le\Lambda I$. For every $D\ge2\Lambda$ with $D>0$ there is a scalar Kirchhoff metric graph of total heat capacity $\sum_v m_v$ preserving the original edge conductances. Its physical collocated current-to-temperature impulse $H^D(t)$ has a known calibration $Z_D(t)$ depending only on $D$ and the port masses such that
$$
\sup_{t>0}\|H^D(t)-Z_D(t)-H(t)\|_{\rm op}
 \le \frac{2\Lambda\|M_B^{-1}\|_{\rm op}}{D}.
$$
Its centered static resolvent at the ports equals the original centered static resolvent plus $\mathbf 1\mathbf 1^\ast/(6D\sum_v m_v)$. All centered static differences in the fixed-mass fibre and all balanced dipole dissipations are preserved exactly.

*Proof.* Replace each original edge of conductance $c_e$ by a unit interval of conductivity $c_e$. Add a unit loop of conductivity $(D m_v-K_{vv})/2>0$ at vertex $v$. On every edge use density $2c_e/D$, with the loop conductivity in place of $c_e$ on loops. The total incident conductivity at $v$ is $D m_v$, counting each loop twice. The capacity is therefore exactly $\sum_v m_v$. The diffusion is $-(D/2)\partial_x^2$ on the open edges with continuity and conductivity-weighted Kirchhoff balance. The closed energy form on continuous edgewise $H^1$ functions defines the current load by the actual vertex trace.

For resolvent shift $\zeta>0$ put $z=\sqrt{2\zeta/D}$. The unit-edge two-end conormal matrix is $c_e z(\sinh z)^{-1}\left(\begin{smallmatrix}\cosh z&-1\\-1&\cosh z\end{smallmatrix}\right)$. Assembling it gives the vertex matrix
$$
\frac{z}{\sinh z}\bigl[K+D(\cosh z-1)M\bigr].
$$
Since $D(\cosh z-1)=\zeta+\zeta^2/(6D)+O(\zeta^3)$ and $\sinh z/z=1+\zeta/(3D)+O(\zeta^2)$, the original stationary pole $\mathbf 1\mathbf 1^\ast/(\zeta\sum_v m_v)$ yields the stated finite correction.

For $\lambda\in[0,\Lambda]$ let $\theta=\arccos(1-\lambda/D)$ and $\Phi_t^D(\lambda)=\sum_{k\in\mathbb Z}\exp[-Dt(\theta+2\pi k)^2/2]$. The periodized scalar resolvent identity
$$
\sum_{k\in\mathbb Z}\frac{1}{z^2+(\theta+2\pi k)^2}
=\frac{\sinh z}{2z(\cosh z-\cos\theta)}
$$
and Laplace transform uniqueness give the actual physical impulse $H^D(t)=B^\ast\Phi_t^D(S)B$. Take $Z_D(t)=(\Phi_t^D(0)-1)M_B^{-1}$. Set $a=Dt/2$ and $r=2(1-\cos\theta)$. The error of the $k=0$ term relative to $e^{-ar}$ is at most $(\theta^2-r)/(er)\le\theta^2/8$. For $k\ne0$, pair opposite $k$ and expand about $\theta=0$. Since $|(e^{-ay^2})''|\le3/y^2$ for $y\ne0$ and $|\theta|\le\pi/3$, the sum of the second derivative bounds is at most $9/25$. Hence the nonzero images differ from their values at zero by at most $9\theta^2/50$. Using $\theta^2\le\pi^2\lambda/(2D)$ proves the bound $2\lambda/D$ for the calibrated scalar error, then functional calculus proves the matrix estimate. [Detailed proof, §§2–5](../kirchhoff-coalescent-capacity-20261203/proof.txt) · [Post v2, equilateral Weyl formula](https://arxiv.org/abs/0712.1501v2)

**推论 50.2 (Fixed-before-seed noisy transfer).** For the positive coalescent moment fibre with fixed masses and $q$ varying spectral atoms, take the finite-network prior giving Bayes absolute-error floor $c_H>0$ for a balanced static dipole under at most $2q-2$ causal heat queries in $(0,H]$. For every bounded-error allowance $\delta>0$, there is a fixed-capacity scalar Kirchhoff family and a prior independent of the sampling seed that retain this floor. In the independent symmetric-matrix Gaussian experiment with variance $\delta^2$ per orthonormal coordinate, the lower bound is $c_H/2$ after increasing $D$. On any window $[t_\ast,H]$ with $t_\ast>0$ the same assertions hold with every observed port at a degree-one lead tip.

*Proof.* For every network $x$ fix its physical lift and the full error field $H_x(t)+Z_D(t)-H_x^D(t)$ before any seed is sampled. Choosing $D$ by Theorem 50.1 makes this field have norm at most $\delta$. The resulting reported curve is exactly the finite experiment plus a known common function. This gives an exact causal simulation and preserves the dipole target. For Gaussian noise, if the Frobenius error between the two means is uniformly $e_D$, the conditional divergence at each of at most $N=2q-2$ queries is at most $e_D^2/(2\delta^2)$. Chain rule and Pinsker give transcript total variation at most $\sqrt N e_D/(2\delta)$. Clipping to a compact target range of width $W$ bounds the absolute-risk change by $W\sqrt N e_D/(2\delta)$. The ideal noisy experiment inherits $c_H$ by simulation from exact finite queries. This proves the lower bound when $D$ is fixed large enough. For degree-one terminals, the short-lead resolvent estimate gives an additional uniform error $O(\ell)$ on $[t_\ast,H]$ at fixed $D$. Removing matching storage from the loops keeps total capacity fixed. The static dissipation adds only $\ell\sum_i f_i^2/(k m_i)$ for lead length $\ell$, conductivity $k m_i$ and balanced current $f$. Subtract this known common term. [Detailed proof, §§6–9](../kirchhoff-coalescent-capacity-20261203/proof.txt) · [Numerical replay](../kirchhoff-coalescent-capacity-20261203/replay.py)

**命题 50.3 (Point-trace obstacle to exact impulse realization).** For a compact finite scalar metric graph with positive finite piecewise smooth coefficients, ordinary continuous Kirchhoff conditions and no vertex mass atoms, the collocated vertex impulse at any nonisolated port diverges as $t\downarrow0$. It cannot agree with a finite-dimensional network impulse on any open positive-time interval.

*Proof.* In a mass-orthonormal spectral basis $(\phi_n)$ the diagonal impulse is $\sum_n e^{-t\lambda_n}|\phi_n(v)|^2$. The form-bounded vertex trace makes it finite and analytic for $t>0$. The mass of its spectral weights is infinite, because otherwise evaluation at $v$ would be bounded by the mass norm on finite spectral sums and hence on the form domain. A tent of height one supported on intervals of length $\epsilon$ adjacent to $v$ contradicts that bound. Monotone convergence proves divergence. Analyticity extends any open-interval equality to the positive half-line, while a finite-dimensional impulse has a finite limit at zero. In Theorem 50.1 the divergence has leading matrix $M_B^{-1}/\sqrt{2\pi Dt}$ by Gaussian periodization. [Detailed proof, §10](../kirchhoff-coalescent-capacity-20261203/proof.txt)

## 追加锚（本行以下为增补区）

## 51. Exact arbitrary-age sampling at the core ports

**定理 51.1 (Reflected heat determinants).** Let $K_a(y,x)$ be the Neumann heat kernel on $[0,\pi]$, with $h_a(x)=K_a(0,x)$ and $h_\infty(x)=1/\pi$. For $0<a_1<\cdots<a_n\le\infty$ and $0\le x_1<\cdots<x_n<\pi$, the determinant $\det[h_{a_i}(x_j)]$ is strictly positive. The same sign holds after ordering each repeated interior node as an evaluation column followed by a derivative column, when all multiplicities are at most two. A possible node at zero uses a single evaluation.

*Proof.* For simultaneous propagation at age $b>0$, the determinant of $K_b(y_i,x_j)$ on ordered positions is the Neumann product heat kernel killed on collisions. Antisymmetrizing the product kernel enforces Dirichlet conditions on collision faces and preserves Neumann conditions at the interval endpoints. Its initial condition in the chamber is the point mass at the ordered start. Uniqueness of the mixed heat problem and the strong maximum principle give strict positivity in the interior. Reflection across an endpoint Neumann face gives positivity also for a single endpoint start or endpoint evaluation. For the age determinant, propagate all rows for time $a_1$. Before propagation the first row is $\delta_0$ and the other rows have densities $h_{a_i-a_1}$, with the same stationary density for the virtual age infinity. Multilinearity and ordering the integration variables give
$$
\det[h_{a_i}(x_j)]
=\int_{0<y_2<\cdots<y_n<\pi}
\det[h_{a_i-a_1}(y_j)]_{i,j=2}^n
\det[K_{a_1}(y_i,x_j)]_{i,j=1}^n\,dy,
\qquad y_1=0.
$$
The integrand is strictly positive by induction. The single-row assertion follows from the heat kernel and uniform density.

For confluent columns, the selected collisions are on mutually orthogonal faces of the ordered chamber because the pairs are disjoint. In a neighborhood of the limiting tuple take an orthogonal product box touching exactly those faces, and the endpoint Neumann face if present. Impose Dirichlet conditions on the artificial faces. Split the chamber semigroup into two equal times and restrict the midpoint integral to a compact interior subbox. The first chamber kernel factor is strictly positive there. The second dominates the product-box heat kernel by the comparison principle on the artificial Dirichlet faces. Each collision coordinate contributes at least a positive constant times the inward distance by the one-dimensional parabolic Hopf lemma, uniformly for midpoints in a compact interior subinterval. The remaining factors, including a possible reflecting endpoint factor, have positive lower bounds. Thus the simultaneous kernel divided by the product of the colliding gaps has a strictly positive limit. This is the derivative determinant by subtracting the column preceding each colliding column and dividing by its gap. Divide the displayed integral by the same gaps and apply Fatou to the nonnegative integrand. The strict limit just proved and the strictly positive smaller age determinant establish the confluent assertion.

**定理 51.2 (Exact matrix recovery at arbitrary positive ages).** In the core of Theorem 50.1, fix $D$ and the port masses. Suppose after subtracting the known stationary residue and whitening the fixed positive centered mass on $p$ ports, the positive residues sum to $I_p$ and have rank sum at most $p+q-1$. Their support is contained in $(0,2D)$. Then any $2q-1$ distinct positive impulse ages determine the full centered law and its static response. This rank bound holds for the physical graph with $p+q$ vertices and $p$ ports.

*Proof.* Gaussian periodization gives $\Phi_t^D(\lambda)=\pi h_{1/(2Dt)}(\theta(\lambda))/\sqrt{2\pi Dt}$ for $\theta(\lambda)=\arccos(1-\lambda/D)$. The time reversal is only a fixed permutation of the rows. The mass constraint adds the row of the virtual Neumann age infinity. Since $\theta$ increases with positive derivative on $(0,2D)$, Theorem 51.1 gives nonvanishing evaluation and paired confluent determinants with their common ordered sign.

Let $A_\lambda,B_\lambda$ be two equal-data laws and $W$ the span of the ranges of the differences $D_\lambda=A_\lambda-B_\lambda$. Write $w=\dim W$. Common blocks on $W^\perp$ sum to the identity there. The common cross blocks vanish on the kernels of those blocks by positivity, so a simultaneous triangular congruence at each node removes the cross blocks without changing $D_\lambda$ on $W$. Therefore $\sum_\lambda\operatorname{rank}D_\lambda^+\le w+q-1$, from the rank budget and the common blocks of total rank at least $p-w$.

If $w>0$, interchange the laws if needed so the least differing node has a positive part. Select that node and other nodes with positive parts, for a total of $k$ nodes where $k$ is the smaller of $q$ and the number with positive parts. Use $2k$ tests for a determinant function with a simple zero at the least node and double zeros at the other selected nodes. The last column evaluates the tests at a variable node. At all unselected differing nodes the determinant has the same strict sign, since moving past any paired node contributes two transpositions. Choose the sign positive. The moment equation weighted by this determinant equates two positive operators from the positive and negative parts of $D_\lambda$. This operator on $W$ has rank at most $w-1$ when $k=q$, by dropping $q$ positive ranks. When $k<q$ all positive parts were dropped, so it is zero. A nonzero vector in its kernel inside $W$ is annihilated by both parts at every unselected node. At the selected nodes, the original moment equations and an invertible evaluation minor show that all $D_\lambda$ annihilate the same vector. This contradicts the definition of $W$. The whitened centered port vectors of a connected graph are independent since the stationary vector has a nonzero component outside the $p$ ports. The rank sum is bounded by the centered dimension $p+q-1$, giving the physical case.

**推论 51.3 (Exact deterministic causal ambiguity).** Fix a strictly positive coalescent rank-one chart of the core Kirchhoff family with $p\ge2$ marked ports, $q$ hidden vertices of positive mass and a prescribed nonzero balanced port dipole. Take any admissible ordered $q$-atom base with strictly positive weights. For any deterministic causal policy with at most $2q-2$ positive impulse ages, every neighborhood of the base contains another physical graph matching its entire full-port transcript and stop while changing the prescribed balanced static dipole. The base and alternatives can be arbitrarily close to a positive coalescence center. This gives the matching exact count on the chart.

*Proof.* Fix the actual base transcript, remove repeats and pad to $2q-2$ distinct ages. The scalar varying atom law of the full physical port matrix has the mass constraint and these heat moments. In coordinates alternating weights and rates, each derivative minor formed by deleting one rate column has the same nonzero sign by Theorem 51.1, since the rate columns are weighted derivative columns with positive weights. The implicit function theorem gives a level curve over the least rate $a$. Cofactor signs give positive derivatives of every rate in $a$, as the rate columns have the same parity.

Continue that implicit curve as $a$ decreases toward zero. All rates stay bounded by the initial largest rate and have limits at a left endpoint by monotonicity. If a merge or loss of weight left at most $q-1$ atoms, form a determinant test with double zeros at those positive limiting nodes and only a simple zero at zero if present. Theorem 51.1 gives strictly positive sign at every other allowed node after a common sign choice, since a simple zero at zero cannot be crossed by a positive node. The number of tests needed is at most $2q-1$. The limiting law integrates that test to zero while the base law integrates it strictly positively, contradicting equality of moments. Thus no merge or loss occurs. The weight limit is unique by the evaluation determinant. The heat functions extend real analytically across $\lambda=0$ because the periodized heat multiplier is even analytic in $\theta$ and $\theta^2$ is analytic in $\lambda$ there. At zero the implicit minor deleting the first rate derivative still has full rank, since zero appears only as a single evaluation. A premature positive endpoint would also have full rank and extend. Hence the level curve reaches zero with positive least weight and a simple pole in $\sum_j w_j/\lambda_j$. By analyticity this static coordinate is nonconstant in every neighborhood of the original base. For $q=1$ the single mass row leaves the rate free and the same pole argument applies.

For the chart realization let $g=Bf/\|Bf\|$ for the specified nonzero balanced dipole $f$. Its orthogonal complement among the ports and a $q-1$ dimensional mean-zero hidden subspace give the fixed decomposition used by the coalescent family. On the span of $g$ and the hidden subspace choose a $q$-frame with squared overlaps with $g$ equal to the atom weights. Its projection to the port space has rank one. Rates close to a positive center $a_0$ keep the mass-normalized stiffness close to $a_0(I-uu^\ast)$ for the stationary unit vector $u$, and hence all original complete-edge conductances remain strictly positive. The rank-one varying heat coefficient is the scalar moment above. The balanced static coefficient is $\|Bf\|^2\sum_j w_j/\lambda_j$, preserved by Theorem 50.1. Pick an arbitrarily close point of the level curve with different static coefficient. Each query is fixed by the preceding replies, so their exact match also gives the same final stop.

The lead formula used in §50.2 has the following normalization. With $M_B$ the diagonal mass matrix at the ports, $B=J_B M_B^{-1/2}$ and $\widehat R=M_B^{1/2}R M_B^{1/2}$, the normalized core response has $J_B^\ast,J_B$ outside the resolvent of $S$, because $B M_B^{1/2}=J_B$. In the contour estimate of the accompanying proof, the normalized loaded core block $T_\ell$ is uniformly bounded by coercivity and the core trace bound. Thus $P=I-dT_\ell=O(1+\sqrt{|\zeta|})$. This is enough for $P(\partial_\ell N)P-d'T_\ell^2=O(1+|\zeta|)$: a unit core load bounds the solution in the norm of the rotated form, and differentiation of loop coefficients perturbs that form by a uniformly bounded bilinear form in the same norm. The bound remains uniform as the leads shrink. The lead variant of §50.2 uses $0<t_\ast<H$. [Detailed core and lead calculations](../kirchhoff-coalescent-capacity-20261203/proof.txt)

## 追加锚（本行以下为增补区）

## 52. Static dissipation and terminal control on the same core graphs

**定理 52.1 (Exact terminal effort with a positive final gap).** In the scalar Kirchhoff lift of Theorem 50.1 fix a nonzero balanced port current $f$, a terminal time $T>0$ and a target scalar temperature $y\ne0$. Drive the physical graph by $f h(t)$ from zero initial state and read the same dipole temperature at time $T$. If $h$ vanishes on the last $\varepsilon$ of the time interval, the attained minimum of $\int_0^T |h(t)|^2\,dt$ is
$$
E_x(\varepsilon,T)=\frac{y^2}{\displaystyle\int_\varepsilon^T k_x(t)^2\,dt},
\qquad
k_x(t)=f^\ast H_x^D(t)f.
$$
Without a required positive final gap the infimum over well-defined controls is zero. Put $c=f^\ast M_B^{-1}f/\sqrt{2\pi D}$. For the matching pair of §51 with padded distinct ages $t_1<\cdots<t_{2q-2}$ and different static response, and for $0<T\le t_1$, one has
$$
\lim_{\varepsilon\downarrow0}\log^2(T/\varepsilon)
  [E_+(\varepsilon,T)-E_-(\varepsilon,T)]
=-\frac{y^2}{c^4}\int_0^T[k_+(t)^2-k_-(t)^2]\,dt\ne0.
$$
For $q=1$ the assertion holds for any $T>0$.

*Proof.* The positive gap bounds the heat propagation from the form-dual vertex load to its terminal point trace, so the terminal scalar is the pairing of $h(v)$ with $k_x(T-v)$ on $[0,T-\varepsilon]$. Cauchy–Schwarz and its equality case give the displayed minimum and a control attaining it. Gaussian periodization of Theorem 50.1 gives, at fixed $D$,
$$
k_x(t)= c t^{-1/2}+O(t^{-1/2}e^{-1/(2Dt)}).
$$
Hence the integral in the denominator is
$$
c^2\log(T/\varepsilon)+A_x(T)+o(1),
\qquad
A_x(T)=\int_0^T[k_x(t)^2-c^2/t]\,dt.
$$
The latter integral converges absolutely at zero. The attained costs tend to zero as the gap shrinks, which gives the infimum claim using controls with actual finite readout.

The scalar difference of the two exactly matching laws has at most $2q$ distinct nodes, zero total mass, and the padded $2q-2$ prescribed zeros. An additional distinct positive-time zero would identify the entire scalar law by Theorem 51.1 and its mass row. The difference of the dipole kernels therefore has strict constant sign before the first padded age. If there are no prescribed ages and $q=1$, it has strict constant sign throughout $t>0$. Each kernel is positive since it integrates positive heat weights against the nonzero spectral measure of the balanced load. Thus $A_+(T)-A_-(T)$ is the finite nonzero integral in the claim. Subtracting the two reciprocal costs gives the stated limit.

**推论 52.2 (Static dissipation equals twice the Gramian trace).** For the same balanced physical load on the core graph, the infinite-horizon controllability Gramian in the mass $L^2$ space is trace class and has trace $f^\ast R_{c,x}^D(0)f/2$. The static gap of the exact heat pair therefore also separates these Gramian traces.

*Proof.* Let $v_t=e^{-tA_x}C_B^\ast f$ for the form-dual load $C_B^\ast f$. For $t>0$ this vector is in the mass space and $\|v_t\|^2=k_x(2t)$ by the spectral theorem. Near zero this is $O(t^{-1/2})$. At infinity it decays exponentially because $f$ is balanced and the compact connected graph has a positive gap on the orthogonal complement of constants. Thus the integral of the positive rank-one operators $v_tv_t^\ast$ converges in trace norm. Its trace is $\int_0^\infty k_x(2t)\,dt=f^\ast R_{c,x}^D(0)f/2$ by the spectral expansion. The centered response on a balanced current is the exact original network dissipation by Theorem 50.1.

### Details of the chamber and lead estimates

At a tuple with disjoint adjacent collisions, choose orthonormal normal coordinates $d_j=(x_{i_j+1}-x_{i_j})/\sqrt2$. All noncolliding consecutive gaps are strictly positive, so some product box of side lengths $2b$ in the remaining directions and $(0,b)$ in the $d_j$ directions lies inside the chamber near the tuple. If $x_1=0$ is present, take its interval to be $(0,b)$ with a Neumann left endpoint. The other faces away from the tuple can be killed. For any interior start $\eta$ of the chamber, let $U$ be a compact interior box inside this product box with positive volume. The killed chamber kernel at time $t/2$ from $\eta$ to $z\in U$ has a strictly positive minimum. The assertion also holds for an isolated reflecting endpoint in the start. For the second half of the propagation, killing at the artificial box faces only decreases the kernel. The product-box kernel is the product of its interval kernels. The Dirichlet factor in each collision coordinate, divided by $d_j$, extends continuously to the face with a strictly positive value by the one-dimensional boundary derivative. All other factors are positive at the tuple. Continuity on $U$ gives a common positive lower bound for that product after division. The semigroup integral restricted to $U$ then dominates a positive constant times $\prod_j d_j$. The determinant divided by the actual gaps extends continuously by successive column differences. This proves the strict paired-confluent limit in §51.1 even at an additional reflecting endpoint.

For the rank calculation in §51.2, the common blocks of the two residues on $W^\perp$ are $C_\lambda\ge0$, and their common cross block is $X_\lambda$. Positivity gives $X_\lambda C_\lambda^+C_\lambda=X_\lambda$. Applying the same block upper triangular congruence with upper-right block $-X_\lambda C_\lambda^+$ to both residues makes their cross blocks zero and leaves $D_\lambda|_W$ unchanged. The positive inertia of their difference on $W$ is bounded by the rank of the first remaining block there. For the common positive moment operator formed with the selector, a vector in its kernel has zero quadratic form in every positively weighted summand. Positivity then makes it lie in the kernels of both residue parts at all unselected nodes. For the $k$ selected nodes, pick exactly $k$ of the original tests. Their evaluation matrix is invertible by the distinct-column case of Theorem 51.1. Applying these equations to the same vector makes the remaining $k$ differences kill it as well.

For the lead contour in §50, use the norm $[a_{x,\ell}(v,v)+|\zeta|b_{x,\ell}(v,v)]^{1/2}$, where $a,b$ are energy and mass forms, on the core or the core with unloaded leads. On the fixed core the diffusion and density coefficients have uniform positive lower bounds for $0\le\ell\le\ell_0$, and the edge lengths are fixed. The one-dimensional trace inequality at each original port therefore bounds the core trace by a constant times this norm for $|\zeta|\ge1$. The rotated complex form is coercive by the factor $\cos(\vartheta/2)$. A unit core load gives a solution uniformly bounded in the form norm and hence a uniformly bounded core response, with or without its passive leads. To bound $\partial_\ell N$, the loop derivatives are scalar multiples of the fixed mass weights, with uniformly bounded ratios to the current loop coefficients. Thus the derivative of the core form, including the $\zeta$ term, has bounded bilinear norm in this same form norm. Inverse differentiation pairs this derivative with the core load solutions and gives $\|\partial_\ell N\|=O(1)$. Now $P=I-dT_\ell=O(1+\sqrt{|\zeta|})$ and $d'=O(|\zeta|)$. Consequently the differentiated lead resolvent is $O(1+|\zeta|)$ all along the contour, with constants independent of the shrinking lead lengths. This supplies the uniform estimate used in the integral of the accompanying proof.

## 追加锚（本行以下为增补区）

## 53. Exact private-seed recovery on the physical core chart

**定理 53.1 (A fixed continuous prior gives zero exact success).** Fix $D$ and a positive coalescent rank-one core chart as in Theorem 51.3, with $p\ge2$ marked ports, $q$ hidden vertices and a prescribed nonzero balanced dipole. Give the unknown chart point any absolutely continuous probability law and choose the sampling seed independently. For every Borel causal procedure with at most $2q-2$ exact full port heat queries at arbitrary positive ages, the conditional law of the true static dipole dissipation is absolutely continuous at almost every final transcript and seed. In particular every Borel estimate has probability zero of exact recovery. Repeats and early stopping are allowed.

*Proof.* At $j$ distinct frozen ages, include the mass row in the scalar moment map. In the unconstrained weights and rates use $\lfloor(j+1)/2\rfloor$ value-and-derivative pairs, together with one additional evaluation column when $j+1$ is odd. There are enough atom nodes since $j+1\le2q-1$. Their minor is nonzero by Theorem 51.1, with the rate columns multiplied by strictly positive weights. Thus the moment map has rank $j+1$ before imposing mass one and rank $j$ on the physical chart. The full matrices encode exactly these scalar replies by the fixed nonzero rank-one varying component of the port heat.

Condition on the seed and then on the actual numerical history. A fresh chosen age is fixed in this conditional experiment. At that age the differential restricted to the kernel of the preceding moments is nonzero by the rank increase. Starting with the assumed chart density, apply coarea to each fresh reply to obtain an intrinsic density on its smooth conditional level at almost every reached history. Repeats and stops add only data determined by the existing history. This induction can be carried out in countably many implicit-coordinate charts on the product of the physical parameters and the frozen times. In each chart a nonzero minor gives coordinates with the moments first and the remaining variables on the level. The moment functions and their coordinate inverses are continuous in the frozen times locally. Partition the chart domains into disjoint Borel pieces to avoid double counting. On each piece, changing variables to the fresh reply and the remaining coordinates gives a joint density with the ordinary chart Jacobian. Dividing by its marginal density at reached reply values and summing the chart contributions gives a measurable regular conditional kernel. Evaluating these charts at the chosen Borel times preserves measurability. No regularity of the policy beyond measurability is needed.

On each component of each final analytic level the static target is locally nonconstant. Indeed at any point pad its frozen ages to $2q-2$ distinct values, and apply the local varying-DC curve of Theorem 51.3 at that same point. A locally nonconstant real-analytic function has a critical set of measure zero in each connected analytic coordinate patch, by taking a nonzero analytic coordinate derivative. Coarea for the static target on the level therefore gives an absolutely continuous pushforward of the intrinsic conditional density. For $q=1$ there are no queries and the one-rate target is strictly monotone. In all cases the candidate estimate is fixed given the seed and final history. It matches the continuously distributed conditional target with probability zero. Integrating the conditional probabilities gives the claim. The upper count $2q-1$ from Theorem 51.2 still applies at every fixed distinct schedule. [Earlier early-time heat and frequency result with leads](METRIC_GRAPH_CAUSAL_HEAT_HORIZONS.md)

## 追加锚（本行以下为增补区）

## 54. A fixed-coefficient risk floor when positive ages cluster

**定理 54.1 (Joint age and spectral confluence).** In Theorem 51.1 replace each finite age with a block of age derivatives of orders from zero through one less than its multiplicity. Keep the distinct finite age groups in increasing order and the optional single stationary row at infinity. Allow the same paired position confluences and optional simple endpoint at zero as in that theorem. The determinant is strictly positive.

*Proof.* For the simultaneous chamber kernel, suppose the first $k$ start positions tend to the reflecting endpoint zero. Its determinant is even analytic in each start position there and alternating in their squares. Dividing by $\prod_{i<j\le k}(y_j^2-y_i^2)$ therefore has a continuous derivative-determinant limit. To show its strict sign, restrict the start of the propagation to a product subdomain. On the first $k$ coordinates take the ordered subchamber of $[0,b]$ with the original reflecting condition at zero and an artificial Dirichlet endpoint at $b$. Use disjoint small intervals about any remaining start positions.

In the $k$-particle subchamber the antisymmetric products of the Neumann–Dirichlet functions $\cos((n+1/2)\pi y/b)$ form a spectral basis. The ground determinant uses $n=0,\ldots,k-1$. In every determinant factor $\cos(\pi y/(2b))$ out of each column and write the other factor as a polynomial $P_n(v)$ of degree $n$ with $v=\cos(\pi y/b)$. The cosine recurrence gives the polynomial and the sine quotient gives $\|P_n\|_{\infty,[-1,1]}\le2n+1$. The Markov polynomial inequality bounds any fixed derivative order $j$ by $(2n+1)\max(1,n)^{2j}$. Dividing the polynomial determinant by the Vandermonde in the $v$ coordinates gives the determinant of successive divided differences, bounded by a fixed polynomial in its mode indices. For the ground determinant that quotient is a nonzero constant. The Vandermonde and cosine factors therefore cancel in the ratio of any normalized eigenfunction to the positive ground state. All remaining ratio bounds are polynomial in the indices, independent of $b$.

For each fixed propagation time, choose $b$ small enough that the sum over excited indices of squared ratio bounds times the exponentials of their gaps is less than $1/2$. All gaps scale as $b^{-2}$ and grow quadratically in the indices. The product-subdomain kernel is then bounded below by half its ground term. As the starting positions tend to zero, the ground term divided by the Vandermonde in their squares has a strictly positive limit since $\cos(\pi y/b)$ has nonzero derivative as a function of $y^2$ at zero. For the terminal coordinates use the product box from §51.1, which provides the product of any disjoint paired gaps. Split the full propagation into thirds and integrate over compact interior subboxes of the two intermediate positions. On the first and last thirds the full kernel dominates these killed subdomain kernels. The middle kernel has a strictly positive minimum on the two intermediate subboxes. This proves the simultaneous determinant is strictly positive after both confluent divisions. The start divided difference columns at zero are the even derivatives of orders $0,2,\ldots,2(k-1)$ times positive factorial factors.

For the age determinant, let $a$ be the least age with multiplicity $k$. The heat equation gives $\partial_a^j h_a(x)=\partial_y^{2j} K_a(0,x)$. Keep these $k$ rows fixed and propagate all later rows by $a$, using their derivative densities at the shifted ages before propagation. The stationary row is fixed by the same propagation. Ordered multilinearity gives the integral of the smaller joint age determinant at the remaining distinct integration positions times the simultaneous kernel determinant with the $k$ initial even derivatives and the terminal columns. Each factor is positive by induction and the preceding comparison. All derivative signs are fixed by increasing orders in each block. This proves the joint confluence.

**推论 54.2 (Positive adaptive Bayes error at fixed $D$).** Fix a compact positive-time window $[t_\ast,T]$ with $0<t_\ast<T$ on the positive rank-one core chart of §53. There is an absolutely continuous physical prior chosen before the policy and its private seed, and a positive lower bound on the expected absolute error in balanced static dissipation for every measurable causal procedure with at most $2q-2$ heat queries in that window. Both the chart and the scalar diffusion parameter $D$ are fixed. The bound holds for exact data and for independent additive noise.

*Proof.* Transform each heat age $t$ to $a=1/(2Dt)$ and divide the scalar data by their known positive row factors in the identity of §51.2. In chronological order replace each fresh reply by the Newton divided difference at the ages seen so far. This is invertible given the previous replies and the fresh age. The test functions extend continuously with their rate derivatives to all multisets of ages in the compact transformed interval by the divided-difference integral formula. At a multiset their span is the Hermite span of the age derivatives, so Theorem 54.1 applies. The mass row is still the stationary age infinity. In particular the minor excluding the least rate derivative is uniformly invertible on each fixed base over all final age multisets. To obtain the cofactor of any rate variable, keep all age rows and delete only that rate derivative column. Its value column remains present, and all other spectral nodes have value-and-derivative pairs. Theorem 54.1 therefore gives common nonzero signs for these cofactors before the alternating column signs, and all rate columns have the same parity. For a selector requiring fewer tests, take the mass row and a chronological prefix of Newton heat rows. That prefix spans consecutive derivatives starting at zero at each member of its own age multiset. The selector can therefore use the ordinary confluent determinant with double interior zeros and at most a simple zero at zero. These two facts justify the continuation of §51.3 to a positive-weight pole at rate zero for every limiting schedule. Hence the static target is nonconstant in each final normalized fibre near any physical base.

Use coordinates $(s,z)$ near one strictly positive chart point, with $s$ the least rate. By compactness of the final age cube choose a small coordinate cube $B$ of radius $b$ on which the square derivative block in $z$ stays uniformly close to its value at the center and uniformly invertible. For fixed $s$ the normalized moment map is injective in $z$ there, by comparison with that invertible linear map. Thus a uniform contraction argument gives a segment of each frozen fibre meeting the concentric half-sized cube, parameterized by $s+h$ for $|h|\le\delta$ for some $\delta>0$. Its points $X(h)$ depend continuously on the age list, the hit point in the closed half-sized cube and $h$. The quantity
$$
\omega=\min \int_{-\delta}^{\delta}\!\int_{-\delta}^{\delta}|Q(X(h))-Q(X(k))|\,dh\,dk
$$
is strictly positive, where the minimum is over the compact age cube and closed half-sized cube and $Q$ is the physical static target. This follows from the analytic nonconstancy on each segment.

Give $B$ its uniform prior. Let $a_-,a_+$ be positive lower and upper bounds for the absolute derivative determinant in $z$. On a frozen final fibre the conditional density in the least rate is proportional to the inverse determinant, by the sequential coarea in §53. The coordinate change from the normalized replies and least rate to the chart has that reciprocal Jacobian. Conditioning at each step before selecting the fresh age gives the same product of reciprocal conditional Jacobians as the full frozen coordinate change. No derivative of the policy enters. The denominator is at most $2b/a_-$ and the density on the displayed segment is at least $a_-/(2ba_+)$. Applying the triangle inequality to the double integral gives expected absolute loss at least $a_-\omega/(8ba_+\delta)$ in any such conditional fibre. The inner cube has prior probability $2^{-(2q-1)}$. Averaging the conditional bound times the conditional probability of this cube gives a positive policy-independent lower bound. Repeats add no information and one can pad early stops to $2q-2$ distinct ages from a fixed countable dense list in the window. For $q=1$ the one-rate target already has positive absolute-error risk with no data. Adding independent noise is simulated using the independent random seed of an exact-query policy, so the exact lower bound continues to hold. [Finite-network prior and scalar transfer, §§1 and 9](../kirchhoff-coalescent-capacity-20261203/proof.txt)

## 追加锚（本行以下为增补区）

## 55. Physical ages approaching zero at fixed coefficients

**定理 55.1 (Uniform risk on a whole bounded positive-time window).** For the fixed-$D$ positive rank-one core chart of §53 and any finite $H>0$, there is a single absolutely continuous physical prior giving a positive expected absolute-error floor for balanced static dissipation under every Borel causal policy with at most $2q-2$ heat queries in $(0,H]$. The prior is independent of the policy and its private seed. This also holds with independent additive observation noise.

*Proof.* The new degeneration relative to §54 is physical time tending to zero. Put $z=\exp[-1/(2Dt)]$. After dividing by the known heat row factor and subtracting the fixed mass component, the scalar tests are proportional to
$$
g_z(\lambda)=\sum_{n\ge1} z^{n^2}\,T_n(1-\lambda/D),
$$
where $T_n$ is the Chebyshev polynomial. For $k$ distinct positive values $z_i$ tending to zero, normalize the $k$ tests with the inverse of $M_{ij}=z_i^{j^2}$, $1\le i,j\le k$. The generalized Vandermonde determinant is nonzero. Their first $k$ polynomial coefficients then form the identity matrix.

For $n>k$ the coefficient in row $j$ is a Cramer ratio replacing exponent $j^2$ by $n^2$. Sort the columns in its numerator. Factor $\prod_i z_i$ and the ordinary Vandermonde from both determinants. The remaining factors are Schur polynomials of partitions $\mu\supseteq\lambda_0$ with $|\mu|-|\lambda_0|=n^2-j^2$, by the alternant formula. Here $\lambda_0$ is a partition and the spectral argument of $g_z$ remains $\lambda$. In the semistandard tableau formula, restrict every tableau of shape $\mu$ to $\lambda_0$. If $m=n^2-j^2$, there are at most $k^m$ extensions of any restricted tableau and its added boxes each contribute at most $z_{\max}$. Thus the absolute Cramer coefficient is at most $(kz_{\max})^m$. This estimate is independent of all spacings between the $z_i$. Chebyshev polynomials and their first two derivative suprema on $[0,2D]$ grow at most polynomially in $n$, so the normalized rows converge with those derivatives to $T_1,\ldots,T_k$. At a cluster of positive limiting $z$ use Newton divided differences in the transformed Neumann age, which give consecutive age derivatives. The mass row stays separate throughout. [Alternant identity in the formal library](https://github.com/the-omega-institute/trureturing/blob/0697ffb173c49c6913e4ef737ae8d36384513c15/D5/S3/Zeros/GRH/Lib/General/Analysis/OstrowskiTaussky.lean)

The limiting mixed system consists of finite positive age groups with consecutive derivatives, followed by $\cos(k\theta),\ldots,\cos\theta,1$, with $\theta=\arccos(1-\lambda/D)$. Its evaluation determinants have the same positive sign as in Theorem 54.1, for every spectral list with arbitrary multiplicities one or two at strictly positive nodes and at most one value at zero. At zero only the value column is used. In the fibre argument a zero rate appears only in an endpoint selector or in the Jacobian with its own derivative column removed. Indeed the pure cosine determinant is Vandermonde in $\cos\theta$. Decreasing degree order cancels the sign from increasing $\theta$. Confluent position columns give the same sign by differentiation at positive positions. For the mixed case use induction on the number of finite age groups. Fix the smallest age $a$ of multiplicity $r$. Its first $r$ rows are $\partial_y^{2j}K_a(0,x)$, $0\le j<r$. Each later row is the propagation by $K_a$ of a new row function. For a finite age $b>a$ use its derivative row at $b-a$. For a cosine row of degree $n$ use $e^{n^2a}\cos(ny)$, since heat propagation for $a$ multiplies this cosine mode by $e^{-n^2a}$. Multilinearity and antisymmetry give the integral over $0<y_{r+1}<\cdots<y_m<\pi$ of the product of two determinants. The first is the remaining shifted age and cosine rows evaluated at the ordered $y_j$, with strictly positive factors $e^{n^2a}$ on the cosines. It is positive by induction, starting with the pure cosine determinant. The second is the simultaneous kernel to the desired spectral columns with $r$ even derivative rows at zero and the remaining rows at the $y_j$. The ground-state comparison of Theorem 54.1 makes it strictly positive, also for the allowed paired interior columns and single endpoint value. This proves the mixed sign. The same formula without an integral covers a single finite age group with no cosine rows. To select fewer tests, retain the mass row and an initial set of consecutive positive cosine degrees, adding consecutive finite age prefixes once the cosine block is exhausted. Their selector determinants therefore have the same sign. For rate cofactors, keep all age rows and remove only one spectral derivative column at a positive node with its value column retained. These selections give the continuation of Theorem 51.3 to a positive-weight pole at rate zero for every limiting system.

To compare the actual schedules and their limits on one coordinate box, fix a base point $(s_0,y_0)$ with least rate coordinate $s_0$. For a frozen list of distinct ages let $F$ be its raw scalar moment map and set
$$
\overline F(\vartheta)
=(\partial_yF(s_0,y_0))^{-1}\,[F(\vartheta)-F(s_0,y_0)].
$$
This is invariant under any invertible linear change of the heat tests and the addition of known mass constants. In every sequence of schedules one can first pass to convergent $z$ lists, then use the convergent bases just constructed on their zero and finite clusters. Their limiting $y$-block minor is invertible by the mixed determinant. All cluster bases converge in $C^2$ on the fixed spectral compact interval, so the normalized maps have compact closure in $C^2$ on a fixed physical coordinate box. This follows by extracting a basis for each sequence of schedules and then inverting its convergent base minor, whose limit is nonsingular. The limiting maps are analytic and have local static nonconstancy by the pole argument. For every normalized map the $y$ derivative is the identity at the base. Uniform second-derivative bounds then give one small cube on which that derivative differs from the identity by at most $1/2$, independently of the schedule. The least-rate derivatives and the two bounds on the absolute $y$ determinant are uniform there. The contraction and oscillation construction of Theorem 54.2 applies to this compact family, with a common segment length and a strictly positive minimum oscillation since the limiting maps also have local nonconstancy.

One may use the original heat replies during the experiment. On the final frozen fibre the change to $\overline F$ multiplies the coarea Jacobian by a constant depending only on that frozen design, which cancels in the conditional density. The coarea induction for raw replies is that of §53. The uniform conditional bound from §54.2 applies on every fibre meeting the concentric half-sized prior cube. Averaging its product with the conditional probability of that cube gives the same positive Bayes bound from a fixed physical prior. Early stopping can be padded using distinct ages in $(0,H]$ and repeated replies add no information. Independent noise can be simulated by an exact-query procedure using extra private randomness.

## 追加锚（本行以下为增补区）

## 56. Two heat queries at unrestricted positive ages on one fixed Kirchhoff chart

**定理 56.1 (Policy-uniform positive Bayes absolute-risk floor, $q=2$).** In the positive rank-one Kirchhoff core chart of §§51–53, take two varying atoms and the original prescribed nonzero balanced port dipole $f$. There exist one sufficiently large finite $D$, one compact three-dimensional chart cube $B$ strictly inside the positive coefficient region, its uniform chart prior $\pi$, and a constant $c_B>0$, such that
$$
\inf_{\mathcal P,\,\widehat Q}
\mathbb E_{\vartheta\sim\pi,\,U}
 \bigl|\widehat Q(\mathcal T_{\mathcal P},U)-Q_\vartheta\bigr|
\ge c_B>0. \tag{56.1}
$$
Here $U$ is independent private randomness; $\mathcal P$ ranges over all Borel causal procedures making at most two full physical heat-matrix queries, each at an arbitrary finite positive age; and $\widehat Q$ is any Borel estimator. Each age and the stopping decision may depend on $U$ and all earlier measured replies. There is no common upper age bound, lower positive age bound, minimum spacing, or bound on age ratios. The same $D,B,\pi,c_B$ work for every such policy. Geometry, masses and total heat capacity are common, and all conductivities and heat-capacity densities have uniform positive lower and finite upper bounds on $B$. The prior is absolutely continuous in the physical chart coordinates, not a full-dimensional prior on independently variable edge coefficients.

The target $Q_\vartheta$ is the actual centered static dissipation of $f$. The data in (56.1) are exact physical impulses. The bound also holds for independent additive observation noise whose law is independent of the unknown coefficients and which an exact-query procedure can generate using additional independent randomness. Known common additive references may be subtracted, or retained as known terms, without changing the assertion. No unknown additive field or noise-dependent transport coefficients are introduced.

The ports here are the original accessible **core vertices**, possibly of higher degree. This theorem does not assert the same unrestricted-age result for degree-one lead tips, smooth Euclidean domains, terminal-control effort, or $q>2$.

*Proof.* We retain the fixed-coefficient physical construction and identify the additional infinite-age boundary explicitly.

**Physical experiment and target.** Write $\vartheta=(s,w,r)$, with $0<s<r<D$ and $0<w<1$. Choose a base point with distinct rates close to a positive coalescence center in the original complete-network chart, and a preliminary compact box with fixed positive gaps from these boundaries. Exact collision $s=r$ is excluded. The smooth chart realizes the law $w\delta_s+(1-w)\delta_r$ on the same labelled vertices. With $K_\vartheta$ its stiffness and $M=\operatorname{diag}(m_v)$ fixed, replace each edge by a unit interval of conductivity $c_e(\vartheta)$, add the unit loop of conductivity
$$
\ell_v(\vartheta)=\frac{Dm_v-(K_\vartheta)_{vv}}2>0,
$$
and put density $2c_e/D$ on an edge, with $\ell_v$ in place of $c_e$ on a loop. Fix $D$ sufficiently large once and for all. The operator on open intervals is $-(D/2)\partial_x^2$, with continuity and conductivity-weighted Kirchhoff balance. These graphs have common metric geometry and capacity $M_{\rm tot}=\sum_v m_v$. Compactness inside the positive chart gives the claimed coefficient bounds.

The actual collocated vertex-current-to-vertex-temperature impulse is
$$
H_\vartheta^D(t)=B_{\rm port}^{\ast}\Phi_t^D(S_\vartheta)B_{\rm port}
 =H_{\rm fixed}^D(t)+C f_\vartheta(t),
\qquad
f_\vartheta(t)=w\Phi_t^D(s)+(1-w)\Phi_t^D(r), \tag{56.2}
$$
where $S_\vartheta=M^{-1/2}K_\vartheta M^{-1/2}$, $B_{\rm port}=M^{-1/2}J_B$, and $C$ is a fixed nonzero positive-semidefinite rank-one matrix. In particular, full exact matrix data are equivalent to the scalar replies $f_\vartheta(t)$ after known subtraction. The multiplier is the full image sum
$$
\Phi_t^D(\lambda)=\sum_{k\in\mathbb Z}
 \exp\!\left[-\frac{Dt}{2}(\theta(\lambda)+2\pi k)^2\right],
\qquad \theta(\lambda)=\arccos(1-\lambda/D).
$$
No image modes are discarded and this is not the finite-network exponential impulse. The centered static correction from §50 is $\mathbf1\mathbf1^\ast/(6DM_{\rm tot})$. Since $f$ is balanced, it vanishes in the quadratic form, giving exactly
$$
Q_\vartheta=f^\ast R_{c,\vartheta}^D(0)f
 =Q_{\rm fixed}+\kappa_f\left(\frac ws+\frac{1-w}{r}\right),
\qquad \kappa_f>0. \tag{56.3}
$$
Thus the proof concerns the original static dipole, not a spectral surrogate.

**Why the old linear pivot does not suffice.** Put $\alpha(\lambda)=D\theta(\lambda)^2/2$. For the replies at $t,2t$ let $F_t=(f_\vartheta(t),f_\vartheta(2t))$ and $A_t=\partial_{(w,r)}F_t(\vartheta_0)$. Set $a=\alpha(s_0)<b=\alpha(r_0)$. The image expansion gives
$$
\det A_t\sim(1-w_0)\alpha'(r_0)t\,e^{-(2a+b)t}>0.
$$
Nevertheless, for the canonical normalization $\overline F_t=A_t^{-1}(F_t-F_t(\vartheta_0))$, every sufficiently small fixed $\varepsilon>0$ gives
$$
[\partial_w\overline F_t(s_0-\varepsilon,w_0,r_0)]_1
 \sim e^{2[\alpha(s_0)-\alpha(s_0-\varepsilon)]t}\longrightarrow\infty. \tag{56.4}
$$
Indeed the numerator in Cramer's rule has leading exponential $e^{-(2\alpha(s_0-\varepsilon)+b)t}$. Even at the base,
$$
[\partial_s\overline F_t(\vartheta_0)]_2
\sim-\frac{w_0\alpha'(s_0)}{(1-w_0)\alpha'(r_0)}e^{(b-a)t}.
$$
There is no bounded $C^1$ family on a fixed neighborhood under this normalization. An invertible linear recombination $L_t$ cannot repair it, since $(L_tA_t)^{-1}L_t(F_t-F_t(\vartheta_0))=\overline F_t$. This obstructs extending §55 unchanged; it does not refute (56.1).

**Two late ages: logarithmic slope and intercept.** On the preliminary box, $\alpha'>0$ and $\alpha(r)-\alpha(s)$ has a positive lower bound. Factoring the principal slow image yields
$$
\log f_\vartheta(t)=\log w-t\alpha(s)+e_t(\vartheta),
\qquad
\|e_t\|_{C^2}+\|\partial_t e_t\|_{C^2}\le Ce^{-ct} \tag{56.5}
$$
for all sufficiently large $t$. Every other image has a uniform positive exponent gap; the gaps grow quadratically in the image index. Normal convergence permits two chart derivatives and one time derivative. Their polynomial factors are absorbed by reducing $c>0$.

For any ordered distinct ages $t_1<t_2$, define
$$
A=\frac{\log f_\vartheta(t_1)-\log f_\vartheta(t_2)}{t_2-t_1},
\qquad B=\log f_\vartheta(t_1)+t_1A.
$$
The fundamental theorem of calculus applied also after each chart derivative gives
$$
\|A-\alpha(s)\|_{C^2}\le Ce^{-ct_1},\qquad
\|B-\log w\|_{C^2}\le C(1+t_1)e^{-ct_1}. \tag{56.6}
$$
These bounds are uniform over **every** $t_2>t_1$, including arbitrarily close pairs and unbounded spacings or ratios. Use pivot $(s,w)$, with $r$ free. The limiting pivot matrix is $\operatorname{diag}(\alpha'(s),1/w)$, uniformly invertible. Along its fibres,
$$
\frac{dQ}{dr}=-\kappa_f\frac{1-w}{r^2},
$$
whose absolute value is uniformly positive. Consequently, for all $t_1\ge H_0$ with a sufficiently large finite $H_0$, the normalized maps have uniform pivot inverses and a uniform nonzero target derivative along their fibres.

**One bounded age and one late age.** For $0<t_1\le H_0$, use Gaussian periodization, remove the known mass constant and positive scalar row factor, and divide the remaining early row by $z=e^{-1/(2Dt_1)}$. Its test is
$$
h_z(\lambda)=\sum_{n\ge1}z^{n^2-1}T_n(1-\lambda/D),
\qquad h_0(\lambda)=1-\lambda/D.
$$
This is an invertible affine change of the early scalar reply at each positive age. The early family extends continuously in $C^2$ to $t_1=0$, with $h_z-h_0=O(z^3)$. Gaussian decay dominates the spectral derivatives of the Chebyshev polynomials. Each test is analytic in $\lambda$ on a neighborhood of the spectral interval, bounded at $\lambda=0$, and strictly decreasing: for positive ages this follows from §51.1 with the stationary row, and at zero from slope $-1/D$. No analyticity in physical time at zero is asserted.

Normalize the late reply by $-\log f_\vartheta(t_2)/t_2$. Its $C^2$ limit is $\alpha(s)$, with error $O(1/t_2)$ by (56.5). The limiting pair is
$$
(\alpha(s),m_t),\qquad m_t=w h_t(s)+(1-w)h_t(r),\quad 0\le t\le H_0.
$$
Its $(s,w)$ pivot determinant is $\alpha'(s)[h_t(s)-h_t(r)]$, uniformly positive. On a frozen fibre, $s$ and $N=h_t(s)-m_t>0$ are fixed, and
$$
\frac{Q-Q_{\rm fixed}}{\kappa_f}
=\frac1s+N\frac{1/r-1/s}{h_t(s)-h_t(r)}. \tag{56.7}
$$
If constant on a nonempty interval, the quotient would be a nonzero constant, forcing $h_t(r)=a+b/r$ with $b\ne0$. Spectral analyticity extends the identity throughout $0<r<D$, contradicting boundedness at zero. This also proves nonconstancy at $t=0$.

Choose a finite $H_1>H_0$ large enough for uniform mixed pivot invertibility on a preliminary box. Compactify the mixed designs by
$$
(t_1,1/t_2)\in[0,H_0]\times[0,1/H_1].
$$
The normalized maps extend continuously in $C^2$ to this compact rectangle. At $1/t_2=0$, (56.7) proves nonconstancy. At finite positive ages it is §51.3; at $t_1=0$ and finite $t_2$ it is §55's mixed first-cosine/finite-age limiting system. These cover every boundary of this compact family.

**Final common box and oscillation.** The three regimes cover all ordered distinct pairs: $t_1\ge H_0$; $t_1\le H_0,t_2\ge H_1$; and $t_2\le H_1$. For bounded pairs use §55's compact family, including collisions and zero-age clusters, with its designated pivot $(w,r)$ and free coordinate $s$. For mixed and late pairs use $(s,w)$ and free coordinate $r$.

First establish the preliminary late and mixed inverse bounds as above and the bounded-family inverse bounds from §55. Then choose a **single final cube** $B$ about the same base, small enough that every designated pivot derivative stays uniformly close to its invertible central block. For each fixed free coordinate this ensures pivot injectivity on $B$, not merely local nonsingularity. A uniform contraction argument supplies a common $\delta>0$ and fibre segments $X(h)$, $|h|\le\delta$, lying in $B$ about every hit in its closed concentric half-sized cube $B_{1/2}$. For suitable constants,
$$
0<a_-\le|\det\partial_pG|\le a_+<\infty \tag{56.8}
$$
for every designated normalized map $G$ and pivot $p$ on $B$.

On this final cube, choose the common segment length and recompute
$$
\Omega=\inf\int_{-\delta}^{\delta}\!\int_{-\delta}^{\delta}
 |Q(X(h))-Q(X(k))|\,dh\,dk>0. \tag{56.9}
$$
For bounded and mixed designs the segments depend continuously on the compactified design and closed inner hit point. Every integral is positive by analytic nonconstancy, so its minimum is positive. Late pairs have the direct uniform derivative bound from (56.6), which gives a positive bound of the same form. Take the minimum over the regimes. In particular, oscillation constants from preliminary boxes are not carried through arbitrary shrinking. This final-box recomputation is essential.

**Sequential conditioning for arbitrary Borel policies.** Give $B$ its uniform prior and fix the independent seed. The first age is fixed; condition on its raw reply before fixing the second chosen age. That age is constant on this first-reply slice. Sequential coarea for these two smooth frozen observations yields, on almost every final fibre, density proportional to
$$
\frac1{|\det\partial_p F|}\,du,
$$
where $u$ is its designated free coordinate and $F$ is the frozen raw pair. Equivalently, the coarea density is $d\mathcal H^1/\sqrt{\det(DF\,DF^\ast)}$ before this parameterization. Only observations with fixed ages are differentiated. No derivative of a Borel policy, or smoothness of the complete adaptive transcript map, is used. Causality ensures that equal frozen replies give the same selected ages and stopping decisions, so there is no further parameter-dependent restriction inside that fibre. Sorting the ages for analysis only permutes the frozen rows.

The observation normalizations preserve this conditional formula. For the late pair the absolute reply-change determinant is
$$
\left|\det\frac{\partial(A,B)}{\partial(f(t_1),f(t_2))}\right|
 =\frac1{(t_2-t_1)f(t_1)f(t_2)}.
$$
It is positive and constant on each frozen fibre, hence cancels in its normalized conditional density. The mixed logarithm and early affine calibrations have the same property, as do §55's linear transformations. Thus (56.8) may be used in the posterior calculation even though the experiment uses actual raw matrix replies.

Let $L$ be the side length of $B$. Pivot injectivity bounds the total admissible free-coordinate length by $L$. The conditional density is therefore at least $a_-/(La_+)$ wherever the fibre lies in $B$. Every fibre meeting $B_{1/2}$ contains the segment in (56.9). For any estimate $a$, the triangle inequality gives
$$
\int_{-\delta}^{\delta}|Q(X(h))-a|\,dh\ge\frac{\Omega}{4\delta}.
$$
Its conditional absolute risk is at least $a_-\Omega/(4La_+\delta)$. The probability that the reached fibre meets $B_{1/2}$ is at least $\pi(B_{1/2})=1/8$. Averaging and then integrating the independent seed proves (56.1), for example with
$$
c_B=\frac{a_-\Omega}{32La_+\delta}>0.
$$
This is an existential constant; no numerical value is claimed.

Repeated exact queries add no information. Runs with fewer distinct ages can be measurably padded to two using unused ages from a fixed countable positive list, while retaining the original estimator and stopping transcript. Finally, an exact-query policy can generate independent additive noise internally and execute the noisy policy on the simulated replies. Its risk is identical to the noisy experiment, so the same bound follows. Known additive references and known row calibrations can likewise be incorporated into the causal rules. $\square$

The theorem closes the infinite-age boundary for $q=2$, extending §55's bounded-window floor. It is stronger than atomless conditional targets or zero probability of exact recovery in §53: neither alone supplies a positive infimum of absolute risk over policies. The two-atom proof uses the late limit $(\alpha(s),\log w)$ and the explicit mixed-fibre formula (56.7); it does not resolve the higher-atom late-age hierarchy. The [unrestricted-age two-atom proof](../kirchhoff-two-atom-unrestricted-ages-20261204/proof.txt) supplies the companion argument. This is an ordinary analytic proof, not a Lean/kernel certification.

## 追加锚（本行以下为增补区）

## 57. Late harmonic heat fibres for every atom count on one fixed Kirchhoff chart

**定理 57.1 (Fixed-prior risk and a full conditional floor for late harmonic designs).** Fix an integer $q\ge2$ and the positive rank-one coalescent Kirchhoff core construction of §§50–53, with a prescribed nonzero balanced port current $f$. There exist a fixed finite $D$, a compact $(2q-1)$-dimensional physical chart cube $B$, its uniform chart prior $\pi$, a concentric interior cube $A$, and constants $t_0,c_B,c_{\rm cond}>0$ with the following properties. All geometry, masses and total heat capacity are common. Conductivities and capacity densities have uniform positive lower and finite upper bounds on $B$. Its coordinates are separated rates $0<\lambda_1<\cdots<\lambda_q<\Lambda<D/2$ and weights $w_i>0$, $\sum_iw_i=1$, with $w_q$ dependent. This is a prior on the physical chart, not on independently variable edge coefficients.

For any $t\ge t_0$, take the $m=2q-2$ full actual heat-matrix replies at
$$
t,2t,\ldots,(2q-2)t. \tag{57.1}
$$
The base time may be chosen using independent private randomness $U$, but the whole schedule must be chosen before observing any replies. The same $D,B,\pi$ and constants work for every such choice, without an upper bound on $t$. If $\mathcal T_t$ is the exact transcript and $Q$ the actual centered static dissipation of $f$, then
$$
\inf_{\widehat Q}\mathbb E_{\vartheta\sim\pi,U}
 |\widehat Q(\mathcal T_t,U)-Q_\vartheta|\ge c_B>0. \tag{57.2}
$$
For each fixed design, almost every exact fibre meeting $A$ is a single graph over the entire fastest-rate interval of $B$. Along it $Q$ decreases with a uniformly strictly negative derivative, and its conditional absolute-error risk is at least $c_{\rm cond}$ for every estimate. The unconditional floor also holds with independent additive observation noise whose parameter-independent law can be simulated from exact replies. The ports are the original core vertices. No degree-one-tip or unrestricted adaptive-age assertion for $q>2$ is made.

*Proof.* **The fixed physical experiment.** Choose a small separated box about distinct rates close to a positive coalescence center, with weights bounded away from zero. As in §56, realize this smoothly on the same labelled network, and then fix $D>2\Lambda$ sufficiently large once and for all. Replace an edge of conductance $c_e$ by a unit interval of conductivity $c_e$, add a unit loop of conductivity $(Dm_v-K_{vv})/2$, and use density $2/D$ times the corresponding conductivity. The open-edge generator is $-(D/2)\partial_x^2$, with continuous temperatures and conductivity-weighted Kirchhoff conditions. The total capacity is $\sum_vm_v$. Compactness strictly inside the positive coefficient region supplies all coefficient bounds.

The exact port impulse, including every propagation image, is
$$
H_\vartheta^D(s)=H_{\rm fixed}^D(s)+C\sum_iw_i\Phi_s^D(\lambda_i),\qquad
\Phi_s^D(\lambda)=\sum_{\ell\in\mathbb Z}e^{-s a_\ell(\lambda)},
$$
$$
\theta(\lambda)=\arccos(1-\lambda/D),\qquad
a_\ell(\lambda)=\frac D2(\theta(\lambda)+2\pi\ell)^2,\qquad a=a_0,
\tag{57.3}
$$
where $C$ is fixed, nonzero, positive semidefinite and rank one. Thus full matrices are equivalent to the scalar replies after known subtraction. The centered static correction from §50 is $\mathbf1\mathbf1^\ast/(6D\sum_vm_v)$. Since $\mathbf1^\ast f=0$, the actual target is exactly
$$
Q_\vartheta=Q_0+\kappa\sum_i\frac{w_i}{\lambda_i},\qquad \kappa>0. \tag{57.4}
$$
Neither a finite-network heat approximation nor a surrogate static functional is used.

Put $x_i=e^{-t a(\lambda_i)}$, $z_{i\ell}=e^{-t a_\ell(\lambda_i)}$ for $\ell\ne0$. The raw scalar moment map is
$$
F_h=\sum_iw_i\left(x_i^h+\sum_{\ell\ne0}z_{i\ell}^h\right),\qquad 1\le h\le m. \tag{57.5}
$$
Uniformly on a slightly larger separated positive box, $x_{i+1}/x_i\le e^{-ct}$, and every nonzero image lies below $x_q$ for large $t$. Moreover, for each fixed $N$,
$$
\sum_{i,\ell\ne0}(1+|\ell|)^N z_{i\ell}\le C_Nx_qe^{-ct}. \tag{57.6}
$$
Indeed $\theta<\pi/3$ and the nonzero-image exponents have a uniform gap above every principal exponent and grow quadratically in $|\ell|$. On an open neighborhood of the positive spectral compact set, $a_\ell^{(k)}=O_k(1+|\ell|)$ for every fixed $k\ge1$. Differentiated image sums therefore converge normally, including the second derivatives needed for smooth flow dependence. Polynomial factors in $t$ are absorbed by reducing $c$. Uniform bounds on all derivatives of the resulting vector field as $t\to\infty$ are unnecessary.

**Hermite rows and all images.** Treat $x_q$ as a simple node and the other nodes as double nodes. For $j<q$ define
$$
U_j(X)=\frac{X-x_q}{x_j-x_q}
 \prod_{i<q,\ i\ne j}\left(\frac{X-x_i}{x_j-x_i}\right)^2,
\quad V_j(X)=[1-(X-x_j)U_j'(x_j)]U_j(X),
\quad W_j(X)=\frac{X-x_j}{x_j}U_j(X). \tag{57.7}
$$
Their degrees are at most $m$. Both vanish at $x_q$, and at every slow node $x_i$, $i<q$,
$$
V_j(x_i)=\delta_{ij},\quad V_j'(x_i)=0,\quad
W_j(x_i)=0,\quad x_iW_j'(x_i)=\delta_{ij}. \tag{57.8}
$$
No vanishing derivative at the simple node $x_q$ is asserted. On $0\le X\le x_q$,
$$
|V_j'(X)|+|W_j'(X)|\le C_q/x_j. \tag{57.9}
$$
To verify the bound, take neighboring node ratios at most $1/2$. A factor $|(X-x_i)/(x_j-x_i)|$ is at most $2$ for $i<j$ and at most $2x_i/x_j$ for $i>j$. The derivative of its square is respectively $O(1/x_i)$ or $O(x_i/x_j^2)$, both $O(1/x_j)$. The simple prefactor is $O(x_q/x_j)$ with derivative $O(1/x_j)$. The product rule gives bounded $U_j$ and $x_jU_j'$ on the small interval. Also
$$
U_j'(x_j)=\frac1{x_j-x_q}+2\sum_{i<q,\ i\ne j}\frac1{x_j-x_i}=O(1/x_j).
$$
The affine factors in (57.7) and their derivatives now give (57.9).

Subtract the constant of each polynomial, writing $P=V_j-V_j(0)$ or $P=W_j-W_j(0)$. These are legal linear combinations of the observed $m$ moments, and $|P(X)|\le C_qX/x_j$ on $[0,x_q]$. At each physical point **freeze these polynomial coefficients** before applying the rows to $dF$. With pivot differentials $(dw_i,d\xi_i)_{i<q}$, where $d\xi_i=dx_i/x_i=-t a'(\lambda_i)d\lambda_i$, the principal-image pivot becomes $\operatorname{diag}(I,\operatorname{diag}(w_i))$. Constant subtraction leaves weight differences and rate derivatives unchanged.

For image weight columns the perturbation is bounded by $C\sum_{i,\ell\ne0}z_{i\ell}/x_{q-1}$, including the dependent weight $w_q$. For log-rate columns use
$$
\frac{dz_{i\ell}}{d\xi_i}=\frac{a_\ell'(\lambda_i)}{a'(\lambda_i)}z_{i\ell}
$$
and (57.6), (57.9). Thus the transformed actual pivot is a uniformly $o(1)$ perturbation of the displayed diagonal block and has bounded inverse. This proves raw pivot nonsingularity without claiming uniform raw conditioning. The free fastest-rate column is $O(t x_q/x_{q-1})$ in these same rows. Solving $dF=0$ therefore gives
$$
\frac{dw_i}{d\lambda_q}=O(te^{-ct}),\qquad
\frac{d\xi_i}{d\lambda_q}=O(te^{-ct}),\qquad
\frac{d\lambda_i}{d\lambda_q}=O(e^{-ct}),\quad i<q. \tag{57.10}
$$

**Continuation and exact determinant transfer.** Write $r=\lambda_q$ and let $y$ collect the slow rates and independent weights. For each fixed $t$, solve the smooth physical ODE
$$
y'(r)=-(\partial_yF)^{-1}\partial_rF. \tag{57.11}
$$
Choose the final prior cube $B$ inside the larger box and a fixed concentric smaller cube $A$. The uniform displacement bound (57.10) lets every solution starting in $A$ continue over the entire $r$-interval $I$ of $B$, staying strictly inside its slow-coordinate faces, for sufficiently large $t$. Its exact transcript is constant, and
$$
\frac{dQ}{dr}=-\frac{\kappa w_q}{r^2}+O(te^{-ct})\le-d<0 \tag{57.12}
$$
with $d$ fixed. All these cubes and constants are chosen before the design or seed.

For a fixed small $\delta>0$, chosen so a forward $r$-shift from $A$ remains in $B$, let $\Psi_\delta$ be this flow. It is injective, with reverse-flow inverse. Applying $(F,r)$ at its two ends yields the exact identity
$$
|\det D\Psi_\delta(z)|
 =\frac{|\det\partial_yF(z)|}{|\det\partial_yF(\Psi_\delta(z))|}. \tag{57.13}
$$
This uses only local inverse charts: $D(F,r)(\Psi_\delta z)D\Psi_\delta(z)=D(F,r)(z)$. No global fibre parameterization is required for this transfer.

For the principal image alone the raw physical pivot determinant has absolute value
$$
\Delta_t=
\prod_{j<q}[w_jt a'(\lambda_j)x_j]\,
\prod_{j<q}(x_j-x_q)^2\,
\prod_{i<j<q}(x_i-x_j)^4. \tag{57.14}
$$
Append the mass row and the evaluation column at $x_q$ to the monomial confluent Vandermonde matrix, subtract that column from the other value columns, and expand in the mass row. Multiplying the slow derivative columns by $-w_jt a'(\lambda_j)x_j$ gives (57.14). There is no $w_q$ factor or missing factorial. The frozen Hermite transformation above shows, for the **actual** image sum,
$$
|\det\partial_yF|=\Delta_t(1+o(1)) \tag{57.15}
$$
uniformly on the box; the same row transformation is applied to the principal and actual matrices, so its possibly large determinant cancels.

Between any two points of one continued graph, slow rates change by $O(e^{-ct})$ and weights by $O(te^{-ct})$. Thus slow-node ratios at its ends tend uniformly to one. In each difference in (57.14) factor out the larger node; the remaining factor is $1+O(e^{-ct})$. The possibly large relative motion of $x_q$ causes no difficulty since $x_q/x_j$ remains exponentially small for every $j<q$ at both ends. Consequently the actual determinant ratio tends uniformly to one over the whole interval $I$. Increase $t_0$ so all these ratios lie in $[1/2,2]$.

For $E(z)=|\widehat Q(F(z))-Q(z)|$, identical replies and (57.12) give $E(z)+E(\Psi_\delta z)\ge d\delta$. Integration and the exact Jacobian bound from (57.13) imply
$$
d\delta|A|\le\int_A(E+E\circ\Psi_\delta)\le3\int_BE.
\tag{57.16}
$$
The two sets need not be disjoint. This already proves the fixed-prior bound $d\delta|A|/(3|B|)$.

**Fixed-fastest-node injectivity and the full conditional floor.** The integrated argument alone would not prove a uniform conditional floor. Here it can be strengthened. Fix $r\in I$ and compare two $q$-atom laws in $B$ with the same exact replies. Both contain $r$, so their union has at most $2q-1$ distinct nodes. Their signed difference annihilates mass and all $m$ actual heat tests. For a union of $n$ nodes, select mass and the first $n-1$ harmonic tests. Gaussian periodization identifies these tests, up to nonzero row factors and an ordering permutation, with the reflected heat rows of §51.1, including the stationary row for mass. Its strict evaluation determinant makes this $n$-by-$n$ system invertible. The signed difference is zero. Ordered distinct nodes and positive weights then identify all chart coordinates. This is global injectivity in $y$ at each fixed $r$, not just local pivot invertibility.

For a fibre meeting $A$, (57.11) supplies a point in $B$ at every $r\in I$. Fixed-$r$ injectivity excludes every other branch. Thus its whole intersection with $B$ is exactly that continuation graph over $I$. The uniform prior and coarea, or the local change of coordinates $(y,r)\mapsto(F,r)$, give conditional density
$$
p(r\mid F)=
\frac{|\det\partial_yF(y(r),r)|^{-1}}
 {\displaystyle\int_I|\det\partial_yF(y(s),s)|^{-1}ds}.
\tag{57.17}
$$
As usual this conditional statement is for almost every transcript. If $L=|I|$, determinant comparability gives $p(r\mid F)\ge1/(2L)$ throughout $I$. By (57.12), $|Q(r)-Q(s)|\ge d|r-s|$. For any estimate $b$,
$$
2L\int_I|Q(r)-b|dr
\ge\int_I\int_I|Q(r)-Q(s)|dr\,ds
\ge dL^3/3.
$$
Hence the conditional risk is at least $dL/12=:c_{\rm cond}$. The probability of reaching a fibre meeting $A$ is at least $\pi(A)$, so (57.2) follows also with $c_B=\pi(A)dL/12$. One may take the smaller of this constant and that in (57.16).

Condition on the independent private seed to fix $t$ and apply the same constants, then average. An exact-query procedure can generate the specified independent additive noise internally and run any noisy estimator on the simulated record. Its risk equals the noisy risk, proving the same lower bound. $\square$

**Exact algebra check and scope.** The companion `check.py` was run with `python3 -B check.py`: exact SymPy rational arithmetic passed for every $q=2,3,4,5,6$. At nodes $x_i=(q+1-i)/(q+1)$ it verifies every cardinal identity (57.8), both values at $x_q$, and
$$
\left|\det\left[
 (x_j^h-x_q^h)_{j<q}\ \big|\ (h x_j^{h-1})_{j<q}
 \right]_{h=1}^{2q-2}\right|
=\prod_{j<q}(x_j-x_q)^2\prod_{i<j<q}(x_i-x_j)^4.
$$
The output for each of these five integers is `q=…: exact cardinal functions and confluent pivot determinant passed`. This finite exact check supports the algebra; the Hermite and confluent Vandermonde arguments above prove it for every $q$, and the image estimates supply the analytic transfer. This is an ordinary analytic proof, not Lean/kernel certification.

For $q=2$ the present harmonic design is only $(t,2t)$ with $t\ge t_0$. Theorem 56.1 is strictly stronger in its timing scope: it covers up to two unrestricted positive ages selected causally from earlier replies, including mixed early/late ages and arbitrarily close or widely separated pairs. The present theorem extends the fixed-chart late harmonic argument to every $q\ge2$; it does not establish unrestricted adaptive timing, nonharmonic late lists, or mixed early/late lists for $q>2$. The audit's original conditional-floor objection is resolved specifically by fixed-fastest-node injectivity and (57.17), not by (57.16) alone. [Detailed revised proof](../kirchhoff-late-harmonic-fibres-20261204/proof.txt)

## 追加锚（本行以下为增补区）

## 58. Late arithmetic heat fibres with arbitrary positive spacing

**定理 58.1 (A common physical-prior floor for all late arithmetic designs).** Fix any integer $q\ge2$, the positive rank-one coalescent Kirchhoff core-port chart of §§50–53 and a prescribed nonzero balanced port current $f$. There exist one finite $D$, a compact physical chart cube $B$ of dimension $2q-1$, its uniform chart prior $\pi$, a concentric inner cube $A$, and constants $T_0,c_B,c_{\rm cond}>0$ such that the following holds. The chart has separated positive ordered rates $\lambda_1<\cdots<\lambda_q<\Lambda<D/2$, positive weights bounded away from zero, and $w_q=1-\sum_{i<q}w_i$. Geometry, vertex masses and total heat capacity are fixed; conductivities and capacity densities have uniform positive lower and finite upper bounds. The prior is on these actual physical graphs and is fixed independently of the policy, design and private seed.

Put $m=2q-2$. The first age $T\ge T_0$ may be chosen from an independent private seed $U$. After the first actual full heat-matrix reply $H_\vartheta^D(T)$, choose any finite positive step
$$
h=\eta\bigl(U,H_\vartheta^D(T)\bigr)>0
$$
with $\eta$ Borel, and take at most $m$ readings along
$$
T,T+h,\ldots,T+(m-1)h. \tag{58.1}
$$
Early stopping is allowed. There is no lower bound on $h$ or upper bound on $h,T$ or $h/T$. For the resulting transcript $\mathcal T$ and actual centered static dissipation $Q_\vartheta$ of $f$, every Borel estimator satisfies
$$
\mathbb E_{\vartheta\sim\pi,U}
 \left|\widehat Q(\mathcal T,U)-Q_\vartheta\right|\ge c_B>0. \tag{58.2}
$$
The same constants work for all these policies. For the padded exact experiment, almost every conditional fibre meeting $A$ is a single graph over the entire fastest-rate interval $I$ of $B$, and its conditional absolute-error risk is at least $c_{\rm cond}$. The unconditional bound also holds with independent additive observation noise of parameter-independent law, including a step chosen from the first noisy reply. For $q=1$, the corresponding zero-query statement is immediate from a fixed nondegenerate prior on the one free rate; the arithmetic observation assertion concerns $q\ge2$.

*Proof.* **Actual heat and the static target.** Work on the same labelled positive physical construction as §57: unit edges with conductivity equal to the network conductance, unit loops of conductivity $(Dm_v-K_{vv})/2$, and density $2/D$ times conductivity. Fix $D$ once, sufficiently large that all these coefficients stay strictly positive on a slightly enlarged separated chart box. The generator on open edges is $-(D/2)\partial_x^2$ with continuous temperatures and conductivity-weighted Kirchhoff conditions at vertices. The exact original-port heat matrix and balanced static target are
$$
H_\vartheta^D(s)=H_{\rm fixed}^D(s)+C\sum_{i=1}^q w_i\Phi_s^D(\lambda_i),
\qquad
Q_\vartheta=Q_0+\kappa\sum_{i=1}^q\frac{w_i}{\lambda_i},
\quad \kappa>0, \tag{58.3}
$$
where $C$ is a fixed nonzero rank-one positive semidefinite matrix and
$$
\Phi_s^D(\lambda)=e^{-s\alpha(\lambda)}+
 \sum_{\ell\ne0}e^{-s\beta_\ell(\lambda)},\qquad
\alpha(\lambda)=\frac D2\theta(\lambda)^2,\quad
\beta_\ell(\lambda)=\frac D2(\theta(\lambda)+2\pi\ell)^2,
\quad \theta(\lambda)=\arccos(1-\lambda/D). \tag{58.4}
$$
The centered static correction from the metric lift vanishes on $f$ because $\mathbf1^\ast f=0$. Thus (58.3) is the actual static dissipation, and full matrices are equivalent to the scalar replies after known subtraction. No propagation image is removed from the experiment.

Write $n=q-1$, $a_i=\alpha(\lambda_i)$. On the enlarged box $\alpha'>0$, the principal exponents are uniformly separated, and every nonprincipal $\beta_\ell(\lambda_i)$ lies a uniform positive distance above $a_q$ and grows quadratically in $|\ell|$. For every fixed derivative order $k\ge1$, $\beta_\ell^{(k)}=O_k(1+|\ell|)$. Consequently all differentiated image sums used below converge normally. Constants may depend on $q$ and the fixed box, but not on $T\ge1$ or $h>0$.

**Weighted Hermite rows.** Freeze a design $(T,h)$ and put
$$
x_i=e^{-ha_i},\qquad b=T/h,\qquad h_*=\max(1,h),\qquad X=e^{-ha}.
$$
The scalar observations are
$$
F_k=\sum_{i=1}^q w_i\left[e^{-(T+kh)a_i}
 +\sum_{\ell\ne0}e^{-(T+kh)\beta_\ell(\lambda_i)}\right],
\qquad 0\le k\le2n-1. \tag{58.5}
$$
Every function $X^bP(X)$ with $\deg P\le2n-1$ is a legal linear combination of these rows, evaluated at each principal or image exponent. At the $n$ slow double nodes define
$$
L_j(X)=\prod_{\substack{i\le n\\i\ne j}}
 \left(\frac{X-x_i}{x_j-x_i}\right)^2,
$$
$$
V_j(a)=\left(\frac X{x_j}\right)^b
 \left[1-(X-x_j)\left(\frac b{x_j}+L_j'(x_j)\right)\right]L_j(X),
\qquad
W_j(a)=-\frac{h_*}{h}\frac{X-x_j}{x_j}
 \left(\frac X{x_j}\right)^bL_j(X). \tag{58.6}
$$
Here $L_j'$ differentiates in $X$; derivatives of $V_j,W_j$ below differentiate in $a$. The polynomial parts have degree at most $2n-1$, even when $b$ is not integral. Direct differentiation, using $dX/da=-hX$ and the double zeros, gives
$$
V_j(a_i)=\delta_{ij},\quad V_j'(a_i)=0,\quad
W_j(a_i)=0,\quad \frac{W_j'(a_i)}{h_*}=\delta_{ij},
\qquad i,j\le n. \tag{58.7}
$$
Use slow differential coordinates $dw_i,d\xi_i$ with $d\xi_i=h_*\,da_i$. Freeze the row coefficients at the physical point before multiplying its data differential. The ideal pivot consisting only of the independent slow principal columns is then $\operatorname{diag}(I_n,\operatorname{diag}(w_i))$.

We need bounds on the same rows at every fast exponent, not just the nodes. Uniformly for $a\ge a_q$, $T\ge1$, $h>0$,
$$
|V_j(a)|+|W_j(a)|+|V_j'(a)|+|W_j'(a)|
 \le C(1+T)^2(1+a)^{2n+4}e^{-T(a-a_j)}. \tag{58.8}
$$
For $0<h\le1$, compact slow rates and separation give $|x_j-x_i|\ge ch$, whereas $|e^{-ha}-x_i|\le h|a-a_i|$. Thus each ratio in $L_j$ is $O(1+a)$ and its $a$ derivative is $O(1)$. Also
$$
L_j'(x_j)=2\sum_{i\ne j}\frac1{x_j-x_i}=O(h^{-1}),
$$
so $(X-x_j)L_j'(x_j)$ and its $a$ derivative are bounded by $C(1+a)$ and $C$. With $u=a-a_j\ge0$,
$$
\left|\frac{(X-x_j)b}{x_j}\right|\le Tu,\qquad
\left|\frac d{da}\frac{(X-x_j)b}{x_j}\right|\le T,
\qquad
\left|\frac{X-x_j}{hx_j}\right|\le u,\qquad
\left|\frac d{da}\frac{X-x_j}{hx_j}\right|\le1. \tag{58.9}
$$
Since $h_*=1$, these estimates and $(X/x_j)^b=e^{-T(a-a_j)}$ prove (58.8) in the small-step regime.

For $h\ge1$, separation instead gives $|x_j-x_i|\ge c\max(x_i,x_j)$. On $a\ge a_q$ every ratio in $L_j$ is bounded, and its $a$ derivative is $O(he^{-h\gamma})$ for a fixed $\gamma>0$. The same bounds hold for the product and its derivative. Moreover $x_jL_j'(x_j)=O(1)$, $|(X-x_j)/x_j|\le1$, and the derivative of this last factor is bounded by $he^{-h\gamma}$. Now $h_*/h=1$. The two bounds for the $b$ term in (58.9) remain valid, and differentiating the weight contributes exactly $-T e^{-T(a-a_j)}$. This proves (58.8) also for arbitrarily large steps, without bounding $h/T$.

**The physical pivot and its fibres.** Let $y=(w_1,\ldots,w_n,\lambda_1,\ldots,\lambda_n)$ and $r=\lambda_q$. Choose $C,c,N$ so that $\varepsilon(T)=C(1+T)^Ne^{-cT}$ bounds all errors below. The dependent weight produces the fast principal compensation $-\Phi^D(r)$ in every independent weight column. Bound it using (58.8) at $a_q$, together with all its images. For the other image errors sum the bounds
$$
\sum_{i,\ell\ne0}(1+\beta_\ell(\lambda_i))^N
 e^{-T(\beta_\ell(\lambda_i)-a_j)}.
$$
Quadratic growth and the uniform gap make this $O(\varepsilon(T))$. In the $\xi_i$ rate columns the chain factor is
$$
\frac{d\beta_\ell(\lambda_i)}{d\xi_i}
 =\frac{\beta_\ell'(\lambda_i)}{h_*\alpha'(\lambda_i)},
$$
which has a uniform polynomial bound. The frozen Hermite transformation $R$ therefore gives, for the full actual observation map,
$$
R\,\partial_{(w,\xi)}F
 =\operatorname{diag}(I_n,\operatorname{diag}(w_i))+O(\varepsilon(T)),
\qquad R\,\partial_rF=O(\varepsilon(T)). \tag{58.10}
$$
The first matrix has uniformly bounded inverse for sufficiently large $T$. In particular the raw physical pivot $\partial_yF$ is nonsingular, though its raw condition number need not be uniformly bounded.

For each fixed design the smooth zero-reply ODE
$$
y'(r)=-(\partial_yF)^{-1}\partial_rF
$$
has
$$
\frac{dw_i}{dr}=O(\varepsilon(T)),\qquad
\frac{d\xi_i}{dr}=O(\varepsilon(T)),\qquad
\frac{da_i}{dr}=O(\varepsilon(T)/h_*). \tag{58.11}
$$
Choose $B$ inside the enlarged box and a fixed concentric smaller cube $A$. For $T\ge T_0$, every solution starting in $A$ continues over the full interval $I$ of fastest rates in $B$, without reaching a slow-coordinate face. This follows from the uniform small displacement in (58.11), ordinary ODE continuation and pivot invertibility on the enlarged box. The actual static derivative is
$$
\frac{dQ}{dr}=-\frac{\kappa w_q}{r^2}+O(\varepsilon(T))\le-d<0 \tag{58.12}
$$
for a fixed $d$. The construction fixes $D,B,A,T_0,d$ before choosing the design or seed.

**Raw determinants, actual images and full physical fibres.** Let $M_0$ be the raw slow principal pivot, before fast compensation and image terms, in the physical coordinates $y$. Its absolute determinant is
$$
\Delta_{T,h}=|\det M_0|
 =\prod_{j\le n}\bigl[w_jh\alpha'(\lambda_j)x_j\bigr]
   \prod_{j\le n}x_j^{2b}
   \prod_{i<j\le n}(x_i-x_j)^4. \tag{58.13}
$$
Indeed its value columns are $x_j^{b+k}$ and its rate columns are $-w_jh\alpha'(\lambda_j)(b+k)x_j^{b+k}$. Factor $x_j^b$ from each value column, subtract the corresponding weight-derivative multiple from each derivative column, and factor $x_j^b$ from that column too. The ordinary double-node confluent Vandermonde and the chain factor $h\alpha'(\lambda_j)x_j$ give (58.13). There is no $w_q$ factor.

Apply the same frozen row transformation and coordinate scaling to $M_0$ and the actual pivot. Their determinants cancel these transformations exactly. Equation (58.10) thus gives the relative, full-image estimate
$$
\frac{|\det\partial_yF|}{\Delta_{T,h}}=1+O(\varepsilon(T)), \tag{58.14}
$$
uniformly on the box and over all positive steps. This comparison includes both the fast principal compensation and the infinite sum of physical images.

Take any two points $z,z'$ on one continued graph over $I$. By (58.11), the slow exponent displacements are $O(\varepsilon(T)/h_*)$ and the weight displacements are $O(\varepsilon(T))$. The logarithmic change in $x_j^{2b}=e^{-2Ta_j}$ is therefore $O(T\varepsilon(T))$. For $i<j$ use
$$
\log(x_i-x_j)=-ha_i+\log(1-e^{-h(a_j-a_i)}).
$$
Each exponent derivative has magnitude at most $h+1/(a_j-a_i)$. Its product with the slow displacement is $O(\varepsilon(T))$, since $h/h_*\le1$. The factors $x_j$, $w_j$ and $\alpha'(\lambda_j)$ in (58.13) have the same uniform logarithmic control; $h$ is fixed along the graph. Enlarging the polynomial in $T$ if necessary,
$$
\left|\log\frac{\Delta_{T,h}(z)}{\Delta_{T,h}(z')}\right|
 \le C(1+T)\varepsilon(T),\qquad
\frac{|\det\partial_yF(z)|}{|\det\partial_yF(z')|}=1+o_{T\to\infty}(1), \tag{58.15}
$$
uniformly in $h$ and both endpoints over the whole interval $I$. Increase $T_0$ so every actual determinant ratio lies in $[1/2,2]$. Equivalently, a fixed-$r$-shift fibre flow $\Psi_\delta$ has the exact physical Jacobian
$$
|\det D\Psi_\delta(z)|
 =\frac{|\det\partial_yF(z)|}
 {|\det\partial_yF(\Psi_\delta z)|}, \tag{58.16}
$$
by differentiating $(F,r)\circ\Psi_\delta=(F,r+\delta)$. Thus determinant transfer is for the actual physical fibres, not just a principal-image approximation.

We also need their full extent inside the prior cube. At fixed $r$, two candidate $q$-atom laws share that node, so their union has at most $2q-1$ nodes. Their signed difference annihilates mass and all $2q-2$ actual heat tests. For a union of $s$ nodes select mass and the first $s-1$ tests at the distinct positive ages in (58.1). Gaussian periodization converts them, up to nonzero row factors and a permutation, to the reflected heat rows of Theorem 51.1, including its stationary mass row. Its strictly signed evaluation determinant is nonzero. The signed difference vanishes, and ordered positive atoms identify the chart coordinates. Hence the actual map is globally injective in $y$ at each fixed $r$. Continuation from $A$ supplies a point at every $r\in I$, and this injectivity excludes all other branches. Every physical fibre meeting $A$ is exactly that one graph throughout $B$.

**Sequential conditioning and the risk floor.** First fix the private seed, so $T$ is fixed. Condition on the first actual reply. On this conditional slice the Borel choice $h$ is a fixed positive number. Reveal the remaining replies in order with these frozen ages. Every initial sublist of distinct heat observations is a submersion on the chart by the paired-confluent minors and mass constraint of §§51,53. Sequential coarea therefore applies to these smooth frozen observations. As in §53, its normal Jacobians telescope to the coarea density for the full frozen map $F$; parameterizing a final fibre by $r$ gives density proportional to $|\det\partial_yF|^{-1}dr$. No derivative of $\eta$ is taken. Equal frozen replies include the first reply and hence generate the same step, ages and causal stopping decisions. There is no additional parameter-dependent selection factor on that final fibre.

For almost every reached padded transcript whose fibre meets $A$, the prior is uniform on $B$ and its whole conditional support is the graph over $I$. Consequently
$$
p(r\mid\mathcal T,U)=
\frac{|\det\partial_yF(y(r),r)|^{-1}}
 {\displaystyle\int_I|\det\partial_yF(y(s),s)|^{-1}ds}
 \ge\frac1{2L},\qquad L=|I|. \tag{58.17}
$$
The determinant here always differentiates at fixed $(T,h)$; neither discontinuity nor lack of differentiability of the policy changes this formula. From (58.12), $|Q(r)-Q(s)|\ge d|r-s|$. For any estimate $v$ on that transcript,
$$
2L\int_I|Q(r)-v|\,dr
 \ge\int_I\int_I|Q(r)-Q(s)|\,dr\,ds
 \ge\frac{dL^3}{3}.
$$
Together with (58.17), this gives conditional risk at least $dL/12=:c_{\rm cond}$. The event that the reached fibre meets $A$ has probability at least $\pi(A)$, even when $h$ depends on the first reply, since every parameter in $A$ belongs to such a fibre for its selected design. Average first over replies and then over the independent seed to obtain (58.2) with $c_B=\pi(A)dL/12$.

If the procedure stops early, continue its chosen positive-step sequence to $m$ queries and retain the original estimate; a step unused by a procedure stopping after its first reading can be set to $1$. This produces an allowed more informative experiment with the same original risk. For independent additive noise, an exact-query policy can generate the noise internally using extra independent randomness and run the noisy policy on the simulated record. Conditional on that enlarged seed, its step is still a Borel function of the first exact actual reply. Its risk equals the noisy experiment's risk, proving the stated extension. $\square$

**Exact tested identities and scope.** The companion `check.py` was run as `python3 -B check.py`. It passed in exact SymPy rational arithmetic for precisely $q=2,3,4,5$, with $n=q-1$, $b\in\{1,7,19\}$ and each of the two node lists
$$
x_i=1-\frac{i}{1000}\quad\hbox{or}\quad x_i=10^{-i},\qquad 1\le i\le n.
$$
Writing $x$ for the polynomial variable, the tested functions are exactly
$$
v_j(x)=\left(\frac{x}{x_j}\right)^b
 \left[1-(x-x_j)\left(\frac b{x_j}+L_j'(x_j)\right)\right]L_j(x),
\qquad
\widetilde w_j(x)=-\frac{x-x_j}{x_j}\left(\frac{x}{x_j}\right)^bL_j(x).
$$
For every listed $i,j$ the code verifies exactly
$$
v_j(x_i)=\delta_{ij},\qquad (-x\partial_xv_j)(x_i)=0,\qquad
\widetilde w_j(x_i)=0,\qquad
(-x\partial_x\widetilde w_j)(x_i)=\delta_{ij},
$$
and verifies the determinant identity
$$
\left|\det\left[
 (x_j^{b+k})_{j=1}^n\ \big|\ (-(b+k)x_j^{b+k})_{j=1}^n
 \right]_{k=0}^{2n-1}\right|
 =\prod_{j=1}^n x_j^{2b+1}
  \prod_{i<j\le n}(x_i-x_j)^4. \tag{58.18}
$$
For each of these four $q$ values the output is `q=…: weighted Hermite and determinant identities passed`. The checked $\widetilde w_j$ is the polynomial factor with the scale $h_*/h$ omitted; since $d/da=-hx\partial_x$, restoring that scale gives (58.7). These finite checks test precisely this algebra, not the infinite image estimates, arbitrary real $b$, policy conditioning or the risk bound. The Hermite, confluent Vandermonde and analytic arguments above supply those general conclusions. This is an ordinary analytic proof, not Lean/kernel certification.

The theorem extends §57 from harmonic ages to every sufficiently late arithmetic list, with arbitrary small spacing or unbounded gaps and a step selected after the first actual reply. For $q=2$, §56 already allows arbitrary causal positive ages, including early ones. For general $q>2$, uniformly quantitative fixed-prior risk for non-arithmetic late schedules, freely adaptive later ages and mixed early/late lists remains a natural open direction; the exact-success obstruction of §53 continues to apply there.

## 追加锚（本行以下为增补区）

## 59. Arbitrary late causal heat probes on one physical Kirchhoff chart

The late arithmetic restriction in §58 can be removed, including when every new age is selected from all preceding replies. The determinant estimate below controls arbitrarily large age spreads by an exponentially tilted unitary orbit, rather than by an upper bound on the ages or their ratios.

**引理 59.1 (Unitary determinant interpolation with unrestricted age spread).** Fix an integer $n\ge1$, a compact interval $[a_-,a_+]\subset(0,\infty)$, and positive constants $\delta,g$. Put $m=2n$. Let
$$
a_-\le a_1<\cdots<a_n\le a_+,\qquad a_{j+1}-a_j\ge\delta,
\qquad 1\le t_1<\cdots<t_m<\infty.
$$
Write $T=t_1$, $\tau_k=t_k-T$, $f_s=(e^{-t_k s})_{k=1}^m$, and let $f'_s$ denote differentiation in $s$. The confluent interpolation matrix
$$
M=[f_{a_1},f'_{a_1},\ldots,f_{a_n},f'_{a_n}]
$$
is invertible. Define its interpolation functions by
$$
f_s=\sum_{j=1}^n\bigl[V_j(s)f_{a_j}+W_j(s)f'_{a_j}\bigr]. \tag{59.1}
$$
Let $U$ have normalized Haar law on $\mathrm U(m)$, and put
$$
X_i=(U^*\operatorname{diag}(\tau_1,\ldots,\tau_m)U)_{ii}\ge0,
\qquad b=(a_1,a_1,\ldots,a_n,a_n),
$$
$$
Z(b)=\mathbb E e^{-\sum_i b_iX_i},\qquad
\frac{d\mathbb P_b}{d\mathbb P}=\frac{e^{-\sum_i b_iX_i}}{Z(b)},
\qquad \mu_j=\mathbb E_b X_{2j-1}=\mathbb E_b X_{2j},\quad \sigma_j=1+\mu_j.
$$
Then
$$
|\det M|=C(\tau)e^{-2T\sum_j a_j}
 \prod_{i<j}(a_j-a_i)^4 Z(b),
\qquad
C(\tau)=\frac{\prod_{k<\ell}(\tau_\ell-\tau_k)}{\prod_{k=1}^{m-1}k!}>0. \tag{59.2}
$$
There are finite constants $C,N$, depending only on $n,[a_-,a_+],\delta,g$, such that, for every such list of distinct finite ages, every $s\ge a_n+g$, every $j$, and $k=0,1$,
$$
|V_j^{(k)}(s)|+\sigma_j|W_j^{(k)}(s)|
 \le C(1+T)^2(1+s)^N e^{-T(s-a_j)}. \tag{59.3}
$$
There is no bound on $t_m$, on any successive gap, on a reciprocal gap, or on $t_m/T$. With the ages held fixed, the orbital factor also satisfies
$$
\partial_{a_j}\log Z(b)=-2\mu_j. \tag{59.4}
$$

*Proof.* **The unitary determinant and its confluent limit.** Use the unitary Harish-Chandra–Itzykson–Zuber identity in the normalization
$$
\mathbb E e^{-\operatorname{tr}(\operatorname{diag}(c)U^*\operatorname{diag}(\tau)U)}
 =\left(\prod_{k=1}^{m-1}k!\right)
 \frac{\det[e^{-\tau_k c_i}]_{k,i=1}^m}{\Delta(-\tau)\Delta(c)},
\qquad \Delta(c)=\prod_{i<j}(c_j-c_i). \tag{59.5}
$$
For the determinant identity see C. Itzykson and J.-B. Zuber, *The planar approximation. II*, DOI: 10.1063/1.524438. Initially the $c_i$ are distinct; the integral is smooth at all repeated spectral coordinates. Factor $e^{-Tc_i}$ from each exponential column and let successive pairs of $c_i$ tend to $a_j$, subtracting the first column of each pair from the second and dividing by the within-pair gap. The within-pair Vandermonde factors cancel these divisions. Every two different pairs contribute $(a_j-a_i)^4$. This proves (59.2), hence invertibility. Differentiating the defining finite orbital integral gives (59.4); the equal-coordinate tilt is invariant under exchanging the two columns in each pair. Equation (59.1) immediately gives
$$
V_j(a_i)=\delta_{ij},\quad V'_j(a_i)=0,\quad
W_j(a_i)=0,\quad W'_j(a_i)=\delta_{ij}. \tag{59.6}
$$

**Log-concavity and two Laplace estimates.** The ordered spectra of all leading principal minors of a uniform unitary orbit with distinct top spectrum $\tau$ have uniform joint density on the Gelfand–Tsetlin interlacing polytope. The minor-orbit description is the one used in Y. Baryshnikov, *GUEs and queues*, DOI: 10.1007/PL00008760. Here its needed density can be obtained directly. For a $k$-dimensional orbit with ordered eigenvalues $x_1<\cdots<x_k$, the squared coordinates $p_\ell$ of the deleted unit vector are uniform on the simplex $p_\ell>0$, $\sum p_\ell=1$. If $y_1<\cdots<y_{k-1}$ are the interlacing minor eigenvalues, then
$$
\frac{\prod_{r=1}^{k-1}(z-y_r)}{\prod_{\ell=1}^k(z-x_\ell)}
 =\sum_{\ell=1}^k\frac{p_\ell}{z-x_\ell},\qquad
p_\ell=\frac{\prod_r(x_\ell-y_r)}{\prod_{d\ne\ell}(x_\ell-x_d)}>0.
$$
The Jacobian from $y$ to $(p_1,\ldots,p_{k-1})$ has absolute value $\Delta(y)/\Delta(x)$: differentiate the displayed residues and apply the Cauchy determinant formula. Thus the transition density is
$$
(k-1)!\frac{\Delta(y)}{\Delta(x)}.
$$
Conjugation invariance makes the minor eigenvectors conditionally Haar. Iterating the transition densities telescopes all intermediate Vandermondes, leaving a constant density on the convex interlacing polytope with top row $\tau$.

For the orbit matrix in the statement, $X_i$ is the trace of its leading $i$-minor minus the trace of its leading $(i-1)$-minor, with the zero-dimensional trace taken as zero. It is therefore an affine function of the interlacing array. The tilt $e^{-\sum b_iX_i}$ is the exponential of an affine function on that polytope. Its density is log-concave, and Prékopa's marginal theorem implies that each $X_i$ under $\mathbb P_b$ has a log-concave marginal density.

For the marginal theorem see András Prékopa, *On logarithmic concave measures and functions*, Acta Scientiarum Mathematicarum (Szeged) 34 (1973), 335–343.

For completeness, if a nonnegative log-concave random variable $X$ has positive mean $\mu$, then
$$
\mu\,\mathbb E e^{-dX}\le\frac{C}{d},\qquad d>0. \tag{59.7}
$$
For a nondegenerate continuous law let $M_X>0$ be a median and $S(x)=\mathbb P(X>x)$. Its survival function is log-concave, again by Prékopa's marginal theorem. Since $S(0)=1$ and $S(M_X)=1/2$, concavity of $\log S$ gives
$$
S(x)\ge e^{-(\log2)x/M_X}\quad(0\le x\le M_X),\qquad
S(x)\le e^{-(\log2)x/M_X}\quad(x\ge M_X).
$$
It follows that
$$
\mu=\int_0^\infty S(x)\,dx
 \le M_X\left(1+\frac1{2\log2}\right),\qquad
\mathbb P(X\le x)\le\frac{x}{M_X}\quad(x\ge0).
$$
Integration by parts against $e^{-dx}$ yields $\mathbb E e^{-dX}\le1/(dM_X)$, proving (59.7). If $X$ is deterministic, use $xe^{-dx}\le1/(ed)$; the zero variable causes no difficulty. Peeling off half the exponent, and using $\sup_{x\ge0}x^k e^{-dx/2}\le C_g$ for $d\ge g$ and $k=0,1$, now gives
$$
(1+\mathbb E_b X_J)\,
 \mathbb E_b[X_J^k e^{-dX_J}]\le C_g,
\qquad d\ge g,\quad k=0,1. \tag{59.8}
$$

We also need a mixed estimate for the equal pair $J=2j$, $K=2j-1$. Condition on their two-dimensional column subspace and on all other ordered columns of $U$. The tilt depends on this pair only through $a_j(X_J+X_K)$, so the remaining ordered orthonormal basis of the subspace is uniform. If $l\le h$ are the two eigenvalues of the compression of $\operatorname{diag}(\tau)$ to this subspace, then $0\le l\le h$, $X_J$ is uniform on $[l,h]$, and $X_K=l+h-X_J$. For $h>l$, writing $A_d=(h-l)^{-1}\int_l^h e^{-dx}\,dx$, we have
$$
\mathbb E_b[X_K e^{-dX_J}\mid\text{subspace and other columns}]
 \le(l+h)A_d
 \le2l e^{-dl}+\frac{e^{-dl}}d
 \le\frac{2}{ed}+\frac1d<\frac3d.
$$
The same bound holds when $h=l$, using $le^{-dl}\le1/(ed)$. Averaging and peeling off half the exponent once more proves
$$
\mathbb E_b[X_K X_J^k e^{-dX_J}]\le C_g,
\qquad d\ge g,\quad k=0,1. \tag{59.9}
$$
These estimates do not use the size of the top spectrum $\tau_m$.

**Exact off-node interpolation.** Set
$$
p_j(s,u)=(s-u)\prod_{i\ne j}
 \left[\frac{(s-a_i)(u-a_i)}{(a_j-a_i)^2}\right]^2,
\qquad d=s-a_j,
$$
$$
L_j(d)=\mathbb E_b e^{-dX_J},\qquad
B_j(d)=\mathbb E_b[X_K e^{-dX_J}].
$$
Cramer's rule, (59.5), and confluence at all unchanged pairs give the exact ratio when the $j$th pair is replaced by $(f_u,f_s)$:
$$
\frac{\det[f_{a_1},f'_{a_1},\ldots,f_u,f_s,\ldots,f_{a_n},f'_{a_n}]}{\det M}
 =e^{-T(s+u-2a_j)}p_j(s,u)
 \mathbb E_b e^{-(s-a_j)X_J-(u-a_j)X_K}. \tag{59.10}
$$
This identity holds near $u=a_j$ for $s>a_n$. Moving $f_s$ past later pairs makes an even number of column transpositions, so the displayed sign is unchanged. Setting $u=a_j$ replaces the derivative column and gives $W_j(s)$. Taking minus the $u$ derivative at $u=a_j$ replaces the value column by $f_s$ while retaining $f'_{a_j}$ as the second column. Therefore
$$
W_j(s)=e^{-Td}p_j(s,a_j)L_j(d),
$$
$$
V_j(s)=e^{-Td}\left[
 \bigl(Tp_j(s,a_j)-\partial_u p_j(s,a_j)\bigr)L_j(d)
 +p_j(s,a_j)B_j(d)\right]. \tag{59.11}
$$
The smoothness of the orbital integral at repeated spectral coordinates justifies both confluent limits and differentiation. On the separated slow-node box, $p_j$ and its needed derivatives $\partial_s p_j,\partial_u p_j,\partial_s\partial_u p_j$ are bounded by a fixed polynomial in $1+s$. Differentiation in $s$ of $L_j$ inserts $-X_J$; differentiation of $B_j$ inserts $-X_KX_J$. Apply (59.8) to $\sigma_j W_j$ and its derivative, and (59.8)–(59.9) to $V_j$ and its derivative. Differentiating the factor $e^{-Td}$ and the explicit $T$ term costs at most $(1+T)^2$. This proves (59.3). $\square$

**定理 59.2 (One physical prior for every all-late causal design).** Fix any integer $q\ge2$, the positive coalescent rank-one Kirchhoff core-port construction of §§50–53, and a prescribed nonzero balanced port current $f$. There exist one finite $D$, one compact physical chart cube $B$ of dimension $2q-1$, its uniform chart prior $\pi$, a concentric inner cube $A$, and constants $T_0,c_B,c_{\rm cond}>0$ such that the following holds. The labelled metric geometry, vertex masses and total heat capacity are fixed on this family; all conductivities and capacity densities have uniform positive lower and finite upper bounds. The prior is on these actual physical graphs and is fixed before, and independently of, every policy and private seed.

Let $U$ be any independent private seed. Every Borel causal policy making at most $m=2q-2$ actual full port heat-matrix queries at finite ages $t\ge T_0$, and every Borel estimator of the actual centered static dissipation $Q_\vartheta$ of $f$, satisfy
$$
\mathbb E_{\vartheta\sim\pi,U}
 \left|\widehat Q(\mathcal T,U)-Q_\vartheta\right|\ge c_B>0. \tag{59.12}
$$
Every age and stopping decision may depend on $U$ and all earlier measured replies. Ages may be repeated, requested in any order, arbitrarily close, or arbitrarily far apart. There is no upper age bound, minimum positive spacing, or restriction on gaps or age ratios. The same constants work for all these policies. In the padded exact experiment described below, almost every reached conditional fibre meeting $A$ is one graph over the entire fastest-rate interval $I$ of $B$ and has conditional absolute-error risk at least $c_{\rm cond}$. The unconditional bound (59.12) also holds with independent additive observation noise of parameter-independent law, generated using additional independent randomness.

For $q=1$ the associated zero-query assertion follows from a fixed nondegenerate prior on its one free rate. The all-late observation assertion above concerns $q\ge2$. For $q=2$, §56 already supplies the stronger unrestricted-positive-age result, including early and mixed early/late ages.

*Proof.* **A fixed physical experiment and its actual static target.** Set $n=q-1$. Work in the smooth positive spectral chart with
$$
0<\lambda_1<\cdots<\lambda_q<\Lambda<D/2,\qquad
w_i>0,\quad \sum_{i=1}^q w_i=1.
$$
Choose a separated compact box and a slightly enlarged box strictly inside the positive coalescent chart. The original network conductances remain positive there. Fix $D$ sufficiently large once, replace every original edge by a unit interval of its network conductivity, and add the unit loop of conductivity
$$
\ell_v(\vartheta)=\frac{Dm_v-(K_\vartheta)_{vv}}2>0.
$$
The density is $2/D$ times the conductivity on each edge and loop. The total incident conductivity at $v$, counting its loop twice, is $Dm_v$, so the total heat capacity is $\sum_v m_v$, independent of $\vartheta$. The open-edge operator is $-(D/2)\partial_x^2$, with continuous temperatures and conductivity-weighted Kirchhoff balance. Compactness gives the stated positive coefficient bounds. The accessible ports are the original core vertices.

For this actual current-to-temperature impulse, §§50–53 give
$$
H_\vartheta^D(t)=H_{\rm fixed}^D(t)
 +C\sum_{i=1}^q w_i\Phi_t^D(\lambda_i),\qquad C\ne0,
$$
$$
\Phi_t^D(\lambda)=e^{-t\alpha(\lambda)}
 +\sum_{\ell\ne0}e^{-t\beta_\ell(\lambda)},\qquad
\alpha(\lambda)=\frac D2\theta(\lambda)^2,\quad
\beta_\ell(\lambda)=\frac D2(\theta(\lambda)+2\pi\ell)^2,
\quad \theta(\lambda)=\arccos(1-\lambda/D),
$$
$$
Q_\vartheta=f^*R_{c,\vartheta}^D(0)f
 =Q_0+\kappa\sum_{i=1}^q\frac{w_i}{\lambda_i},\qquad \kappa>0. \tag{59.13}
$$
Here $C$ is a fixed nonzero positive-semidefinite rank-one matrix. Full matrix replies and the scalar moment replies are exactly equivalent after subtracting the known $H_{\rm fixed}^D(t)$. The centered static correction of the metric lift is $\mathbf1\mathbf1^*/(6D\sum_v m_v)$; it vanishes on the balanced $f$. Thus (59.13) is the actual static dissipation, with every physical propagation image retained in the data.

Put $a_i=\alpha(\lambda_i)$. On the enlarged box, $\alpha'>0$ is bounded above and away from zero. The principal exponents are separated, $a_q-a_n$ is uniformly positive, and all nonprincipal $\beta_\ell(\lambda_i)$ lie a uniform positive distance above $a_q$. They grow quadratically in $|\ell|$; each fixed-order physical rate derivative is $O(1+|\ell|)$. In particular, all image series and differentiated series used below converge normally for $t\ge1$.

**A pivot for every frozen distinct late design.** First fix $m=2n$ distinct finite ages, sort them for analysis, and write $T=\min_k t_k\ge1$. Let
$$
F_k(\vartheta)=\sum_{i=1}^q w_i\Phi_{t_k}^D(\lambda_i),\qquad
y=(w_1,\ldots,w_n,\lambda_1,\ldots,\lambda_n),\qquad
r=\lambda_q,\quad w_q=1-\sum_{i=1}^n w_i. \tag{59.14}
$$
Apply Lemma 59.1 at the slow exponents $a_1,\ldots,a_n$. Its interpolation functions are row combinations of $e^{-t_k s}$. At a given physical point, freeze these row coefficients and use the rows $V_j,\sigma_jW_j$. Normalize the slow rate differential slots as $\sigma_i\,da_i$ and keep the weight slots $dw_i$. These are pointwise tangent scalings; no globally defined new coordinate or derivative of the scalings is required. For the independent slow principal columns alone, the transformed pivot is
$$
\operatorname{diag}(I_n,\operatorname{diag}(w_i)).
$$
The actual weight columns also contain the fast mass compensation $-\Phi_{t_k}^D(r)$. Every other correction is a true propagation image. Bound the row evaluations and their exponent derivatives by (59.3). For instance all the slow-image tails are bounded by sums of the form
$$
C(1+T)^2\sum_{i,\ell\ne0}
 (1+\beta_\ell(\lambda_i))^N
 e^{-T(\beta_\ell(\lambda_i)-a_j)}.
$$
Choose a uniform gap $g>0$ so that $\beta_\ell-a_j\ge g$ for every image in the enlarged chart. For $T\ge1$, split the exponential as $e^{-T(\beta_\ell-a_j)}\le e^{-Tg/2}e^{-(\beta_\ell-a_j)/2}$. Quadratic growth gives a summable Gaussian in $|\ell|$ uniformly in the chart, even after multiplication by any of the indicated polynomial factors or a physical rate derivative. This bounds the sum by $C(1+T)^{N'}e^{-cT}$ independently of the spacing and the largest age. In a normalized slow rate column the image chain factor is
$$
\frac{\beta_\ell'(\lambda_i)}{\sigma_i\alpha'(\lambda_i)},
$$
which has a uniform polynomial bound because $\sigma_i\ge1$. The fast principal compensation and the $r$ derivative obey the same estimates, using $a_q$ and its images. Consequently, with constants independent of the frozen ages, write
$$
\varepsilon_T=C(1+T)^{N_0}e^{-cT}.
$$
The full transformed pivot and the transformed fast derivative satisfy
$$
R\,\partial_{(w,\,\sigma da)}F
 =\operatorname{diag}(I_n,\operatorname{diag}(w_i))+O(\varepsilon_T),
\qquad R\,\partial_rF=O(\varepsilon_T). \tag{59.15}
$$
The notation on the left means precisely the pointwise column scaling just specified. The constants may be enlarged below without introducing any age dependence other than $T$.

For sufficiently large $T$, the normalized pivot has a uniformly bounded inverse. The raw physical pivot $\partial_yF$ is therefore nonsingular. Solving its exact zero-reply tangent system gives
$$
\left|\frac{dw_j}{dr}\right|+\sigma_j\left|\frac{da_j}{dr}\right|
 \le C\varepsilon_T. \tag{59.16}
$$
The row transformations and scalings can change along the fibre: (59.16) is obtained at each point from the original implicit equations with coefficients frozen there.

**Continuation and determinant transfer on full physical fibres.** Let $M_0$ be the raw independent slow principal pivot in the physical coordinates $y$, before mass compensation and image corrections. Reorder its columns into pairs when computing the absolute determinant. Equation (59.2) gives
$$
\Delta_{\boldsymbol t}(\vartheta):=|\det M_0|
 =C(\tau)\prod_{j=1}^n[w_j\alpha'(\lambda_j)]
 e^{-2T\sum_j a_j}\prod_{i<j\le n}(a_j-a_i)^4 Z(b). \tag{59.17}
$$
There is no $w_q$ factor. Apply the same frozen row transformation and physical column scaling to $M_0$ and $\partial_yF$. These transformations cancel in their determinant quotient. From (59.15),
$$
\frac{|\det\partial_yF|}{\Delta_{\boldsymbol t}}=1+O(\varepsilon_T). \tag{59.18}
$$
This is a relative estimate for the actual full-image determinant, even when raw determinants are very small.

Along an exact fibre, the ages and hence $C(\tau)$ are fixed. By (59.4),
$$
\frac{d}{dr}\log Z(b(r))=-2\sum_{j=1}^n\mu_j\frac{da_j}{dr}.
$$
Equation (59.16) bounds this by $C\varepsilon_T$, since $\mu_j\le\sigma_j$. The logarithmic derivative of $e^{-2T\sum a_j}$ is $O(T\varepsilon_T)$. Positive weight bounds, bounds on $\alpha'$ and its derivative, and slow-node separation bound the logarithmic derivatives of all other factors in (59.17) by $C\varepsilon_T$. Thus
$$
\left|\frac{d}{dr}\log\Delta_{\boldsymbol t}(y(r),r)\right|
 \le C(1+T)\varepsilon_T. \tag{59.19}
$$
No upper bound on any $\mu_j$ or age is imposed.

Choose a fixed cube $B$ inside the enlarged box and its closed concentric half-sized cube $A$. Let $I$ be the full $r$ interval of $B$, and $L=|I|>0$. Increase $T_0\ge1$ until the drift in (59.16), integrated over $I$, is smaller than the slow-coordinate margin from $A$ to the faces of $B$. The smooth ODE
$$
y'(r)=-(\partial_yF)^{-1}\partial_rF
$$
then continues every fibre starting in $A$ across all of $I$. Indeed it cannot reach a slow-coordinate face, and pivot invertibility and ordinary continuation on the enlarged box exclude any other finite obstruction. Integrating (59.19), and using (59.18) at both endpoints, allows a further fixed increase of $T_0$ so that
$$
\frac{|\det\partial_yF(y(r),r)|}
 {|\det\partial_yF(y(s),s)|}\in[1/2,2],\qquad r,s\in I. \tag{59.20}
$$
All choices of $D,B,A,T_0$ have been made independently of the age list, policy and seed. Equivalently, the shift flow $\Psi_h$ along such a physical fibre satisfies
$$
|\det D\Psi_h(z)|=
 \frac{|\det\partial_yF(z)|}{|\det\partial_yF(\Psi_h z)|},
$$
by differentiating $(F,r)\circ\Psi_h=(F,r+h)$.

Differentiate the actual target (59.13) along the same fibre. The slow weight and rate contributions, including $w_q'=-\sum_{j\le n}w_j'$, are $O(\varepsilon_T)$. Therefore, after increasing $T_0$ once more,
$$
\frac{dQ_\vartheta}{dr}=-\frac{\kappa w_q}{r^2}+O(\varepsilon_T)
 \le-d_0<0 \tag{59.21}
$$
with a fixed $d_0>0$.

We must identify the whole fibre in the prior cube. At a fixed $r$, two candidate positive $q$-atom laws share that fastest node; their union has at most $2q-1$ nodes. Their signed difference annihilates mass and the $2q-2$ actual heat tests. If the union has $s$ distinct nodes, select mass and any $s-1$ of the distinct tests. Gaussian periodization gives
$$
\Phi_t^D(\lambda)=\frac{\pi}{\sqrt{2\pi Dt}}
 h_{1/(2Dt)}(\theta(\lambda)).
$$
Thus, up to positive row factors and a permutation, the selected evaluation matrix is the one in Theorem 51.1, with its stationary mass row. Its determinant is nonzero. Every signed coefficient vanishes, and ordered positive atoms identify the chart point. This proves global injectivity in $y$ at each fixed $r$. The continuation from $A$ supplies a point at every $r\in I$; fixed-$r$ injectivity excludes any other branch anywhere in $B$. Hence every frozen fibre meeting $A$ is exactly the continued single graph over all of $I$, with (59.20) and (59.21) on its whole support.

**Caching, padding and sequential coarea for fully adaptive ages.** Give $B$ its uniform density in the physical coordinates $(y,r)$ and fix the private seed. Replay repeated exact requests from their cache. After the original stopping decision, pad to $m$ distinct ages using the first unused values from a fixed countable list of finite ages in $[T_0,\infty)$. Retain the original estimator and transcript. This is a more informative Borel exact experiment; there are at most $m$ distinct original acquisitions, so the padding respects that number. Its query order need not agree with the sorted order used in the determinant calculation, which only permutes rows.

At any numerical prefix, the executed distinct ages are fixed constants. The corresponding prefix map has independent slow gradients: provisionally extend these ages to $m$ distinct late values and use the invertibility of the full actual slow pivot proved above. Every next fresh frozen observation therefore has nonzero tangential differential on the preceding level. Apply sequential scalar coarea as in §53, conditioning on the numerical reply before evaluating the Borel rule for the next age.

The conditional-law statement used here applies to any smoothly age-parameterized family of observation maps on an open Euclidean chart, with every distinct frozen prefix having full row rank there and the initial parameter law having a density supported on a compact subset. For a Borel age-selection rule it gives measurable conditional kernels on the reached frozen fibres, with density proportional to the initial density divided by the corresponding normal Jacobian. To prove the statement, for a reached prefix $h$ of length $k$, let $F_h$ be its fixed-age map and
$$
S_h=\{\vartheta\in B:F_h(\vartheta)=h\},\qquad
J_h=\sqrt{\det(DF_hDF_h^*)},\qquad J_\varnothing=1.
$$
Inductively the conditional density on $S_h$, relative to its intrinsic Hausdorff measure, is proportional to $\pi(\vartheta)/J_h(\vartheta)$. The next age $t(h)$ is fixed on this slice, so apply scalar coarea there to the smooth function $F_{t(h)}$. The Gram determinant identity gives
$$
J_{h,\,t(h)}=J_h\,\|\nabla_{S_h}F_{t(h)}\|. \tag{59.22}
$$
Hence the successive reciprocal Jacobians telescope to that of the augmented frozen map. The normalizing factors at earlier steps depend only on the reached prefix, and cancel within the normalized final fibre.

This induction supplies measurable conditional kernels for Borel, possibly discontinuous, age rules. To see this without assuming a differentiable adaptive transcript map, use the joint variables consisting of physical parameters and distinct frozen ages. A nonzero minor gives an implicit-coordinate chart with the frozen moments as the first coordinates. Their local inverses are continuous in the frozen ages. Cover by countably many such charts and partition their domains into disjoint Borel pieces. Ordinary change of variables on each piece, integration in the remaining coordinates, and division by the reached reply marginal give Borel conditional kernels. Substitute the selected Borel ages into these kernels at each step. This is the §53 construction, now with full pivot invertibility ensuring every prefix rank. No derivative of the policy or of its selected ages is taken.

There is also no further parameter-dependent selection factor on the final frozen fibre. A point giving the same frozen replies reproduces the first reply, hence the second chosen age, then the second reply and the next chosen age, and so on. It reproduces all cached replies, stopping decisions and padding choices by the same induction. Thus that entire frozen fibre is compatible with the realized causal history.

For the final $m$ fixed observations $F$, parameterize the fibre by $r$. The coarea weight becomes
$$
\frac{d\mathcal H^1}{\sqrt{\det(DFDF^*)}}
 =\frac{dr}{|\det\partial_yF|}. \tag{59.23}
$$
Indeed if $A_y=\partial_yF$ and $b_r=\partial_rF$, then $y'=-A_y^{-1}b_r$ and
$$
\det(DFDF^*)=(\det A_y)^2(1+|A_y^{-1}b_r|^2),\qquad
d\mathcal H^1=\sqrt{1+|y'|^2}\,dr.
$$
All determinants here differentiate observations at fixed ages.

**The conditional and unconditional floors.** For almost every reached padded transcript and seed whose fibre meets $A$, its entire conditional support is the graph over $I$ just proved. The uniform physical chart density and (59.20) imply
$$
p(r\mid\mathcal T_{\rm pad},U)=
\frac{|\det\partial_yF(y(r),r)|^{-1}}
 {\displaystyle\int_I|\det\partial_yF(y(s),s)|^{-1}\,ds}
 \ge\frac1{2L}. \tag{59.24}
$$
Equation (59.21) gives $|Q(r)-Q(s)|\ge d_0|r-s|$. For any real estimate $v$ fixed on that transcript,
$$
2L\int_I|Q(r)-v|\,dr
 \ge\int_I\int_I|Q(r)-Q(s)|\,dr\,ds
 \ge\frac{d_0L^3}{3}.
$$
Combining this with (59.24) gives conditional absolute risk at least
$$
c_{\rm cond}=\frac{d_0L}{12}>0. \tag{59.25}
$$
The event that the reached fibre meets $A$ has probability at least $\pi(A)$: every parameter in $A$ lies on such a fibre for its own selected design. This event is measurable; for frozen ages and replies, meeting the compact cube $A$ is expressed by the vanishing of the minimum over $A$ of the continuous reply discrepancy. The minimum is continuous in the finite frozen ages and replies, and these are Borel functions of the reached history. Average the conditional bound, and then average over the independent seed, to obtain (59.12) with
$$
c_B=\pi(A)\frac{d_0L}{12}>0,
\qquad \pi(A)=2^{-(2q-1)}
$$
for the chosen half-sized inner cube. The original estimate ignores padding, so this proves the original early-stopping and repeated-query assertions as well.

Finally, an exact-query policy can draw the prescribed parameter-independent additive noise from extra independent randomness and execute a noisy policy on the simulated matrix replies. The auxiliary probability space carries the original seed and the synthetic noise draws independently of the physical parameter. Padding uses the deterministic rule above. Conditioning on this enlarged seed leaves the physical prior unchanged, so the exact bound applies. The selected ages remain Borel functions of earlier exact replies and the fixed simulated noise. Repeated ages reuse the cached exact matrix while receiving the required fresh simulated noise draws. This uses no more than the original number of distinct exact acquisitions; pad afterwards as above. The simulated original transcript and estimate have exactly the noisy experiment's law, so its risk obeys the same $c_B$. For $q=1$, with no acquisitions, strict monotonicity of $Q_0+\kappa/\lambda_1$ on a fixed nondegenerate interval supplies a positive absolute-risk floor directly. $\square$

The reusable input is the unitary determinant interpolation estimate, with the Gelfand–Tsetlin minor law and Prékopa's marginal theorem supplying its Laplace bounds. The physical realization, strict reflected-heat determinants, static identity and sequential conditioning are those of §§50–53 and 56–58. The present result removes all relative timing restrictions for sufficiently late causal schedules at every $q\ge2$. For $q=2$ it is covered by the stronger §56 theorem at arbitrary positive ages. For general $q>2$, schedules mixing early and late ages remain outside this uniform-risk argument; §53's zero-exact-success result still applies at arbitrary positive ages. GPT Pro independently checked the orbital interpolation, pairwise determinant bound and sequential conditioning. The result is an analytic proof. Lean formalization remains open.

## 追加锚（本行以下为增补区）

## 60. Arbitrary positive causal heat ages on one physical Kirchhoff chart

Theorem 55.1 treats a whole bounded positive-time window, including its zero-age compactification. Theorem 59.2 treats arbitrarily spread all-late schedules. The following result joins these regimes, with one prior fixed before the schedule, without a prescribed separating time or a small-rate approximation. The reference text is §§55 and 59 at theory dev `60fb26cc83146bf11aa9bcb2c549730724f17501`.

**Theorem 60.1 (One fixed physical prior for all positive causal ages).** Fix an integer $q\ge2$ and a prescribed nonzero balanced port current $f$ in the positive rank-one Kirchhoff core-port family of §§50–53. There exist one finite $D$, a compact physical coordinate box $B$ of dimension $2q-1$, its uniform coordinate prior $\pi$, and $c_B>0$ such that every Borel causal policy using at most $2q-2$ actual full port heat-matrix queries satisfies
$$
\mathbb E_{\vartheta\sim\pi,U}
 \bigl|\widehat Q(\mathcal T,U)-Q_\vartheta\bigr|\ge c_B>0. \tag{60.1}
$$
Here $U$ is any independent private seed, $\widehat Q$ is any Borel estimator, and every age is an arbitrary strictly positive finite number. Ages and stopping may depend on all earlier measured replies and $U$. Repeats, any query order, arbitrarily small spacings, and simultaneous early/late choices are allowed. The same $B,\pi,c_B$ work for all these policies and for independent additive observation noise of parameter-independent law.

The geometry, masses and total capacity are fixed; all conductivities and capacity densities have uniform positive lower and finite upper bounds. The target is the actual balanced static dissipation and the observations retain every propagation image. For $q=1$ the zero-query assertion holds separately. The matching exact upper count is $2q-1$ distinct positive ages, by Theorem 51.2, and it holds at any such fixed schedule. No assertion about other metric-graph topologies or lead-tip observations is made here.

We first give three reusable inputs, then prove the uniform local property needed for (60.1).

**Lemma 60.2 (Strict terminal spectral confluence).** In Theorem 54.1, and in the mixed finite-age/cosine determinants in the proof of Theorem 55.1, allow any finite multiplicity at each strictly interior spectral node. Use consecutive derivative columns starting with evaluation. The oriented determinant remains strictly of the same sign. The optional spectral endpoint zero is still used only once, as an evaluation. The assertion applies to every selector prefix specified in §55. In particular a value-and-derivative pair may collide with a separate anchor evaluation to give a strict triple interior column.

*Proof.* It suffices to strengthen the terminal part of the simultaneous chamber-kernel comparison of Theorem 54.1. That proof already handles the initial even derivatives at the reflecting endpoint. Work first in position coordinates on $(0,\pi)$, where the simultaneous kernel is
$$
\mathcal K_b(y,x)=\det[K_b(y_i,x_j)]
$$
on the ordered particle chamber. It is the positive product diffusion killed on collisions, with reflecting outer endpoints, as in Theorem 51.1.

Surround each proposed interior terminal cluster of $k$ particles by its own interval $J=(d,d+\ell)$, with disjoint intervals for distinct clusters. On the ordered $k$-particle chamber of $J$, kill at both endpoints and on collisions. Its eigenfunctions are normalized antisymmetric products of
$$
\sin\!\left(m\pi(x-d)/\ell\right),\qquad m=1,2,\ldots.
$$
For a mode list $1\le m_1<\cdots<m_k$, put $v=\pi(x-d)/\ell$ and use
$$
\sin(mv)=\sin v\,U_{m-1}(\cos v).
$$
After factoring $\prod_j\sin v_j$, the ground determinant, with indices $(1,\ldots,k)$, is a nonzero constant times the Vandermonde in the $\cos v_j$. Choose its sign so the ground function $\psi_0$ is positive on the chamber. Dividing any other polynomial determinant by this Vandermonde gives the determinant of consecutive divided differences of the polynomials $U_{m_i-1}$. The bounds $\|U_{m-1}\|_{[-1,1]}\le m$ and the Markov inequality for each fixed derivative order give
$$
\sup_{x\text{ in the chamber}}\left|\frac{\psi_{\boldsymbol m}(x)}{\psi_0(x)}\right|
 \le P_k(\boldsymbol m),
$$
where $P_k$ is a fixed polynomial bound independent of $\ell$. This follows also at limiting collisions from the integral formula for divided differences. Normalization factors common to the antisymmetric sine products cancel in the ratio.

For a fixed propagation duration $b>0$, every excited spectral gap is $\pi^2\ell^{-2}(\sum m_i^2-\sum_{i=1}^k i^2)$. Shrink $\ell$ until
$$
\sum_{\boldsymbol m\ne(1,\ldots,k)}
 P_k(\boldsymbol m)^2 e^{-b(E_{\boldsymbol m}-E_0)}<\tfrac12.
$$
The series converges by quadratic growth. The killed chamber kernel is consequently bounded below, at all interior arguments, by
$$
\tfrac12 e^{-bE_0}\psi_0(y)\psi_0(x).
$$
If all $k$ terminal positions approach a fixed interior point of $J$, the ground function divided by $\prod_{i<j}(x_j-x_i)$ has a strictly positive limit: the sine factors are positive and the derivative of $\cos(\pi(x-d)/\ell)$ there is nonzero. The fixed orientation of its Vandermonde accounts for its sign. Products of these killed chambers handle all clusters simultaneously; single noncolliding coordinates use ordinary small intervals. A possible single reflecting endpoint coordinate uses the Neumann factor of §§51 and 54.

Domain comparison makes the full chamber kernel dominate this killed product kernel on that subdomain. Split the full propagation into three positive durations. On the first duration use the initial endpoint-cluster comparison already proved in Theorem 54.1; on the last use the terminal comparison just proved. Restrict both intermediate integrations to compact interior sets. The middle chamber kernel has a positive minimum on their product. After division by the initial square Vandermondes and all terminal within-cluster Vandermondes, this gives a strictly positive lower limit. Analytic antisymmetry gives existence of the confluent limit and identifies it with the corresponding derivative determinant, up to positive factorials. Thus strictness was obtained from a lower bound, not inferred from an unquantified limit of positive determinants.

The induction on finite Neumann-age groups in Theorem 54.1 now uses this strengthened simultaneous kernel. The induction for mixed age/cosine rows in §55 uses the same kernel and the same strictly positive cosine propagation factors. The pure cosine case is its ordinary confluent polynomial Vandermonde. Both inductions therefore preserve strictness with the enlarged terminal multiplicities, including the selector prefixes of §55. Finally $\theta=\arccos(1-\lambda/D)$ has positive derivative at every strictly positive interior spectral point; changing terminal derivatives from $\theta$ to $\lambda$ is triangular with positive diagonal. At zero only evaluation is asserted. This proves the lemma. $\square$

**Lemma 60.3 (Anchored analytic nonconstancy by an auxiliary pole).** Let $N\ge2$, $n=N-1$, and let $f_1,\ldots,f_{2n-1}$ be any compactified early test system from §55, with the mass row $1$ separate. Fix a positive anchored least rate $a$, and a positive $N$-atom probability law at
$$
a=u_0<u_1<\cdots<u_n<L<2D.
$$
On the fibre fixing $a$, mass, and these $2n-1$ moments, the reciprocal moment $\sum_{i=0}^n w_i/u_i$ is nonconstant in every neighborhood of the given physical law. The rate $u_n$ is a valid local coordinate on this fibre. The same assertion holds for any fixed positive total mass by rescaling.

*Proof.* All the tests are real analytic on a neighborhood of $[0,L]$. At zero this assertion uses the full periodized heat multiplier, as in Corollary 51.3; individual image exponents need not be analytic there. Define the analytic divided differences
$$
h_j(u)=\frac{f_j(u)-f_j(a)}{u-a},\qquad h_j(a)=f_j'(a),
\qquad v_i=w_i(u_i-a)>0\quad(1\le i\le n).
$$
The fixed mass and early moments are equivalent to the $2n-1$ equations
$$
\sum_{i=1}^n v_i h_j(u_i)=c_j. \tag{60.2}
$$
Near the original law this is an analytic change of coordinates, since $w_i=v_i/(u_i-a)$ for $i\ge1$ and $w_0=1-\sum_{i\ge1}w_i$. Direct algebra gives the exact target identity
$$
\sum_{i=0}^n\frac{w_i}{u_i}
 =\frac1a-\frac1a\sum_{i=1}^n\frac{v_i}{u_i}. \tag{60.3}
$$
We will continue (60.2) in positive $v$ coordinates. We do not require the reconstructed $w_0$ to remain positive, or even the reconstructed original weights to remain regular when a node passes $a$.

First establish the strict determinants needed for (60.2). Select $k$ tests by the prefixes of §55, append the mass row and an evaluation column at $a$ to a $k$-column determinant of their $h$ functions. For nodes different from $a$, subtract the anchor column from each value column and use
$$
f(u)=f(a)+(u-a)h(u),\qquad
f'(u)=h(u)+(u-a)h'(u).
$$
A node of multiplicity $r_i$ contributes the divisor $(u_i-a)^{r_i}$; expanding the mass row removes the anchor column. Moving that column to sorted position has sign $(-1)^{\sum_{u_i<a}r_i}$, exactly the sign of the divisor. Thus the $h$ determinants have one fixed nonzero sign across the anchor, for singleton and paired nodes and an optional single evaluation at zero.

At a paired node equal to $a$, the original columns become the triple $f(a),f'(a),f''(a)$; the divided-difference limit contributes the positive factor $1/2$. Lemma 60.2 makes this limit strictly nonzero. A singleton at $a$ requires just the ordinary double confluence. These facts prove all required $h$ determinants, also at crossings, rather than merely away from $a$.

There is a strictly one-signed function in the span of the $h_j$. If the compactified system has a nonempty zero-age cosine block, use $f(u)=T_1(1-u/D)$, whose divided difference is $-1/D$. Otherwise use a finite positive Neumann-heat value row. Its mass-plus-paired determinant in Theorem 51.1 gives $f'(u)<0$ at positive interior rates, so its divided difference from $a$ is strictly negative on $[0,L]$. Continuity, including the value at $a$, bounds its negative away from zero. Its fixed moment bounds $\sum_i v_i$ above on every positive solution of (60.2).

The Jacobian of (60.2) in alternating weight/rate coordinates has full rank $2n-1$: deleting any one rate column leaves $n$ value columns and $n-1$ positively weighted derivative columns, whose determinant is strict. The deleted rate columns all have the same parity. Their cofactor tangent coordinates therefore have the same strict sign. Parameterize the analytic fibre by its least free rate $s=u_1$, and decrease $s$. Every other free rate decreases with it. All rates have limits in $[0,u_n^{\rm initial}]$ at a left endpoint, and the positive $v$ weights have bounded total mass.

No collision or lost weight can occur at that endpoint. Indeed such an event leaves a limiting positive measure with $r\le n-1$ distinct support points. If none is zero, use $2r+1\le2n-1$ selector-prefix $h$ tests to form the determinant with double zeros at those $r$ nodes and a variable evaluation column. It has one strict sign at every other point of $[0,L]$, by the strict $h$ determinants. If zero is in the support, use its single evaluation zero and double zeros at the other $r-1$ nodes; this uses $2r\le2n-1$ tests and is strictly one-signed on positive points outside the support. In either case choose the sign positive. The zero-support case uses just a one-signed $h$ test. The limiting measure integrates the selector to zero, whereas the original $n$-node positive auxiliary measure integrates it strictly positively, since at least one of its nodes is outside the smaller support. This contradicts equality of all the fixed moments. The argument applies to every convergent subsequence of weights.

Thus limiting nodes are distinct and all limiting weights are positive. Their weight vector is unique by a strict evaluation minor, so the weights themselves converge. A positive left endpoint extends by the analytic implicit function theorem, using the minor with the $s$ derivative deleted. Crossings of $a$ cause no obstruction, by the strict divided-difference determinants above. Hence continuation reaches $s=0$, with $v_1(0)>0$ and all other nodes distinct and positive. At this endpoint the same implicit minor is strict, since zero is only a value column. It extends the auxiliary solution analytically through $s=0$.

Equation (60.3) now has the simple pole $-v_1(0)/(as)$. If the target were constant on any neighborhood of the original physical fibre, the real analytic identity theorem on this connected continued auxiliary fibre would extend that identity to $s>0$ arbitrarily close to zero, contradicting the pole. The fastest free rate is also a valid local coordinate, because its cofactor is nonzero. This proves the assertion at every original separated positive law. Only the original neighborhood is asserted physical; the auxiliary continuation is solely a proof against a local analytic identity. $\square$

**Lemma 60.4 (Odd derivative-column orbital tilt).** Let $l=2p+1\ge1$, let $a_1<\cdots<a_p<u$ range in a compact positive separated chart, and let $t_1<\cdots<t_l$ be arbitrary distinct finite ages with $t=t_1\ge1$. Put $\tau_k=t_k-t$ and $f_z=(e^{-t_kz})_k$. Define
$$
A_0=[f_{a_1},f'_{a_1},\ldots,f_{a_p},f'_{a_p},f_u],\qquad
A_1=[f_{a_1},f'_{a_1},\ldots,f_{a_p},f'_{a_p},f'_u].
$$
For the unitary orbit of dimension $l$, set $b=(a_1,a_1,\ldots,a_p,a_p,u)$, let $\mathbb P_b$ be the exponential tilt of Lemma 59.1, and use $L$ for the singleton coordinate. Set
$$
G=t+X_L,\quad \gamma=\mathbb E_bG,\quad
\frac{d\mathbb P_*}{d\mathbb P_b}=\frac G\gamma,
\quad \sigma_j=1+\mathbb E_*X_{2j-1}=1+\mathbb E_*X_{2j},
\quad \sigma_u=\gamma.
$$
For sufficiently large $t$, uniformly over every spread and spacing of the ages, $A_1$ is invertible. Its interpolation coefficients, defined by
$$
f_z=\sum_{j=1}^p[V_j(z)f_{a_j}+W_j(z)f'_{a_j}]+S(z)f'_u,
$$
satisfy, for $k=0,1$,
$$
|V_j^{(k)}(z)|+\sigma_j|W_j^{(k)}(z)|
 \le C(1+t)^N(1+z)^N e^{-t(z-a_j)},\qquad z\ge u, \tag{60.4}
$$
$$
\gamma|S^{(k)}(z)|\le C(1+t)^N(1+z)^N e^{-t(z-u)},
 \qquad z\ge u+g, \tag{60.5}
$$
for any fixed gap $g>0$. At coincidence $|\gamma S(u)|\le C$. In the unscaled basis the coefficient of $f'_u$ in the interpolation of $f'_u$ is $S'(u)=1$. This is the derivative of the coefficient function $S$ at $u$. The value $S(u)$ instead interpolates the probe column $f_u$. Moreover
$$
\frac{\det A_1}{\det A_0}=-\gamma+h_0,
\qquad h_0=2\sum_{j=1}^p\frac1{u-a_j},
\qquad \mathbb E_*X_L\le C\gamma. \tag{60.6}
$$
Empty pair lists are allowed.

*Proof.* Apply the HCIZ identity (59.5), now in odd dimension, confluent at the $p$ pairs. Up to its fixed orientation,
$$
\det A_0=C(\tau)e^{-t(2\sum_j a_j+u)}
 \prod_{i<j}(a_j-a_i)^4\prod_j(u-a_j)^2 Z(b).
$$
Only the last column depends on $u$. Differentiation gives the first identity of (60.6). Here $h_0$ is uniformly bounded and $\gamma\ge t$, so $|\det A_1/\det A_0|=\gamma(1-h_0/\gamma)$, with the last factor $1+O(1/t)$ bounded away from zero. In particular the positive orbital factor for the absolute determinant can be written
$$
Z_\gamma(b)=\mathbb E[G e^{-\sum_i b_iX_i}],
$$
with the same exponential and Vandermonde factors as $A_0$, and the endpoint correction $1-h_0/\gamma$.

The Gelfand–Tsetlin polytope proof in Lemma 59.1 applies after multiplying its log-concave density by the positive affine function $G$. Indeed $\log G$ is concave on that polytope. Each marginal under $\mathbb P_*$ is log-concave. Also $X_L$, and hence $G$, is unchanged when the basis of an equal-exponent pair is rotated, with its two-dimensional subspace and all other columns fixed. The uniform conditional pair law used in (59.9) is therefore unchanged. Consequently (59.8)–(59.9) give
$$
\sigma_j\mathbb E_*[X_J^k e^{-dX_J}]\le C_g,
\qquad
\mathbb E_*[X_KX_J^k e^{-dX_J}]\le C_g,
\quad d\ge g,\quad k=0,1, \tag{60.7}
$$
where $(J,K)$ is an equal pair. These estimates have no dependence on $\max\tau_k$.

The original marginal $X_L$ under $\mathbb P_b$ is nonnegative and log-concave. The median survival estimate in the proof of (59.7), together with $\mathbb E_bX_L\ge M/2$, yields
$$
\mathbb E_bX_L^2=2\int_0^\infty x\,\mathbb P_b(X_L>x)\,dx
 \le C(\mathbb E_bX_L)^2.
$$
The deterministic and zero cases satisfy the same bound directly. Thus
$$
\mathbb E_*X_L
 =\frac{t\mathbb E_bX_L+\mathbb E_bX_L^2}{t+\mathbb E_bX_L}
 \le C\gamma,
$$
proving the other assertion of (60.6).

For clarity, derive the paired interpolation estimate before taking any coincidence. Replace pair $j$ of $A_0$ by $(f_v,f_z)$. Its determinant divided by $\det A_0$ equals
$$
e^{-t(z+v-2a_j)}p_j(z,v,u)
 \mathbb E_b e^{-(z-a_j)X_J-(v-a_j)X_K}, \tag{60.8}
$$
where
$$
p_j(z,v,u)=(z-v)
 \prod_{i\ne j}\left[\frac{(z-a_i)(v-a_i)}{(a_j-a_i)^2}\right]^2
 \frac{(z-u)(v-u)}{(a_j-u)^2}.
$$
This is the exact Vandermonde ratio. All its spectral denominators are uniformly separated from zero. To replace $A_0$ by $A_1$, differentiate the numerator determinant in $u$, holding $z,v$ fixed. Differentiating its unnormalized orbital exponential inserts $-G$; differentiating its Vandermonde gives $\partial_up_j+h_0p_j$. With $I=e^{-(z-a_j)X_J-(v-a_j)X_K}$, the resulting determinant ratio to $\det A_1$ is exactly
$$
e^{-t(z+v-2a_j)}
 \frac{\mathbb E_b[(\partial_up_j+h_0p_j-Gp_j)I]}{h_0-\gamma}. \tag{60.9}
$$
At $v=a_j$ this is $W_j(z)$; its negative $v$ derivative there is $V_j(z)$. Differentiation in $v$ inserts $t+X_K$ in addition to polynomial derivatives, and differentiation in $z$ inserts $t+X_J$. The $G$ term in (60.9) is evaluated under $\mathbb P_*$ after cancellation of $\gamma$. For every nonnegative integrand $H$, the remaining terms obey
$$
\gamma^{-1}\mathbb E_bH\le t^{-1}\mathbb E_*H.
$$
Use (60.7) for the resulting $1,X_J,X_K,X_JX_K$ factors. On $z\ge u$, the gap $z-a_j$ is uniformly positive. The polynomial factors and all required mixed derivatives have a fixed polynomial bound in $1+z$. This proves (60.4). In particular $z-u$ is a numerator factor throughout (60.8)–(60.9): differentiating at fixed $z$ before setting $z=u$ produces no reciprocal $z-u$. Thus the bound is valid at the coincidence, not just beyond it.

Cramer's rule at the singleton gives the exact formula
$$
S(z)=\frac{e^{-t(z-u)}p_L(z)\,
 \mathbb E_b e^{-(z-u)X_L}}{h_0-\gamma},
\qquad p_L(z)=\prod_j\left(\frac{z-a_j}{u-a_j}\right)^2. \tag{60.10}
$$
For $z-u\ge g$, use $xe^{-gx}\le C_g$ to bound its first derivative; its other factors are polynomially bounded. Since $\gamma/|h_0-\gamma|\le C$, this proves (60.5). At $z=u$, $p_L(u)=1$ and $S(u)=(h_0-\gamma)^{-1}$. Since $p_L'(u)=h_0$, differentiation of the formula gives $S'(u)=(h_0-t-\mathbb E_b X_L)/(h_0-\gamma)=1$. In the scaled coordinates the row is $\gamma S$ and the selected rate column uses $f'_u/\gamma$, so the selected unweighted derivative entry is still one. The interpolation of $f_u$ has singleton entry $\gamma/(h_0-\gamma)$, proving the coincident bound. Differentiating the defining interpolation identity at $z=u$ simply gives the selected $f'_u$ column. All identities extend analytically across reordered replacement slots by the determinant formulas. $\square$

**Proposition 60.5 (Uniform local determinant comparison and target oscillation).** Fix a sufficiently small separated physical box $B$, a closed concentric inner box $A$ with positive prior mass, and a slightly enlarged box $B^+$ strictly inside the same positive chart. They can be fixed independently of every design. Use the physical coordinates
$$
y=(w_1,\ldots,w_{q-1},\lambda_1,\ldots,\lambda_{q-1}),
\qquad r=\lambda_q,\qquad w_q=1-\sum_{i<q}w_i.
$$
Let $R>0$ be the width of the $r$ interval of $B$. For every list of $m=2q-2$ distinct strictly positive finite ages, let $F$ be its actual scalar observation map and write
$$
d_F(\vartheta)=|\det\partial_yF(\vartheta)|.
$$
There exist $K<\infty$ and $\omega>0$, independent of the age list and the hit point, such that every point of $A$ has a closed nondegenerate fibre interval $J$ through its $r$ coordinate, whose graph stays in $B$, and on which
$$
\frac{d_F(s)}{d_F(s')}\le K\quad(s,s'\in J),\qquad
\int_J\!\int_J|Q(s)-Q(s')|\,ds\,ds'\ge\omega. \tag{60.11}
$$
The interval is allowed to depend on the design and point. Determinants at distant components of the fibre are not compared.

*Proof.* Fix the physical family exactly as in (59.13):
$$
F_k=\sum_{i=1}^q w_i\Phi^D_{t_k}(\lambda_i),\qquad
Q=Q_0+\kappa\sum_{i=1}^q\frac{w_i}{\lambda_i},\quad \kappa>0.
$$
Choose finite compatible $D$ and a separated interior chart with $0<\lambda_i<L<D/2$, positive weight margins, and positive network conductances, then choose $B,A,B^+$. The unit-edge and loop construction, fixed total capacity, scalar/full-matrix equivalence and vanishing balanced static correction are already proved in Theorem 50.1 and (59.13). No subsequent choice ties these rates or this chart to a bounded-age cutoff.

At every physical point the pivot $\partial_yF$ is nonsingular by Theorem 51.1: restoring the mass equation gives all $q$ value columns and the $q-1$ derivative columns except that of $r$, each multiplied by a positive weight. At fixed $r$, the map in $y$ is globally injective on $B^+$. Two laws there share their fastest node, so their union has at most $2q-1$ nodes. Mass and the appropriate number of distinct actual heat rows separate that union by Theorem 51.1 and the periodization identity in Theorem 51.2. Their signed difference is zero, and ordered positive atoms identify their physical coordinates. This is the fixed-$r$ argument used in §59, and does not require late ages.

Suppose (60.11) failed uniformly. For each integer $n$ choose a design and a hit point $\vartheta_n\in A$ for which no interval has both comparison constant $n$ and oscillation at least $1/n$. Sort each design only for analysis. Pass to a subsequence along which all ages converge in $[0,\infty]$ and $\vartheta_n\to\vartheta_*\in A$. Let $l$ ages tend to infinity, and $e=m-l$ remain bounded. If $l>0$, let $t_n$ be the least of these late ages, so $t_n\to\infty$; no restriction is put on their relative divergence. The $e$ early ages lie in some finite window along this subsequence, with arbitrary zero limits and finite clusters.

The proof of Theorem 55.1 supplies design-only invertible early row changes, with mass separate, whose tests converge in $C^2$ on a common spectral compact interval to a mixed finite-Neumann-age/cosine system. Its selector prefixes are precisely those described there: initial consecutive positive cosine degrees with mass, then consecutive finite-age prefixes. Constants may depend on this subsequential limit. We have not chosen a common early cutoff in advance.

If $l=0$, the full normalized $y$ pivot converges near $\vartheta_*$ to an invertible pivot. All rate-deleted minors are strict by §55, so the fastest rate is as valid a local fibre coordinate as the least rate used in that section. The implicit graphs through $\vartheta_n$ converge on a fixed small $r$ interval to the graph through $\vartheta_*$. The target on the limiting graph is analytic and locally nonconstant by the pole continuation of §55 and Corollary 51.3. The normalized determinants are bounded above and away from zero there. Their row factors depend only on the design, so the same pairwise comparison holds for the raw determinants. This proves the required subsequential local property in this case.

For $l>0$ put $a_i=\alpha(\lambda_i)$, with the principal exponent $\alpha$ in (59.13). All principal rates are uniformly separated, $\alpha'$ is bounded above and away from zero, and all nonprincipal images lie uniformly above $a_q$. We record the block estimates, including their determinant transfer, to handle both parities.

If $l=2p$, select the first $p$ pairs of late slots $(w_i,a_i)$. Use the interpolating rows of Lemma 59.1 on just these $l$ late ages, scaled by $\sigma_i=1+\mathbb E_bX_i$, and the pointwise differential slots $dw_i,\sigma_i da_i$. The selected principal late block is diagonal, with entries $1$ on weight slots and $w_i$ on derivative slots. Every late column on the remaining atoms, every fast mass compensation, and every image correction is
$$
O(\varepsilon_n),\qquad
\varepsilon_n=C(1+t_n)^N e^{-ct_n}\longrightarrow0. \tag{60.12}
$$
Here and below constants are uniform on a fixed neighborhood of $\vartheta_*$ and independent of all late-age spacings. Indeed (59.3) gives the principal spectral gaps; for images the split
$$
e^{-t_n(\beta-a_i)}\le e^{-ct_n/2}e^{-(\beta-a_i)/2}
$$
and quadratic image growth give a uniformly summable Gaussian tail after every required polynomial chain factor, exactly as in the proof of (59.15). Dividing rate columns by $\sigma_i\ge1$ cannot worsen this estimate.

Freeze those first $p$ physical pairs for the reduced early equations. The remaining $N=q-p$ atoms have fixed positive total mass and $e=2N-2$ early rows. Delete the derivative at $r$ from their mass-augmented Jacobian. The result is a strict square minor of the compactified early system. Let $C_n$ be its mass-eliminated early pivot; on a fixed small neighborhood $C_n\to C_\infty$ uniformly, with $C_\infty$ invertible. All early entries in the selected late slots are bounded, since their differential rate scaling only divides by $\sigma_i$. The coupled normalized matrix consequently has the form
$$
\begin{pmatrix}A+O(\varepsilon_n)&O(\varepsilon_n)\\ B_n&C_n\end{pmatrix},
$$
with bounded $B_n$ and a uniformly invertible diagonal $A$. Schur complementation proves that residual velocities in the exact fibre with $r$ free are bounded and converge uniformly to those of the reduced early fibre, while
$$
|w_i'|+\sigma_i|a_i'|=O(\varepsilon_n),\quad i\le p. \tag{60.13}
$$
A prime here and henceforth means differentiation along the fibre in $r$, with every observed age fixed. The limiting target is locally nonconstant by §55 applied to the residual mass-normalized atoms. If $N=1$, it is instead the strictly monotone contribution of its positive mass divided by $r$.

For determinant comparison let $\Delta_L$ be the absolute raw principal selected late determinant in physical coordinates. The same row transforms and differential scalings applied to this principal block and the actual block cancel in their determinant quotient, as in (59.18). Hence
$$
d_F=c_n\Delta_L\,|\det(C_n+O(\varepsilon_n))|[1+O(\varepsilon_n)], \tag{60.14}
$$
where $c_n>0$ depends only on the early row change and the design. The early determinant is bounded above and away from zero; when $e=0$ it equals one. The HCIZ product for $\Delta_L$ includes its true weight and $\alpha'$ factors. Its orbital logarithmic derivative is $-2\sum_{i\le p}\mathbb E_bX_i\,a_i'$, bounded by (60.13), and its common exponential costs $O(t_n\varepsilon_n)$. Separation and positive weight margins bound all other logarithmic derivatives. Thus the principal late determinant has bounded pairwise ratios on every local segment of bounded $r$ length. No derivative of a pointwise row change or scaling is taken.

If $l=2p+1$, select the first $p$ pairs and the exponent $u=a_{p+1}$, leaving the weight of this anchored atom in the residual early coordinates. There are $N=q-p\ge2$ residual atoms, fixed positive residual mass, and $e=2N-3$ early rows. Freeze the pairs and $u$ in the reduced problem. Its early $r$-deleted pivot $C_n$ is strict: after restoring mass it has all $N$ value columns and derivative columns at all residual nodes except the anchor and $r$. Again $C_n$ converges locally to an invertible pivot. The limiting residual target is locally nonconstant by Lemma 60.3, with residual mass rescaled; the selected first $p$ atoms contribute just a constant.

For the selected late block use $A_1$ of Lemma 60.4, rows scaled by $\sigma_i$ and $\gamma$ on its derivative coefficients, and differential slots $dw_i,\sigma_i da_i,\gamma du$. Its principal block is diagonal with the positive physical weights on derivative slots. Equations (60.4)–(60.5) and the same Gaussian tail estimate give (60.12) for every image and every residual principal node strictly above $u$. The residual anchor weight column is the one exception: its singleton entry is $O(1)$, by (60.10) at $z=u$, while its paired entries are $O(\varepsilon_n)$. Its compensation at $a_q$ is small. This exception must be retained.

The early block sees the singleton differential slot with coefficient $O(1/\gamma)=O(1/t_n)$. In the Schur product the bounded exceptional residual column therefore costs only $O(1/t_n)$; its paired components cost $O(\varepsilon_n)$. The residual Schur complement is
$$
C_n+O(1/t_n)+O(\varepsilon_n).
$$
Solving the full tangent system gives bounded residual velocities converging uniformly to the reduced anchored early vector field, and
$$
|w_i'|+\sigma_i|a_i'|=O(\varepsilon_n)\ (i\le p),
\qquad \gamma|u'|=O(1). \tag{60.15}
$$
In particular all selected physical rates and weights converge to constants along a fixed local interval, whereas the unselected anchor weight may move with bounded speed. These conclusions require early-pivot invertibility, not a nonzero derivative of the static target.

The counterpart of (60.14) is
$$
d_F=c_n\Delta_L\,
 |\det(C_n+O(1/t_n)+O(\varepsilon_n))|[1+O(\varepsilon_n)]. \tag{60.16}
$$
Now $\Delta_L$ is the raw principal determinant of the paired slots and the singleton derivative, including $w_{p+1}\alpha'(\lambda_{p+1})$. By Lemma 60.4 it is its positive weight/chain factors times
$$
C(\tau)e^{-t_n(2\sum_{i\le p}a_i+u)}
 \prod_{i<j\le p}(a_j-a_i)^4\prod_{i\le p}(u-a_i)^2
 Z_\gamma(b)\,(1-h_0/\gamma).
$$
Holding ages fixed, $G=t_n+X_L$ is independent of the exponents. Therefore
$$
\frac{d}{dr}\log Z_\gamma
 =-2\sum_{i\le p}\mathbb E_*X_i\,a_i'
   -\mathbb E_*X_L\,u'. \tag{60.17}
$$
Equations (60.6) and (60.15) bound this by $O(1)$. The common exponential contributes $O(t_n\varepsilon_n)+O(t_n/\gamma)=O(1)$, and all separated Vandermonde, positive weight and chain factors have bounded logarithmic drift. The correction $1-h_0/\gamma=1+O(1/t_n)$ is compared at the two endpoints; its derivative need not be bounded. Hence $\Delta_L$, and by (60.16) the full raw determinant, have a common finite pairwise comparison constant on the local segments under consideration. The case $p=0$ is included; then there are no paired drift terms.

Complete the sequential compactness argument as follows. In either late parity, the exact implicit fibre vector fields in physical coordinates converge uniformly on a fixed neighborhood of $\vartheta_*$ to the reduced early vector field with selected late coordinates frozen. They also have a common finite speed bound there. The reduced field is smooth. A sufficiently short fixed $r$ interval about $r_*=\lambda_q(\vartheta_*)$ keeps its limiting graph in the interior of $B$. For all sufficiently large $n$, it contains the $r$ coordinate of $\vartheta_n$, and the exact graphs through those points exist throughout a slightly shortened common closed interval $J$ and remain in $B$. To justify this without differentiating the orbital scalings, solve the smooth raw implicit tangent ODE; compare its integral equation with the limiting smooth field. Uniform convergence of fields, the Lipschitz bound for the limiting field and Gronwall give uniform graph convergence. A premature endpoint in the fixed neighborhood would extend by the nonsingular raw pivot. The same reasoning is ordinary implicit-function convergence when $l=0$.

On $J$ the targets converge uniformly to the target on the limiting analytic fibre. That target is nonconstant in every neighborhood of the starting point, by §55 in the even and no-late cases and Lemma 60.3 in the odd case. Thus
$$
\int_J\!\int_J|Q_\infty(s)-Q_\infty(s')|\,ds\,ds'>0.
$$
Uniform convergence gives a common positive lower bound $\omega_*$ for these integrals along the subsequence. The local determinant comparisons just proved give a common $K_*<\infty$ on the same interval. For large $n$, $K_*\le n$ and $\omega_*\ge1/n$, contradicting the defining failure of the designs and hit points. This proves universal $K,\omega$ on the original fixed boxes. Different subsequences may have different early cutoffs and neighborhood sizes; only their existence is used in this contradiction. All possible early/late counts and relative rates of divergence have been included. $\square$

**Lemma 60.6 (Local intervals give a conditional mass bound).** Suppose a uniform physical-coordinate prior on $B$ has a submersion $F:B\to\mathbb R^{2q-2}$ with a nonsingular $y$ pivot, at most one fibre point at every $r$, and the local property (60.11) through every point of $A$. At almost every conditioned fibre, for every fixed real estimate $v$,
$$
\mathbb E[|Q-v|\mid F]
 \ge\frac{\omega}{2R^2K}\,\mathbb P(A\mid F). \tag{60.18}
$$
The same statement holds conditional on any causal transcript and seed for which the frozen coarea law is that of §§53 and 59.

*Proof.* Let $S$ be the measurable set of $r$ coordinates of the conditional support, and write $d(r)=d_F(y(r),r)>0$. The graph/coarea identity (59.23) gives conditional density
$$
\frac{d(r)^{-1}}Z\,dr,\qquad
Z=\int_S d(s)^{-1}\,ds,
$$
with $0<Z<\infty$ on the almost-sure set where this disintegration is defined. Let $S_A$ denote the $r$ coordinates whose points lie in $A$, and put
$$
N=\int_S|Q(s)-v|\,d(s)^{-1}\,ds.
$$
For each $r\in S_A$, choose just for this point an interval $J$ in (60.11). All its graph points belong to this same fibre and $|J|\le R$. The triangle inequality implies
$$
\omega\le\int_J\!\int_J|Q(s)-Q(s')|\,ds\,ds'
 \le2R\int_J|Q(s)-v|\,ds.
$$
Since $d(s)\le Kd(r)$ on $J$,
$$
N\ge\frac{\omega}{2RK}\,d(r)^{-1}\qquad(r\in S_A). \tag{60.19}
$$
This pointwise inference requires no measurable choice of intervals. Integrating (60.19) over $S_A$ and using $|S_A|\le R$ gives
$$
R N\ge |S_A|N\ge\frac{\omega}{2RK}\int_{S_A}d(r)^{-1}\,dr.
$$
Division by $RZ$ proves (60.18). If $S_A$ has zero Lebesgue measure its conditional mass is zero, so the assertion is immediate; infinite $N$ is also harmless. No connectedness of $S$, lower bound on its posterior density, or determinant comparison between distinct components was used. $\square$

*Proof of Theorem 60.1.* Use the fixed physical boxes of Proposition 60.5 and the uniform prior on $B$. Fix the private seed. Cache repeated exact requests and pad after any stop to $m=2q-2$ distinct positive finite ages using the first unused ages in a fixed countable list. Retain the original estimate, which ignores the padding. Every frozen distinct prefix is a submersion by Theorem 51.1, restoring mass and selecting a permitted value/derivative minor, as in the proof of Theorem 53.1.

Apply the measurable sequential coarea construction of Theorem 53.1 and the proof of Theorem 59.2, specifically (59.22)–(59.23), to the raw actual replies. At a reached history, the next selected age is a constant on the current slice. The Gram identity (59.22) telescopes the successive reciprocal tangential Jacobians to that of the final frozen map. The joint implicit-coordinate charts in physical parameters and distinct age lists provide measurable conditional kernels even for discontinuous Borel age rules. Thus no derivative of a policy or selected age is taken. The heat family is smooth for every finite positive age, which is all that this construction requires; no compact global age domain is needed.

There is no extra selection factor on the final fixed-age fibre. Every point giving those same frozen replies reproduces, inductively, every chosen age, cached reply, stop and padding choice. The final conditional law is therefore precisely the raw fixed-fibre law used in Lemma 60.6, after the full-matrix/scalar equivalence of (59.13). Global fixed-$r$ injectivity from Proposition 60.5 makes its support a single-valued graph over a measurable subset $S$, without requiring $S$ to be one interval. Sorting the ages in the compactness proof merely permuted rows and did not alter the actual query order.

For the estimate fixed by the completed transcript $\mathcal T_{\rm pad}$ and seed $U$, Lemma 60.6 gives
$$
\mathbb E[|Q-\widehat Q|\mid\mathcal T_{\rm pad},U]
 \ge\frac{\omega}{2R^2K}\,
       \mathbb P(\vartheta\in A\mid\mathcal T_{\rm pad},U).
$$
Average this inequality and then the seed. The tower property yields (60.1) with the definite policy-independent constant
$$
c_B=\pi(A)\frac{\omega}{2R^2K}>0. \tag{60.20}
$$
The normalization uses the full prior box $B$. The lower bound averages the conditional mass in the inner box $A$.

For additive noise, an exact-query policy draws the noise independently of the unknown parameter and simulates the noisy policy, as at the end of the proof of Theorem 59.2. At repeated ages it reuses only the exact matrix, adding fresh synthetic noise whenever the original experiment calls for it. Include the seed and all synthetic draws in the independent auxiliary seed and pad afterwards. The simulated transcript and estimate have exactly the noisy experiment's law, so (60.20) still applies. For $q=1$, choose a nondegenerate compact positive rate interval; $Q_0+\kappa/\lambda_1$ is strictly monotone and has positive optimal zero-query absolute risk.

Finally, Theorem 51.2 recovers the full centered law and static response from any $2q-1$ distinct positive exact heat ages on this same physical family. Together with (60.1) this gives the matching $2q-1$ count. The proof retains all physical images. Analytic continuation to the divided-difference pole supplies local nonconstancy even at stationary points of the static target. $\square$

This extends the general-$q$ all-late risk theorem of §59 to all strictly positive finite causal ages on one fixed physical prior, while retaining the exact-recovery threshold of §51. An independent analytic audit verified the mixed-block determinant estimates, anchored continuation, and local conditional-mass inequality. Lean formalization remains open.

## 追加锚（本行以下为增补区）

## 61. Positive networks with fixed calibration and fixed spectral gap

**Theorem 61.1 (Arbitrary contact at a fixed physical calibration).** Fix
an integer $m\ge1$, and put $d=m+1$, $q=m+2$, $n=m+4$, and
$\gamma=1-1/(4n)$. There is a two-port family of complete $n$-vertex
networks with unit mass at each vertex and conductances at least
$3/(4n)$. The family has exact spectral gap $\gamma$. Its full heat
matrix at age one has the same strictly positive entries for all
$0<\epsilon\le1/(8nd)$ and all fibre parameters
$|\theta|\le1/(2q)$. At fixed $\epsilon$, the difference between the
heat matrices with parameters $\pm\tau$, $0<\tau\le1/(2q)$, vanishes to
exact order $m$ at age one.

Proof. Set
$$
r=e^{-\epsilon},\quad \phi=q^{-1}\sum_{j=0}^d r^j,\quad
a=1+\log\phi,\quad \lambda_j=a+j\epsilon,\quad
p(x)=(x-1)(x-r)^m=\sum_{j=0}^d c_jx^j .
$$
With $S=2(1+r)^m$ the coefficients have
$\sum_j|c_j|=S$, by alternating signs, and $\sum_jc_j=0$. Thus
$w_j(\theta)=1/q+\theta c_j/S$ are positive weights summing to one.
On the $n$ vertices let $z$ be the normalized constant vector and $e$
the balanced port vector $(1,-1,0,\ldots,0)/\sqrt2$. Let $E$ be an
orthonormal frame with first column $e$ for the span of $e$ and the
hidden zero-sum subspace. The last centered unit vector $s$ has port
entries $\sqrt{q/(2n)}$ and hidden entries $-\sqrt{2/(qn)}$. Choose the
orthogonal Householder matrix $U_\theta$ taking the first coordinate
vector to the unit vector with entries $\sqrt{w_j(\theta)}$.
The conductance Laplacian is
$$
L_\theta=\gamma ss^T+
 E U_\theta\operatorname{diag}(\lambda_0,\ldots,\lambda_d)U_\theta^T E^T .
$$
Since $e^{-d\epsilon}\le\phi\le1$, all $\lambda_j$ are within
$d\epsilon$ of one and strictly greater than $\gamma$. The matrix has
zero row sums and differs from $I-zz^T$ in operator norm by
$1/(4n)$. Its off-diagonal entries are at most $-3/(4n)$, as required.

Write $J$ for physical insertion at the two ports, $O$ for the
two-by-two all-ones matrix, and $V$ for the orthogonal projector onto
the balanced port line. The spectral formula gives
$$
H_\theta(t)=J^Te^{-tL_\theta}J
 =\frac On+\frac q{2n}e^{-\gamma t}O+
 e^{-at}\sum_{j=0}^dw_j(\theta)e^{-j\epsilon t}V .
\tag{61.1}
$$
Its value at age one is $O/n+(q/(2n))e^{-\gamma}O+e^{-1}V$,
using $p(r)=0$ and $e^{-a}\phi=e^{-1}$. Its off-diagonal entries
are greater than $(1-e^{-1})/n$. The difference at $\pm\tau$ is
$h(t)V$, where
$$
h(t)=\frac{2\tau}{S}e^{-at}
 (e^{-\epsilon t}-1)(e^{-\epsilon t}-r)^m .
\tag{61.2}
$$
The first factor in parentheses is nonzero at age one and the second
has a simple zero there. This proves the stated contact order.

## 62. Static separation on the same positive fibre

**Theorem 62.1 (DC and static Kron separation).** For a balanced unit
port current, the static dissipation is
$Q_\theta=\sum_j w_j(\theta)/\lambda_j$. The static Kron matrix
is $V/Q_\theta$. With
$$
I_m=\int_0^\infty e^{-t}t(t-1)^m\,dt
    =\sum_{k=0}^m\binom mk(-1)^{m-k}(k+1)!>0 ,
$$
the dissipation gap is
$$
\Delta Q=Q_\tau-Q_{-\tau}
 =(-1)^{m+1}\tau 2^{-m}I_m\,\epsilon^{m+1}
    \bigl(1+O_m(\epsilon)\bigr).
\tag{62.1}
$$
The Kron difference is $-\Delta Q\,V/(Q_\tau Q_{-\tau})$.

Proof. Integrate the balanced component of (61.1) in $t$ to obtain
the pseudoinverse response on that line. Schur complementation of
the positive definite hidden block gives a symmetric two-port
matrix with kernel the constants and inverse eigenvalue $Q_\theta$
on the balanced line. Consequently the dissipation gap is
$\int_0^\infty h(t)\,dt$. The integral for $I_m$ is positive for
even $m$. For odd $m$, its positive part on $[1,\infty)$ is
$(m+2)m!/e$ and the absolute negative part is at most
$1/((m+1)(m+2))$.

For $b=0,1$ factor the exponential difference in (61.2) as
$-\epsilon(t-b)J_b(t)$, where
$$
J_b(t)=\int_0^1e^{-\epsilon[b+u(t-b)]}\,du .
$$
Then $h(t)=(-1)^{m+1}\tau 2^{-m}\epsilon^{m+1}
e^{-t} t(t-1)^m R_\epsilon(t)$, where
$R_\epsilon=(2^d/S)e^{(1-a)t}J_0J_1^m$.
For $t\ge0$ the $J_b$ lie in $(0,1]$,
$|J_0-1|\le\epsilon t$ and $|J_1-1|\le\epsilon(t+1)$.
Also $1\le2^d/S\le e^{m\epsilon}$ and $0\le1-a\le d\epsilon$.
A telescoping product bound gives
$$
|R_\epsilon-1|\le
 \epsilon e^{m\epsilon+d\epsilon t}(2dt+m+d).
$$
In the allowed range of $\epsilon$, the resulting integrated error
in (62.1) before division by $I_m$ is bounded by $\epsilon C_m'$,
where $C_m'=2\int_0^\infty e^{-t/2}t(t+1)^m(2dt+m+d)\,dt$.
In particular the sign in (62.1) holds when
$\epsilon\le\min(1/(8nd), I_m/(2C_m'))$.

## 63. Exact local causal Gaussian risk

**Theorem 63.1 (Optimal local testing and static estimation).** On the
known pair of Theorem 61.1, choose each heat age in
$[1-\rho,1+\rho]$ for $0<\rho\le1/2$. Each reply is the whole
symmetric heat matrix with fresh independent Gaussian noise of
variance $\sigma^2>0$ per Frobenius-orthonormal coordinate.
The fixed unknown label is chosen before the independent private
seed. With a hard cap $N$, allow arbitrary Borel causal age
choices, stopping and randomized decisions. Put
$$
A=\max\{|h(1-\rho)|,|h(1+\rho)|\}.
$$
The minimax testing error and the equally weighted Bayes error
both equal $e_N=\Phi(-\sqrt N A/(2\sigma))$, where $\Phi$ is the
standard Gaussian distribution function. The minimax expected
absolute error for $Q$ is $|\Delta Q|e_N$.

Proof. For $t\ne1$ in the window the logarithmic derivative of
$|h(t)|$ is
$$
-a+\frac{\epsilon}{e^{\epsilon t}-1}
   +\frac{m\epsilon}{e^{\epsilon(t-1)}-1}.
$$
On the left it is less than $-a+1/t-m/(1-t)<0$. On the right use
$e^x-1<2x$ for $0<x\le1/2$. This gives a positive derivative
since $m/[2(t-1)]\ge1\ge a$. Thus $A$ is the maximum absolute
signal in the window.

Let $X_i$ be independent scalars with distribution
$N(\ell A/2,\sigma^2)$ under label $\ell\in\{-1,1\}$. Simulate a
causal policy using its private seed. After it chooses age $t_i$,
write $v_i=h(t_i)/A$ and return
$$
\frac{H_\tau(t_i)+H_{-\tau}(t_i)}2+
 V\bigl(v_iX_i+\sigma\sqrt{1-v_i^2}G_i\bigr)+\sigma Z_i^\perp .
$$
Here $G_i$ and $Z_i^\perp$ are independent standard Gaussians on
the scalar line and the Frobenius orthogonal complement of $V$.
Since $\|V\|_F=1$, the conditional mean and covariance equal the
physical reply. Induction on the transcript, including the seed
and stopping time, proves equality in law. The scalar experiment
therefore gives a lower bound for all the permitted policies.
Its threshold test on $\sum_iX_i$ has both errors $e_N$.
Repeating an endpoint attaining $A$ supplies that scalar experiment
by projection, with known centering and sign. For absolute loss,
clip estimates to the interval between the two targets. The
posterior loss is affine there, so a Bayes estimate is the target
selected by the same threshold test. Its two risks coincide,
proving the minimax equality.

**Corollary 63.2 (Joint local and coalescent order).** Uniformly as
$\epsilon,\rho\to0$ with $m$ fixed,
$$
A=\frac{\tau}{2^m e}\epsilon^{m+1}\rho^m
  \bigl(1+O_m(\epsilon+\rho)\bigr).
$$
For $0<\alpha<1/2$, put $z_\alpha=\Phi^{-1}(1-\alpha)$. The minimal
query cap at error $\alpha$ is $\lceil4\sigma^2z_\alpha^2/A^2\rceil$.
When the quantity inside this ceiling diverges, the cap is
asymptotic to
$$
\frac{4e^2I_m^2\sigma^2 z_\alpha^2}{|\Delta Q|^2\rho^{2m}}.
$$

Proof. At both endpoints the expression for $R_\epsilon$ in
Theorem 62.1 gives $1+O_m(\epsilon)$ uniformly in the window, and
$e^{-t}t=e^{-1}(1+O(\rho))$. Apply Theorem 63.1 and (62.1).

## 64. Provenance and scope of the fixed-calibration family

The positive realization uses the coalescent fibre in
Zero-Net Control and Heat Spectral Inversion, §§19–20, and the
physical port readout and causal experiments in §§50–60 here.
The fixed age-one calibration, exact gap and local Gaussian
risk calculation use the same network pair. Theorem 63.1 is a
binary known-pair experiment. It gives a lower bound for larger
classes containing the pair. Its Gaussian covariance convention
is the identity in Frobenius-orthonormal coordinates.

The native Codex CLI proof used Theory
a4c448de386881d528d820b7f3c774fec2ceb82b, main
09fc31286a7ac791a9777f02bca7f1c99af95abd and Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. The replay checks the
finite coefficient identities and physical matrices, together
with high-precision diagnostics for the DC and Kron limits.
The estimates and causal simulation above establish the stated
continuum and policy quantifiers.

## 追加锚（本行以下为增补区）

## 65. Exact ground exchange in complete bipartite cross data

Let a connected labelled bipartite graph have vertex parts $\mathsf P,\mathsf Q$ and conductance block $C$. Each actual edge is a unit interval with conductivity $c_e>0$ and heat capacity density $\tau c_e$ for a common known $\tau>0$. Set the known vertex heat capacities to $M=\operatorname{diag}(m_i)>0$ and let $G=\operatorname{diag}(g_i)\succeq0$ be the unknown Robin grounds. Put $D=\operatorname{diag}(\sum_j c_{ij})$ and $T=\left(\begin{smallmatrix}0&C\\C^{\mathsf T}&0\end{smallmatrix}\right)$. Apply currents at one part and observe temperatures at the other with zero current on unused vertices.

**Theorem 65.1 (Classification of all-frequency cross fibres).**
The full calibrated cross impedance at positive shifts determines $C$. At fixed $C$ it determines $G$ except for exchanges of two distinct nonnegative normalized ground levels $a,b$ that are constant on the two parts, respectively. At fixed conductance and capacity, an exchange fibre exists exactly when $D=rM$ for some $r>0$. On the exchange fibre a calibrated diagonal measurement at any single vertex and any single positive shift separates the two profiles.

**Proof.**
The quadratic form on continuous edgewise $H^1$ functions is $\sum_e c_e\int|u_e'|^2+\sum_i g_i|u_i|^2$, in the heat norm given by the edge densities and vertex atoms. The domain is dense by interior approximations and narrow ramps at vertices. Trace continuity makes the form closed, and the embedding is compact. Its contraction under truncation gives positivity and passivity. With $z=\sqrt{\tau s}$, solving the positive-shift equation on each edge gives the conormal matrix $c_e\left(\begin{smallmatrix}\alpha&-\beta\\-\beta&\alpha\end{smallmatrix}\right)$ for $\alpha=z\coth z$ and $\beta=z\operatorname{csch}z$. Vertex balance therefore gives the exact resolvent on current and temperature ports,
$$
 R_g(s)=[sM+\alpha D+G-\beta T]^{-1}.
$$
Normalize by $M^{1/2}$ on both sides. Set $W=M_{\mathsf P}^{-1/2} C M_{\mathsf Q}^{-1/2}$ and $x_i=s+\alpha d_i/m_i+g_i/m_i$. On the cross block the leading term of the convergent Neumann series is $\beta W_{ij}/(x_ix_j)$, and the tail is $O(\beta^3s^{-4})$ as $s\to\infty$. Even-length terms vanish by bipartiteness. Thus $s^2/\beta$ times the normalized cross block converges to $W$, fixing $C$ and every degree $d_i$.

For two grounds giving identical data, let $r_i=d_i/m_i$, $u_i=g_i/m_i$, and $v_i=(g_i'-g_i)/m_i$. On each actual edge the same expansion gives $x_i'x_j'-x_ix_j=O(\beta^2)$. Its exact expression is
$$
 s(v_i+v_j)+\alpha(r_iv_j+r_jv_i)+u_iv_j+u_jv_i+v_iv_j .
$$
First division by $s$ gives $v_i=-v_j$, so connectedness makes $v_i=\xi$ on $\mathsf P$ and $v_j=-\xi$ on $\mathsf Q$. If $\xi\ne0$, division by $\alpha$ gives $r_i=r_j$, hence $D=rM$. The constant term then gives $u_j-u_i=\xi$ on every edge. Connectedness gives the two constant levels and their exchange.

Conversely set $h=s+r\alpha$ when the two levels are constant. The normalized cross inverse is $\beta Z^{-1}W$ with $Z=(h+a)(h+b)I-\beta^2WW^{\mathsf T}$, so exchanging $a,b$ preserves it. Positive definiteness follows from the resolvent form at $s>0$. The normalized self-block difference on $\mathsf P$ is $(b-a)Z^{-1}$, with the corresponding opposite-sign expression on $\mathsf Q$. Every inverse diagonal is strictly positive. Restoring the known capacity scaling gives the single-reading assertion. $\square$

**Proposition 65.2 (The same rank-two fixture at physical boundary tips).**
Take $C=\left(\begin{smallmatrix}1&1&1\\1&2&3\end{smallmatrix}\right)$, $M=\operatorname{diag}(3,6,2,3,4)$ and $g_+=(0,0,2,3,4)$, $g_-=(3,6,0,0,0)$. Attach one unit lead of conductivity $m_i$ from each core vertex to a named tip of capacity $m_i$, preserving the core capacity and ground and keeping all tip grounds zero. These two compact metric graphs have equal full cross heat, impedance and Dirichlet-to-Neumann data on the two sets of degree-one tips. The cross impedance has rank two at every positive shift. Either boundary experiment separates the pair with one self-entry at any chosen positive shift.

**Proof.**
Here $D=M$ and $WW^{\mathsf T}$ is similar to $M_{\mathsf P}^{-1}CM_{\mathsf Q}^{-1}C^{\mathsf T}$, whose trace is $25/24$ and determinant is $1/24$, giving its two positive eigenvalues $1,1/24$. Let $H_\pm(h)=hM+G_\pm-\beta T$. The full tipped matrix, in core and tip order, has diagonal blocks $H_\pm(s+2\alpha)$ and $kM$ for $k=s+\alpha$, and off-diagonal block $-\beta M$. The Dirichlet-to-Neumann matrix is $kM-\beta^2MH_\pm(s+2\alpha)^{-1}M$. If the convention excludes vertex storage, subtract the known shift term $sM$. The tip impedance is $k^{-1}M^{-1}+(\beta^2/k^2)H_\pm(s+2\alpha-\beta^2/k)^{-1}$. The algebraic cross formula and the self-block difference from Theorem 65.1 apply to both expressions. All positive-shift Schur complements are positive definite by the actual tipped form. At zero shift coercivity follows from the positive grounds and connectedness. With the positive tip masses the current injection map into the heat space is bounded. The impedance is the Laplace transform of its continuous semigroup kernel, so uniqueness also gives equality at all positive heat ages. $\square$

**Corollary 65.3 (Attained cross-only minimax floor).**
For the pair in Proposition 65.2, cross-only causal protocols with common observation noise have identical transcript laws, even for arbitrary observation budgets and full noiseless cross curves. Exact minimax squared error for the ground-count estimate is $1/4$, and for the ground vector it is $37/2$. For the grounded steady-flux nullity it is $1/4$.

**Proof.**
The two typed waveform responses coincide because their calibrated cross kernels coincide. Shared private randomness and observation-noise innovations therefore couple the entire causal transcript, since each next probe depends on the same recorded data. The two ground counts are three and two. For the steady-flux space, the tipped graph has $11$ edges and $10$ vertices and the extended incidence matrix adds one column at each positive ground. The connected edge incidence has rank nine and any ground column raises it to ten. Its kernel dimension is $11+k-10=1+k$, for ground count $k$, hence four and three. Under identical laws, squared-error risk for two possible target vectors is at least one quarter of their squared separation by the parallelogram identity, and the midpoint attains it. The ground-vector squared separation is $74$. $\square$

The cable form is the distributed positive heat model of this volume. The same exact matrices connect its off-diagonal boundary data to the ground counts and the steady-flux sector. The source comparisons for smooth manifolds with disjoint patches use different geometric hypotheses. [Daudé–Kamran–Nicoleau, arXiv:1701.09056v2](https://arxiv.org/abs/1701.09056v2) · [Daudé–Enciso–Helffer–Kamran–Nicoleau, arXiv:2606.29233v2](https://arxiv.org/abs/2606.29233v2)

## 追加锚（本行以下为增补区）

## 66. Ground exchange for arbitrary known cable lengths

Fix a finite simple connected labelled bipartite graph with a positive conductance $c_e$ and length $L_e$ on each actual edge. Keep the common $\tau>0$ and fixed positive vertex capacities $m_i$ of §65. The heat capacity density along edge $e$ is $\tau c_e$. Define the normalized incident conductance at each represented length by
$$
 r_i(L)=\frac1{m_i}\sum_{\substack{e\ni i\\L_e=L}}c_e .
$$

**Theorem 66.1 (Exact classification at fixed geometry and conductance).**
Two nonnegative ground profiles give identical complete calibrated cross impedance at positive shifts if and only if they agree, or the following conditions hold. For every length $L$, $r_i(L)$ is independent of the vertex. The normalized ground levels of the first profile are distinct constants $a,b$ on the two parts, and the second profile exchanges those constants. On every exchange fibre, a calibrated self-response at any fixed vertex and positive shift separates the profiles.

**Proof.**
With $z=\sqrt{\tau s}$, exact interval elimination and capacity normalization give the matrix
$$
 H(s)=\begin{pmatrix}A(s)&-W(s)\\-W(s)^{\mathsf T}&B(s)\end{pmatrix}.
$$
Its diagonal entry at $i$ is $s+g_i/m_i+\sum_L r_i(L)z\coth(zL)$. On each cross edge $ij$ the entry of $W$ is $c_{ij}z\operatorname{csch}(zL_{ij})/\sqrt{m_im_j}$. The normalized port resolvent is $H(s)^{-1}$.

Let a minimum spanning tree use the physical lengths. Every tree edge is strictly shorter than any distinct path connecting its endpoints. Indeed removing the edge gives a cut and every other edge crossing that cut has length at least that of the removed edge by minimality. A distinct simple path has such a crossing and at least one further edge of positive length. Any non-direct walk between those endpoints either contains a distinct simple path or contains a detour from the direct edge. Consequently every non-direct walk is longer than the direct edge by at least a positive number depending on that edge and the finite graph.

For the endpoints of a spanning-tree edge, the Neumann series of the inverse has leading cross term $W_{ij}/(A_iB_j)$, where $A_i,B_j$ are the diagonal entries. The remaining cross walks have at least three steps and their sum is $O(s^{-5/2}e^{-z(L_{ij}+\epsilon_{ij})})$ for some $\epsilon_{ij}>0$. Each step brings a factor bounded by a constant times $s^{-1/2}$ after one diagonal inverse, and its exponential factor is the heat attenuation for that edge. A geometric sum over the finitely branching graph proves the stated bound. Since the two profiles have the same $W$, equality of the cross entries implies $A_i'B_j'-A_iB_j=o(1)$ on every tree edge after division by the nonzero leading edge weight and clearing denominators. Each diagonal is $s+O(\sqrt s)$, so division by $s$ gives $v_i+v_j=0$ for the changes $v_i$ in normalized grounds. The tree is connected, hence the changes are a common $\delta$ on the first part and $-\delta$ on the second.

For nonzero $\delta$ put $J=\operatorname{diag}(I,-I)$ and $K=JH$. The shifted matrix is $JH'=K+\delta I$ and
$$
 (K^{-1}-(K+\delta I)^{-1})^{-1}=\delta^{-1}(K^2+\delta K).
$$
Both normalized impedances are symmetric, so equality of one cross block of $H^{-1},H'^{-1}$ gives equality of both. Since $K^{-1}=H^{-1}J$, the equality is equivalent to block diagonality of the left side of the displayed identity. The off-diagonal blocks of $K^2+\delta K$ are $-AW+WB-\delta W$ and its negative transpose. Thus at every positive shift and for every edge the equality is exactly $B_j-A_i=\delta$ once the opposite shifts are known.

The difference of the diagonal entries on an edge has the form
$$
 \sum_L(r_j(L)-r_i(L))z\coth(zL)+g_j/m_j-g_i/m_i .
$$
Dividing its equality to $\delta$ by $z$ at infinity first shows the sum of the length coefficients is zero. Letting $z$ tend to infinity then shows the constant ground difference is $\delta$. If some length coefficient remains nonzero, take the smallest such $L$. Subtracting the common value one of $\coth(zL)$ and multiplying by $e^{2zL}$ forces twice that coefficient to vanish. The other terms vanish because their lengths are larger. Thus all length coefficients agree across every edge, and the normalized grounds are constant on each part with the indicated exchange. Conversely, these conditions give $B_j-A_i=\delta$ on every edge at every shift. The same block identity proves cross equality. The diagonal shifts are now $h(s)+a$ and $h(s)+b$ for a common scalar $h(s)$, so the positive self-block difference of §65 applies. $\square$

For instance, give the three perfect matchings of $K_{3,3}$ lengths $1,4/3,5/3$ with unit vertex capacities and conductances. Each vertex has normalized incident conductance one at each of those lengths. Distinct partwise positive grounds therefore give two physical systems with exactly identical complete cross data. The result uses the known distributed cable geometry and conductance. Section 65 separately recovers conductance from the data in its equal-length setting.

## 追加锚（本行以下为增补区）

## 67. Recovering distributed cross cables with unknown thermal lengths

Let every vertex of a finite connected labelled bipartite multigraph belong to a measured part, denoted $\mathsf P$ or $\mathsf Q$. The vertex heat capacities $m_i>0$ and absolute port calibrations are given. On an edge $e$ of positive physical length $L_e$, take positive constant conductivity $\kappa_e$ and heat capacity density $\mu_e$. Set
$$
 a_e=\sqrt{\kappa_e\mu_e},\qquad b_e=L_e\sqrt{\mu_e/\kappa_e}.
$$
Here $a_e$ is thermal effusivity in the one-dimensional cable model and $b_e$ is thermal length. At each endpoint pair, combine parallel edges of equal thermal length by summing their effusivities. Write $a_{ij}(b)$ for the resulting sum at length $b$, with value zero when absent, and $u_i=g_i/m_i$ for the normalized nonnegative Robin ground.

**Theorem 67.1 (Full calibrated cross identification and exact ambiguity).**
The complete calibrated cross impedance at positive shifts determines all the nonzero aggregate coefficients $a_{ij}(b)$ and their lengths, including the support on named endpoint pairs. At fixed aggregate data the only nontrivial ground ambiguity is exchange of two distinct constant levels of $u_i$ between the parts, and it occurs precisely when
$$
 r_i(b)=m_i^{-1}\sum_{j}a_{ij}(b)
$$
is independent of the vertex for every represented thermal length $b$. A single calibrated self-response at any fixed vertex and any fixed positive shift separates the two grounds. In the simple graph with a known common ratio $\mu_e/\kappa_e$, the cross data recover both physical length and conductivity on each edge. Parallel cables of the same thermal length are determined up to their positive effusivity splitting.

**Proof.**
The form and bounded vertex injection maps of §65 apply with these edge densities and lengths. Put $z=\sqrt{s}$ and normalize the vertex impedance by multiplication by $M^{1/2}$ on both sides. The section equation $\kappa_e u''=s\mu_e u$ yields the exact normalized inverse-impedance matrix $H(z)$ with diagonal
$$
 z^2+u_i+z\sum_b r_i(b)\coth(bz)
$$
and off-diagonal, on the cross part,
$$
 -\frac{z}{\sqrt{m_i m_j}}\sum_b a_{ij}(b)\operatorname{csch}(bz).
$$
These coefficients follow from the actual interval conormal map, so the positive-shift matrices are positive definite even when all grounds vanish.

To compare two systems, take the finite union of their represented lengths and introduce one variable $x_b$ for each. Use $t=1/z$ and the rational forms $\coth(bz)=(1+x_b^2)/(1-x_b^2)$ and $\operatorname{csch}(bz)=2x_b/(1-x_b^2)$. Dividing $H$ by $z^2$ gives $I+tD(x)+t^2U$ with $D(x)$ analytic near the origin and $U=\operatorname{diag}(u_i)$. Thus $z^2H^{-1}$ is the evaluation at $t=1/z$, $x_b=e^{-bz}$ of a matrix analytic in $(t,x)$ near the origin. In the cross entries its coefficient of $t$ is
$$
 -D_{ij}(x)=\frac{2}{\sqrt{m_i m_j}}\sum_b
                           \frac{a_{ij}(b)x_b}{1-x_b^2}.
$$

For an analytic germ $F(t,x)=\sum_{\boldsymbol n} F_{\boldsymbol n}(t)x^{\boldsymbol n}$, group its Taylor terms by the scale $L=\sum_b n_b b$. That scale set is locally finite because every $b>0$ and only finitely many appear. The grouped analytic coefficient $F_L(t)$ is a finite sum. Choose a fixed $z_0$ sufficiently large that the absolute sums from a common polydisc bound converge at $x_b=e^{-bz_0}$, uniformly for small $t$. If the evaluated germ vanishes for all sufficiently large $z$ and some $F_L$ is nonzero, take the least such $L$. The sum of terms at larger scales after multiplying by $e^{Lz}$ is exponentially small in $z$ by the gap to the next scale and the absolutely convergent bound at $z_0$. But the nonzero analytic $F_L(1/z)$ has polynomial leading order in $1/z$. This contradiction proves equality of all grouped coefficients. Incommensurate lengths and coincident sums both satisfy this argument.

Apply this comparison to the difference of the observed cross entries. The coefficient of $t$ at scale $L$ is the sum of the direct endpoint coefficients at lengths $b$ whose positive odd multiple is $L$. If at a fixed pair some aggregate differs between the two systems, take the smallest length with that property. At its scale, the direct term is nonzero and every shorter contribution already cancels. Hence equality is impossible. This also accounts for direct edges longer than a multi-edge path between the same endpoints.

After recovering the aggregate data, consider the graph whose edge length at each supported pair is the smallest recovered $b$ there. Every edge of a minimum spanning tree is strictly shorter than any distinct simple path between its endpoints. Thus in each of those cross entries the non-direct terms of the Neumann series are exponentially smaller than the direct term, by the same walk estimate as in §66. The two diagonal denominators therefore have products agreeing up to an exponentially small error for those entries. Dividing their differences by $z^2$ gives $v_i+v_j=0$ on the tree, where $v_i=u_i'-u_i$. Connectedness gives uniform opposite shifts on the two parts. The exact block-inverse identity of §66 then says that a nonzero opposite shift $\delta$ preserves the cross block at a given $z$ exactly when the two neighboring diagonal entries differ by $\delta$ at every edge. The functions $z\coth(bz)$ and the constant function are linearly independent on $z>0$. As in §66, separate their leading polynomial term, then use the smallest nonzero exponential scale in $\coth(bz)-1$. This gives the stated lengthwise balance and ground exchange. The converse and the single self-response follow by the Schur formula in §65. Finally, the source interval matrices depend on $a_e,b_e$ only, so equal-length splittings really are invisible. $\square$

**Corollary 67.2 (Known observation leads at degree-one ports).**
Attach one known positive cable to each core vertex, terminating in an individually named boundary port. If the core capacities and the lead thermal data are given, the complete cross Dirichlet-to-Neumann data between opposite sets of tips determine the same unknown core aggregate cables. For the ground classification, use the incident coefficients above with the known lead's effusivity and thermal length added on its core vertex.

**Proof.**
The physical Schur complement over core vertices has off-diagonal tip block equal to the negative of the loaded core cross impedance multiplied on both sides by known diagonal conormal couplings. Each coupling is positive in absolute value at every positive shift. Tip grounds and tip storage contribute diagonal terms only. Thus one reads the loaded core cross block exactly, with the core diagonal load $a_{\rm lead} z\coth(b_{\rm lead}z)$ added before normalization at each vertex. This additive term fits the same analytic expansion. The direct cross coefficient and the ground-shift argument are unchanged, while the independence argument reads the total lengthwise diagonal coefficients. The same Schur inverse shows that a single tip self-response breaks any remaining exchange. $\square$

The reconstruction concerns the physical metric-graph cable model. Smooth-manifold disjoint-boundary inverse problems have separate geometry and observation hypotheses. [Daudé–Kamran–Nicoleau](https://arxiv.org/abs/1701.09056v2) · [Daudé–Enciso–Helffer–Kamran–Nicoleau](https://arxiv.org/abs/2606.29233v2)

## 追加锚（本行以下为增补区）

## 68. Finite local cross designs and the exact quadratic ground degeneracy

Fix a connected simple labelled bipartite support and known positive vertex masses. Use the positive thermal cable parameters $(a_e,b_e)$ and the normalized grounds $u_i$ as coordinates. By a cross readout we mean a scalar entry of the calibrated impedance at a positive shift.

**Theorem 68.1 (The complete cross-impedance differential).**
The differential of the complete cross curve has zero kernel except where the normalized incident effusivity is constant across vertices at each represented thermal length and all normalized grounds have a single common value. At such a point the kernel is exactly one-dimensional. Its generator keeps all cable parameters fixed and shifts the grounds oppositely on the two parts. At every point with zero kernel, a choice of at most $2|E|+|V|$ scalar cross readouts gives a locally Lipschitz inverse to the parameters.

**Proof.**
Use $t=1/z$ and one variable $x_e=e^{-b_e z}$ per edge, allowing different variables at equal numerical lengths before evaluation. Write the normalized impedance as $z^{-2}F(t,x)$ as in §67. The first-order parameter derivative of $F$ has two contributions. There are derivatives in $(a,u)$ at fixed $(t,x)$, and length derivatives $-t^{-1}\sum_e\dot b_e x_e\partial_{x_e}F$. The latter extend analytically to $t=0$ because $F(0,x)=I$. Derivatives of a cross curve that vanish at every positive shift have all grouped analytic coefficients zero by the least-scale argument of §67.

In the cross entry of the endpoints of a direct edge $e$, the constant coefficient in $t$ of the derivative comes only from the length derivative of the term of degree one in $t$. That term before differentiation is $2a_e x_e/(\sqrt{m_i m_j}(1-x_e^2))$. At its first scale the derivative therefore gives $-2a_e\dot b_e/\sqrt{m_i m_j}$. Simplicity ensures it is the only direct edge of that entry. Thus every $\dot b_e=0$. The coefficient of $t$ in the derivative at the same scale now gives $2\dot a_e/\sqrt{m_i m_j}$, so every $\dot a_e=0$.

With cables fixed, on a minimum spanning-tree edge the direct contribution to the derivative is
$$
 -\frac{W_{ij}}{A_iB_j}\left(\frac{v_i}{A_i}+\frac{v_j}{B_j}\right),
 \qquad v_i=\dot u_i .
$$
The non-direct walks and their derivatives are exponentially smaller on that edge by §66, since differentiation of a diagonal inverse only adds another reciprocal diagonal factor. Vanishing of the entry implies $v_i+v_j=0$. Along the whole tree this forces a common $\delta$ on one part and $-\delta$ on the other.

With $K=JH$ as in §66, that variation gives $\dot K=\delta I$ and $\dot K^{-1}=-\delta K^{-2}$. When $\delta\ne0$, its cross block vanishes exactly when $K^2$ is block diagonal. Its off-diagonal equation is $AW=WB$. On each edge this is equality of its endpoint diagonal functions at all shifts. Independence of the functions $z\coth(bz)$ and of the constant term gives the stated lengthwise balance and a common normalized ground. Conversely those equations make the opposite shift a kernel direction.

At an injective differential, the scalar positive-shift evaluation functionals on the parameter tangent space separate every nonzero vector. Their linear span is therefore the full dual. Choose a basis of evaluations, at most $2|E|+|V|$. They give an invertible Jacobian. The inverse function theorem gives a local inverse with bounded derivative on a smaller neighborhood. At zero ground coordinates the same statement follows by extending the finitely many selected positive-shift matrices to an open parameter neighborhood and then restricting the inverse to the physical parameters. $\square$

**Corollary 68.2 (Two-frequency inversion and sharp square-root modulus).**
Fix the balanced cable data of Theorem 67.1 and restrict the grounds to two normalized levels $a,b$. For any chosen edge and two distinct positive shifts, its two cross readouts determine the unordered pair $\{a,b\}$. Near $a=b=a_0>0$, the inverse on this unordered pair has a sharp square-root modulus in additive readout error. The lower bound holds even when all positive-shift cross entries are observed in the uniform norm.

**Proof.**
At a shift $s$ let $h(s)$ denote the common diagonal function with the grounds removed. With $p=(h+a)(h+b)$ the normalized cross block is $(pI-WW^{\mathsf T})^{-1}W$. For a fixed actual edge its scalar entry is strictly decreasing in $p$ on $p>\|W\|^2$. This follows from the series $\sum_{k\ge0}p^{-k-1}(WW^{\mathsf T})^k W$, since every entry is nonnegative and the direct coefficient at that edge is positive. Hence each chosen scalar determines its $p$. The values of $h$ differ at distinct shifts, since $s$ and each $z\coth(bz)$ are increasing. Subtracting $h^2$ from each $p$ gives two independent linear equations for $a+b$ and $ab$. Their two roots recover the unordered pair. Near a positive common value the two scalar inverses and the linear inverse are locally Lipschitz, and the roots are locally Hölder with exponent $1/2$ by the quadratic formula.

For the lower bound compare $(a_0,a_0)$ and $(a_0+d,a_0-d)$. The change of $p$ is exactly $-d^2$. Lengthwise balance bounds $\|W(s)\|\le h(s)$. Indeed multiplication by the positive square roots of the capacity weights gives the common normalized incident off-diagonal weight on both parts, and $\operatorname{csch}(bz)\le\coth(bz)$. Thus for $|d|\le a_0/2$, the gap $p-\|W\|^2$ is at least $2a_0h+3a_0^2/4$. The resolvent identity bounds the uniform cross-impedance change by $O(d^2)$ over all positive shifts, using also $\|W\|\le h$. At any fixed actual edge the strictly nonzero derivative in $p$ gives a matching lower bound of order $d^2$. The unordered ground-pair change is of order $|d|$. Taking the midpoint of the two full curves as data proves the corresponding worst-case lower bound with bounded additive errors. $\square$


**Corollary 68.3 (Generic finite global acquisition with one self-entry).**
Fix a labelled vertex set with known masses, a bipartition, and an arbitrary fixed vertex and positive shift for a single self-readout. Put $d=2|\mathsf P||\mathsf Q|+|V|$. At almost every tuple of $2d+1$ shifts from any prescribed nonempty open interval in $(0,\infty)$, full cross blocks at these shifts together with the fixed self-readout identify the unknown simple connected bipartite support, all cable parameters and all grounds. The inverse on each fixed support is locally Lipschitz, and on compact physical parameter sets it is uniformly Lipschitz. For already known support, replace $d$ by $2|E|+|V|$.

**Proof.**
The full curves plus the fixed self datum are globally injective by §67. The derivative in cable and ground coordinates is also injective with that datum. Indeed at a point with a nonzero cross kernel, Theorem 68.1 gives opposite ground variation and $A=B=(h+a_0)I$ on the corresponding parts. Let its first-part variation be $\delta$. The first normalized self block along this variation is
$$
 (h+a_0-\delta)\bigl(((h+a_0)^2-\delta^2)I-WW^{\mathsf T}\bigr)^{-1}.
$$
The derivative at zero is negative definite, while on the other part it is positive definite. Thus the fixed self-readout has nonzero derivative in that direction.

For clarity, a common evaluation argument handles both statements. Let $p$ be a vector of parameters varying on a finite-dimensional parameter domain of dimension at most $D$. Suppose a tuple $(p,s_1,\ldots,s_m)$ makes a list of scalar analytic functions of $(p,s)$ vanish at every $s_j$, and for this $p$ at least one list member is nonzero as a function of $s$. At a common zero choose a nonidentically zero member at each $s_j$ and its finite order $k_j\ge1$ there. The equation given by the $(k_j-1)$st shift derivative of that member vanishes and has nonzero derivative in $s_j$. The resulting $m$ equations have diagonal invertible derivative in the individual shifts. On the open set of those nonzero derivatives their common zero set is a smooth submanifold of dimension at most $D$. Its projection to shift space has measure zero for $m>D$, by local smooth coordinate charts and the measure-zero property of lower-dimensional Lipschitz images. There are only countably many choices of list members and orders, and each manifold has a countable chart cover. This proves the assertion for the union of all such zeros.

For global identification let $p$ consist of two distinct physical parameters that agree in the fixed self datum, and the list be the scalar differences of their cross curves. Section 67 gives a nonidentically zero list member. Use the argument with $D\le2d$ for each pair of allowed supports. For the differential let $p$ consist of one physical parameter and a unit tangent in the kernel of the fixed self-readout. The list consists of its scalar cross derivatives. The injective full differential just proved gives a nonidentically zero member, and this time $D\le2d-1$. Analyticity in the shift on $(0,\infty)$ guarantees that a nonzero member is also nonidentically zero on the chosen interval. Ground coordinates at zero can be treated by local smooth extensions in the parameter for positive shifts. This gives a common full-measure set of shifts for injectivity and the full-rank finite Jacobian.

The inverse function theorem applied to a square Jacobian minor gives a Lipschitz inverse on a small neighborhood. On a compact physical set, finitely many such neighborhoods handle all sufficiently close pairs. Separated pairs are controlled by compactness and injectivity, since their image differences have a strictly positive minimum. The finite union over supports obeys the same assertion when represented as a disjoint union of compact physical parameter sets. $\square$

## 追加锚（本行以下为增补区）

## 69. Unknown vertex masses and exact twin fibres


Work on a finite connected labelled bipartite cable multigraph with parts $\mathsf P,\mathsf Q$ and at least one edge. Every vertex is observed and its mass $m_i>0$ is unknown. The data are the absolutely calibrated physical cross impedances $Z_{ij}(z)$ for every $z=\sqrt{s}>0$, $i\in\mathsf P,j\in\mathsf Q$. Set $a_e=\sqrt{\kappa_e\mu_e}>0$, $b_e=L_e\sqrt{\mu_e/\kappa_e}>0$, and $u_i=g_i/m_i\ge0$. Combine parallel cables with equal endpoint pair and thermal length into $a_{ij}(b)$; absent coefficients are zero.

**Theorem 69.1 (The first two recoverable layers).** The data determine all represented lengths and weighted coefficients $w_{ij}(b)=a_{ij}(b)/(m_i m_j)$, hence the labelled support. They also determine $\sigma_{ij}(b)=r_i(b)+r_j(b)$ on every supported pair $ij$ and at every represented length, where $r_i(b)=\sum_v w_{iv}(b)m_v$. Consequently the masses are unique whenever the following known linear system has trivial homogeneous kernel:

$$
 \sum_v\bigl(w_{iv}(b)+w_{jv}(b)\bigr)m_v=\sigma_{ij}(b)\qquad(ij\text{ supported},\ b\text{ represented}).
$$

Proof. Write $M=\operatorname{diag}(m_i)$, $U=\operatorname{diag}(u_i)$, $t=z^{-1}$, and

$$
 R_i(z)=\sum_b r_i(b)\coth(bz),\qquad W_{ij}(z)=\sum_b w_{ij}(b)\operatorname{csch}(bz).
$$

The interval conormal map gives the physical inverse impedance $K=Z^{-1}$: $K_{ii}=m_i z^2+g_i+z\sum_{j,b}a_{ij}(b)\coth(bz)$, $K_{ij}=-z\sum_b a_{ij}(b)\operatorname{csch}(bz)$ across the parts, and zero off-diagonal entries within a part. Thus, with the exponential variables $x_b=e^{-bz}$ treated independently of $t$,

$$
 \begin{aligned}
 K&=M^{1/2}z^2(I+tD+t^2U)M^{1/2},&D_{ii}&=R_i,&D_{ij}&=-\sqrt{m_i m_j}\,W_{ij},\\
 z^2Z&=M^{-1/2}\bigl(I-tD+t^2(D^2-U)+O(t^3)\bigr)M^{-1/2},\\
 (z^2Z)_{ij}&=tW_{ij}-t^2W_{ij}(R_i+R_j)+O(t^3).&&&
 \end{aligned}
$$

Indeed $U$ is diagonal and, by bipartiteness, $(D^2)_{ij}=D_{ij}(R_i+R_j)$ across the parts. This audits both the negative second-layer sign and the two physical factors $m_i^{-1/2},m_j^{-1/2}$: the first coefficient is $a_{ij}/(m_i m_j)$, not $a_{ij}/\sqrt{m_i m_j}$.

For any two candidate systems, apply §67's analytic-germ extraction to the finite union of their lengths. Equality of the observed curves gives equality of each power of $t$ at every grouped exponential scale, hence equality of the convergent first and second layer functions for large $z$. In the first layer, the smallest length at which $w_{ij}$ differs contributes $2\Delta w_{ij}(b)e^{-bz}$; all shorter cable terms already cancel and all longer ones decay faster. This proves recovery of every $b,w_{ij}(b)$, including resonances with other lengths or path lengths.

On a supported pair $W_{ij}(z)>0$, so the negative ratio of second to first layer is $R_i+R_j$. Its finite expansion is $\sum_b\sigma_{ij}(b)\coth(bz)$. For uniqueness of its coefficients, a zero difference first has zero constant limit $\sum_b\Delta\sigma_{ij}(b)$ at infinity. Subtract that limit and use $\coth(bz)-1=2\sum_{n\ge1}e^{-2nbz}$: the smallest length with nonzero coefficient has an uncancelled leading term $2\Delta\sigma_{ij}(b)e^{-2bz}$. Thus all coefficients agree. Analyticity extends the recovered layer functions to $z>0$. The displayed linear system now proves the kernel criterion. $\square$

**Corollary 69.2 (Isolated-length edge cover).** Suppose there are at least three vertices. Call a length isolated if it occurs at exactly one endpoint pair. If the pairs carrying an isolated length cover all vertices, the masses and all aggregate cable parameters are recovered.

Proof. If $b$ occurs only at $ij$, write $w=w_{ij}(b)>0$. Connectedness and the existence of a third vertex imply that one endpoint has another neighbor; after interchanging $i,j$, take $ik$ with $k\ne j$. The recovered coefficients satisfy

$$
 \sigma_{ij}(b)=w(m_i+m_j),\qquad \sigma_{ik}(b)=wm_j,\qquad m_j=\frac{\sigma_{ik}(b)}w,\quad m_i=\frac{\sigma_{ij}(b)-\sigma_{ik}(b)}w.
$$

The edge-cover assumption therefore recovers every mass, and $a_{ij}(b)=m_i m_jw_{ij}(b)$. This includes simple graphs with distinct edge lengths and allows arbitrary other length collisions. With masses fixed, §67.1 gives exactly its possible exchange of two distinct partwise constant normalized grounds under lengthwise balance; one calibrated self datum at any vertex and positive shift separates that exchange. $\square$

**Theorem 69.3 (Well-separated known tip leads).** Attach a known cable of effusivity $\ell_i>0$ and thermal length $\beta_i>0$ from each core vertex $i$ to its named tip. Assume the $\beta_i$ are pairwise distinct and none is a core cable length. Complete cross Dirichlet-to-Neumann data between opposite tip sets determine every core mass, aggregate cable and ground. No exclusion of integer-multiple resonances is needed.

Proof. Set $c_i(z)=\ell_i z\operatorname{csch}(\beta_i z)>0$ and $K_L=K+\operatorname{diag}(\ell_i z\coth(\beta_i z))$. Eliminating core values in the physical conormal matrix gives, for opposite tips,

$$
 \Lambda_{ij}(z)=-c_i(z)(K_L^{-1})_{ij}(z)c_j(z),\qquad (K_L^{-1})_{ij}=-\frac{\Lambda_{ij}}{c_i c_j}.
$$

Tip storage and tip ground enter only the diagonal tip block. This fixes the Schur-complement minus sign and recovers the calibrated loaded cross impedance. Theorem 69.1 applies with the same $W$ and with $R_i$ replaced by $\widetilde R_i=R_i+(\ell_i/m_i)\coth(\beta_i z)$. At the length $\beta_i$, the coefficient of $\widetilde R_i+\widetilde R_j$ on any incident core edge $ij$ is exactly $\ell_i/m_i$: no core length or other lead contributes there. Every core vertex has such an edge, so all masses and then all $a_{ij}(b)$ follow. For fixed masses and leads, §67.2 gives the ground classification using total normalized incident coefficients. At $\beta_i$ that coefficient is positive only at vertex $i$, so it cannot be constant over all vertices. The balance required for a nontrivial exchange is impossible, and all grounds are unique. $\square$

**Theorem 69.4 (Exact twin-mass fibre and sharp self-read count).** Let $J$ consist of $k\ge2$ labelled vertices in one part. Fix the rest of the network, nonnegative finite coefficients $A_v(b)$ with at least one positive term, and a common $u\ge0$. Vary only $m_j>0$, $a_{jv}(b)=m_jA_v(b)$ and $g_j=m_ju$ for $j\in J$; here $v$ ranges over the opposite-part vertices outside $J$. In this family the complete cross-data fibre is exactly the positive simplex $\sum_{j\in J}m_j=T$. Inside that fibre exactly $k-1$ scalar self-readings suffice, one at each of $k-1$ distinct twins at arbitrary positive shifts. Fewer distinct twins cannot suffice, even with their full self curves and all self curves outside $J$.

Proof. Put $R=V\setminus J$, $\mathbf m=(m_j)_{j\in J}$, $T=\sum_jm_j$, and, extending $h_v,f_v$ by zero to the other vertices of $R$, set

$$
 h_v=z\sum_b A_v(b)\coth(bz),\qquad f_v=-z\sum_b A_v(b)\operatorname{csch}(bz),\qquad d=z^2+u+\sum_vh_v>0.
$$

Let $K_R^0$ be the fixed physical matrix of the network after deleting $J$ and its incident cables. In the order $(R,J)$ the physical matrix and its Schur complement are

$$
 K=\begin{pmatrix}K_R^0+T\operatorname{diag}(h)&f\mathbf m^{\mathsf T}\\ \mathbf m f^{\mathsf T}&d\operatorname{diag}(\mathbf m)\end{pmatrix},\qquad S_T=K_R^0+T\operatorname{diag}(h)-\frac{T}{d}ff^{\mathsf T}.
$$

Positive shift makes $K$ and $S_T$ positive definite. Direct block inversion gives the physical, unnormalized formulas

$$
 Z_{RR}=S_T^{-1},\qquad Z_{RJ}=-\frac{S_T^{-1}f}{d}\mathbf1^{\mathsf T},\qquad Z_{JJ}=\operatorname{diag}\left(\frac1{m_jd}\right)+c_T\mathbf1\mathbf1^{\mathsf T},\qquad c_T=\frac{f^{\mathsf T}S_T^{-1}f}{d^2}\ge0.
$$

All cross entries are contained in the first two blocks and their transposes, since $J$ lies in one part. Hence fixed $T$ preserves every cross curve and every self curve outside $J$. Conversely, $r_j(b)=\sum_v A_v(b)$ and $r_v(b)=r_v^0(b)+TA_v(b)/m_v$, with $r_v^0$ fixed. Choose $v,b$ with $A_v(b)>0$. The recovered $\sigma_{jv}(b)$ from Theorem 69.1 then determines $T$ uniquely. This fixes the simplex from the cross data.

Once $T$ is known, $d,c_T$ are known, and one physical self datum gives $m_j=[d(z)(Z_{jj}(z)-c_T(z))]^{-1}$. Reading $k-1$ distinct twins recovers their masses and the remaining mass by the total. If fewer are read, at least two twins remain unread; change their masses by $+\varepsilon,-\varepsilon$ with $\varepsilon\ne0$ small enough to preserve positivity. Every cross datum and every self datum at any read vertex, at any shift, remains identical by the formulas above. Repeated readings at an already read twin cannot remove this ambiguity. $\square$

For an explicit labelled example, use a three-vertex star with central mass $1$, leaf masses $(1,3)$ or $(2,2)$, all grounds zero, thermal length $1$ on both edges and edge effusivity equal to its leaf mass. These are different points of the exact $T=4$ fibre. They are realized by physical lengths $1$ and $\kappa_e=\mu_e=m_{\text{leaf}}$, so even a known common material ratio does not remove this mass ambiguity.

As in §67, equal-length parallel effusivity splittings remain invisible. Separately, at fixed $a,b$ the transformation $(L,\kappa,\mu)\mapsto(xL,x\kappa,\mu/x)$ preserves the endpoint transfer and total cable capacity for every $x>0$; a known local ratio $\mu/\kappa$ removes this material ambiguity. The theorem uses exact full curves on a finite labelled cable network with absolute calibration.

## 追加锚（本行以下为增补区）

## 70. Finite global cross fibres and non-twin mass ambiguity at one thermal length

Use the physical model of §§67–69. All vertices are labelled, the bipartite support is connected, and $n=|V|\ge2$. The data are the absolutely calibrated physical cross impedances at every $z=\sqrt{s}>0$.
Write $w_{ij}(b)=a_{ij}(b)/(m_i m_j)$, $r_i(b)=\sum_jw_{ij}(b)m_j$, and $u_i=g_i/m_i$. The first-layer data $w,b$ are known by §69.1; masses $m_i>0$ and normalized grounds $u_i\ge0$ remain physical unknowns, with $a_{ij}(b)=m_i m_jw_{ij}(b)$ and $g_i=m_i u_i$. Any separately known mass is retained as an equality constraint.
For a comparison take the finite union $\mathcal B$ of represented lengths, padding absent coefficients by zero. Introduce independent variables $t,x_b$, and put

$$
 c_b(x)=\frac{1+x_b^2}{1-x_b^2},\quad s_b(x)=\frac{2x_b}{1-x_b^2},\quad M=\operatorname{diag}(m_i),\quad U=\operatorname{diag}(u_i),\quad B(t,x)=M+tC(x)+t^2MU,
$$

where $C_{ii}=m_i\sum_{j,b}m_jw_{ij}(b)c_b$, $C_{ij}=-m_i m_j\sum_bw_{ij}(b)s_b$ across the parts, and other off-diagonal entries are zero. Set $F=B^{-1}$ and, with $t,z$ still independent, $\mathcal F(t,z)=F(t,(e^{-bz})_b)$. Only afterwards is the physical curve obtained as $Z(z)=z^{-2}\mathcal F(1/z,z)$.

**Theorem 70.1 (Finite polynomial description of the entire physical fibre).** Fix the first-layer data and a physical reference $(m^*,u^*)$. Equality of all cross curves is equivalent to finitely many polynomial equalities in $(m,u)$, together with $m>0,u\ge0$. Equivalently, it suffices that the cross Taylor coefficients $[t^k]\mathcal F(t,z)$ agree as functions of the independent variable $z$ for $0\le k\le N=4n-2$. Arbitrary additive collisions among thermal lengths are allowed.

Proof. The germs $F(t,x)$ are analytic at $(0,0)$ because $B(0,x)=M$ is invertible. Expand first in $x$, grouping monomials by $\lambda=\sum_b\alpha_b b$, and then in $t$. These scales are locally finite. Section 67's least-scale argument shows that equality after $t=1/z,x_b=e^{-bz}$ forces equality of every grouped analytic coefficient, hence of every $[t^k]\mathcal F(t,z)$ for all sufficiently large independent $z$.
For fixed such $z$, each cross entry has denominator $d(t,z)=\det B(t,e^{-bz})$ of degree at most $2n$, nonzero at $t=0$, and numerator $[\operatorname{adj}B]_{ij}$ of degree at most $2n-2$. Consequently the difference of two entries has numerator of degree at most $4n-2$ over denominator $dd^*$, a Taylor unit. Vanishing through order $N$ forces that numerator to be zero. This proves the stated finite truncation; its index refers to $F=z^2Z$, whose cross block starts at order $t$, not to the raw curve with its additional factor $t^2$.
Here is an explicit finite polynomial construction. Put $h(x)=\prod_{b\in\mathcal B}(1-x_b^2)$, $\widetilde B=hB$, and, for each $i\in\mathsf P,j\in\mathsf Q$, form

$$
 Q_{ij}(t,x)=[\operatorname{adj}\widetilde B]_{ij}\det\widetilde B^*-[\operatorname{adj}\widetilde B^*]_{ij}\det\widetilde B
 =\sum_{k=0}^{N}\sum_\alpha q_{ij,k,\alpha}(m,u)t^kx^\alpha .
$$

The entries of $\widetilde B$ and every $q$ are polynomials in the physical variables; the displayed operation clears $h^{2n-1}$ from the cross numerator difference. Impose precisely

$$
 \sum_{\alpha:\,\sum_b\alpha_b b=\lambda}q_{ij,k,\alpha}(m,u)=0
 \qquad(i\in\mathsf P,j\in\mathsf Q,\ 0\le k\le N,\ \lambda\text{ occurring in }Q_{ij}).
$$

Necessity follows from the preceding independent-$t$ identity and independence of finitely many distinct exponentials in $z$ (remove the least exponent successively). Conversely these equations give $Q_{ij}(t,e^{-bz})=0$ for every $t,z$. At $t=1/z$, $h>0$ and $B=z^{-2}K$ is positive definite, so all physical cross entries agree. Thus no extraneous physical points were introduced by clearing denominators. $\square$
For implementation, use polynomial determinants/cofactors, collect by $t$ degree and exact keys $\sum_b\alpha_b b$, and sum coefficients at identical keys before solving over $m>0,u\ge0$. This finite construction requires certified length-collision information for its finite support; numerical rounding is not a certificate. It does not impose coefficientwise equality in independent $x_b$ when their evaluated scales collide.

**Corollary 70.2 (Full mass rank also eliminates ground exchange).** Let $L$ be the known linear map with rows $m\mapsto r_i(b)+r_j(b)$ for each supported pair $ij$ and represented $b$, as in §69.1. If $L$ has full column rank on all $n$ mass coordinates, the complete cross curves globally determine every mass, aggregate cable, and ground, without a self-readout.

Proof. The second layer determines $Lm$, so full rank determines $m$, hence $a$. By §67.1 a remaining ground exchange would require $r_i(b)=\rho_b$ at every vertex for each $b$. Set $v_i=m_i$ on $\mathsf P$ and $v_i=-m_i$ on $\mathsf Q$. Then $\dot r_i(b)=-r_i(b)$ on $\mathsf P$ and $\dot r_j(b)=r_j(b)$ on $\mathsf Q$, so $(Lv)_{ij,b}=-\rho_b+\rho_b=0$. Since $v\ne0$, this contradicts full column rank. Therefore the grounds also are unique. This is a rank criterion for all masses, not a criterion obtained merely by deleting already known mass columns. $\square$

**Lemma 70.3 (One-length edge products).** If all cables have one thermal length and $x=e^{-bz}$, put $p_i(t)=1+r_it+u_it^2$. For every actual edge,

$$
 [x]F_{ij}(t,x)=\frac{2tw_{ij}}{p_i(t)p_j(t)}.
$$

Proof. At $x=0$ the matrix $B$ is diagonal with entries $m_ip_i$; its first $x$ derivative has cross entry $-2tm_i m_jw_{ij}$ and zero diagonal. Differentiating the inverse gives the formula. Thus the full curves extract the polynomial products $p_ip_j$ exactly, including all their real factor ambiguities; factor allocation alone is not asserted to characterize the full fibre. $\square$

**Theorem 70.4 (Exact one-length classification with one part's masses fixed).** Assume one thermal length $b$, and fix $\alpha=m_{\mathsf P}>0$, the entire $W=(w_{ij})$, and all normalized grounds $u\ge0$. Vary only $\beta=m_{\mathsf Q}>0$, adjusting $a,g$ by the formulas above. Write $w_j$ for column $j$ of $W$ and $r_j=w_j^{\mathsf T}\alpha>0$ for $j\in\mathsf Q$. Partition $\mathsf Q$ into groups $G$ of identical pairs $(r_j,u_j)$. Two choices $\beta,\beta'$ have identical complete cross curves if and only if

$$
 \mathcal L_G(\beta'-\beta):=\sum_{j\in G}(\beta'_j-\beta_j)w_jw_j^{\mathsf T}=0\quad\text{for every }G.
$$

In particular the entire fibre is $(\beta+\ker\mathcal L)\cap(0,\infty)^{|\mathsf Q|}$, where $\mathcal L=(\mathcal L_G)_G$; it has dimension $d=|\mathsf Q|-\operatorname{rank}\mathcal L$. Throughout it, the full $\mathsf P$ self block and every off-diagonal entry within $\mathsf Q$ also agree.

Proof. Section 67's extraction has no scale collisions for one $x$: equality of physical curves gives equality of the two cross germs for independent $(t,x)$. The second layer, since $r_j$ on $\mathsf Q$ is fixed, forces $W\beta=W\beta'$, fixing all $r_i$ on $\mathsf P$. Define

$$
 c=\frac{1+x^2}{1-x^2},\quad s=\frac{2x}{1-x^2},\quad A_i=1+tr_ic+t^2u_i,\quad P=\operatorname{diag}(A_i)_{i\in\mathsf P},\quad Q=\operatorname{diag}(A_j)_{j\in\mathsf Q},\quad C=\operatorname{diag}(\sqrt\alpha),\quad V=CW,
$$

and $\ell=t^2s^2$, $E_\beta=V\operatorname{diag}(\beta_j/A_j)V^{\mathsf T}$, $S_\beta=P-\ell E_\beta$. Direct Schur complementation of the physical matrix gives

$$
 F_{\mathsf P\mathsf P}=C^{-1}S_\beta^{-1}C^{-1},\qquad
 F_{\mathsf P\mathsf Q}=ts\,C^{-1}S_\beta^{-1}VQ^{-1}.
$$

For independent real $t>0,0<x<1$, the original $B$ is positive definite: each cable contributes $ta_{ij}\begin{pmatrix}c&-s\\-s&c\end{pmatrix}$, with $c>s>0$, in addition to $M>0$ and $t^2MU\ge0$. Thus $P,Q,S_\beta$ are positive definite, in particular on an open set of small independent $t,x$ where the extracted germs agree.
Equality of cross blocks implies $S_\beta^{-1}V=S_{\beta'}^{-1}V=X$. For $H=E_{\beta'}-E_\beta$, subtracting the equations for $X$ gives $HX=0$.
Crucially, $\operatorname{ran}X=\operatorname{ran}(P^{-1}V)$ even when $W$ is rank deficient. Indeed, with $T=P^{-1/2}V$, the symmetric positive matrix $I-\ell T\operatorname{diag}(\beta_j/A_j)T^{\mathsf T}$ and its inverse preserve $\operatorname{ran}T$ and act invertibly on it; conjugate the formula for $S_\beta^{-1}V$ by $P^{1/2}$.
The symmetric matrix $\widehat H=P^{-1/2}HP^{-1/2}$ has range contained in $\operatorname{ran}T$ and annihilates that range, because $H P^{-1}V=0$. Symmetry then makes it zero also on the orthogonal complement. Hence $H=0$, proving necessity of equality of the Schur moments, with no full-rank assumption on $W$.
Removing the known conjugation $C$, that equality is the rational identity

$$
 \sum_j\frac{(\beta'_j-\beta_j)w_jw_j^{\mathsf T}}{1+r_jtc+u_jt^2}=0.
$$

Here $t,c$ are independent: the change $x\mapsto c$ maps a positive open $x$ interval to a positive open $c$ interval. In $\mathbb R(t)[c]$ two denominators are proportional exactly when $(1+u_jt^2)/r_j=(1+u_kt^2)/r_k$, that is, $(r_j,u_j)=(r_k,u_k)$. Distinct groups therefore have distinct linear poles. Multiply by their product and evaluate at each pole; the resulting matrix residues force precisely $\mathcal L_G(\beta'-\beta)=0$.
Conversely, write $v=\beta'-\beta$. For a group with common $r_G>0$, $\mathcal L_G(v)\alpha=r_G\sum_{j\in G}v_jw_j=0$. Summing gives $Wv=0$, so $P$ is unchanged. The group identities also give $E_{\beta'}=E_\beta$, and the Schur formula proves equality of all cross entries. This proves both directions globally on the positive orthant.
The same formula fixes the entire $\mathsf P$ block. The remaining inverse block is

$$
 F_{\mathsf Q\mathsf Q}=\operatorname{diag}\left(\frac1{\beta_jA_j}\right)+\ell Q^{-1}V^{\mathsf T}S_\beta^{-1}VQ^{-1}.
$$

Its second term is fixed throughout the fibre, proving the asserted off-diagonal invariance. The fibre's dimension follows from its description as a nonempty relatively open subset of an affine kernel. Also $\alpha^{\mathsf T}\mathcal L_G(v)\alpha=r_G^2\sum_{j\in G}v_j=0$, so each group total is fixed and the positive fibre is a bounded relative open polytope. $\square$

**Corollary 70.5 (Exact self-read separation).** In Theorem 70.4, one self-readout at any specified $j\in\mathsf Q$ and any positive shift determines its own mass within the cross fibre. Exactly $d=\dim\ker\mathcal L$ suitably chosen distinct $\mathsf Q$ vertices suffice to separate the whole fibre. Fewer than $d$ distinct $\mathsf Q$ vertices cannot suffice, even with their full self curves and all self curves on $\mathsf P$.

Proof. The complement $S_\beta$ is common to, and determined by, the cross fibre by the necessity proof. At a physical shift use $t=1/z,x=e^{-bz}$, and set

$$
 \gamma_j(z)=\frac{\ell}{A_j^2}(V^{\mathsf T}S_\beta^{-1}V)_{jj},\qquad
 \beta_j=\left[A_j\bigl(z^2Z_{jj}(z)-\gamma_j(z)\bigr)\right]^{-1}.
$$

Thus readings on a set $J$ separate exactly when the coordinate restriction $v\mapsto(v_j)_{j\in J}$ is injective on $\ker\mathcal L$. A $d$-dimensional subspace has $d$ coordinate functionals forming a dual basis, while fewer leave a nonzero kernel vector. A sufficiently small multiple of that vector preserves positivity at any point of the fibre and leaves all read self curves unchanged. Repetition at an already read vertex supplies no further coordinate. $\square$

**Example 70.6 (A connected non-twin fibre and a sharp one-read separation).** Take $K_{2,4}$, $b=1$, $\alpha=(1,1)$, all normalized grounds zero, and columns $w_j=(x_j,1-x_j)^{\mathsf T}$ with

$$
 (x_1,x_2,x_3,x_4)=(1/5,2/5,3/5,4/5),\qquad
 \beta(\varepsilon)=(1,1,1,1)+\varepsilon(1,-3,3,-1),\qquad -1/3<\varepsilon<1/3.
$$

All four columns are distinct and strictly positive, giving four distinct normalized connection profiles. Here $r_j=1$ on $\mathsf Q$ and there is one group. Its moment matrix has rank three as a linear map of $\beta$, since $x^2,x(1-x),(1-x)^2$ span the degree-at-most-two polynomials and three distinct nodes give an invertible Vandermonde matrix.
The vector $v=(1,-3,3,-1)$ has $\sum_jv_jx_j^k=0$ for $k=0,1,2$, and hence spans the whole kernel. The displayed positive interval is therefore the complete cross fibre within this fixed-$\alpha$, fixed-$u$ family. Along it $r_{\mathsf P}=(2,2)$ and

$$
 W\operatorname{diag}(\beta)W^{\mathsf T}=\begin{pmatrix}6/5&4/5\\4/5&6/5\end{pmatrix}.
$$

Every cross curve, every $\mathsf P$ self curve, and every off-diagonal $\mathsf Q$ curve is constant along the interval. One self-reading at any one $\mathsf Q$ vertex recovers $\varepsilon$, since every component of $v$ is nonzero. In particular $\varepsilon=0$ and $\varepsilon=1/6$ are distinct exact physical examples; realize each cable by $L=1$, $\kappa=\mu=a_{ij}=\beta_jw_{ij}>0$.
Within the one-group $|\mathsf P|=2$ class with fixed $\alpha$ and distinct columns, four columns are minimal for a nonzero fibre: $\alpha^{\mathsf T}w_j=r$ parametrizes a line, and any three distinct points give independent quadratic moment columns by the same Vandermonde argument.


## 追加锚（本行以下为增补区）

## 71. Exact finite sampling and the full two-vertex cross fibre

Work in the physical model of §§67–69: a finite connected labelled bipartite cable multigraph with parts $\mathsf P,\mathsf Q$, $n\ge2$ vertices, at least one edge, and every vertex measured with absolute calibration.
Each vertex has unknown mass $m_i>0$ and Robin ground $g_i\ge0$, with $u_i=g_i/m_i$; each cable has constant $\kappa_e,\mu_e,L_e>0$, effusivity $a_e=\sqrt{\kappa_e\mu_e}$ and thermal length $b_e=L_e\sqrt{\mu_e/\kappa_e}>0$.
Combine parallel cables with the same endpoints and thermal length by summing $a_e$, writing $a_{ij}(b)$; absent coefficients are zero. At $z=\sqrt{s}>0$, the physical impedance is $Z(z)=K(z)^{-1}$, where

$$
K_{ii}=m_i z^2+g_i+z\sum_{j,b}a_{ij}(b)\coth(bz),\qquad K_{ij}=-z\sum_b a_{ij}(b)\operatorname{csch}(bz)
$$

for opposite-part vertices, with zero off-diagonal entries within a part. Each cable conormal block has eigenvalues $a_ez\tanh(b_ez/2)>0$ and $a_ez\coth(b_ez/2)>0$; together with $\operatorname{diag}(m_i z^2)$ and nonnegative grounds this makes $K(z)$ positive definite, even if all grounds vanish.
All data below are exact, and a cross sample means the entire block $Z_{\mathsf P\mathsf Q}(z)$ at that shift. Distinct positive shifts $s$ correspond to distinct positive $z$.

**Theorem 71.1 (Universal finite-shift determination of the cross curve).** Compare two such systems on the same vertex labels and bipartition; their topology, lengths, masses and grounds may differ.
If the union of their represented thermal lengths has cardinality $q$, agreement at any $(4n-1)^{q+1}$ distinct positive shifts implies equality of all cross curves on $z>0$.
Consequently, in a class with at most $B$ distinct lengths per system, any $(4n-1)^{2B+1}$ distinct positive shifts determine the complete cross-curve equivalence class.

Proof. Introduce $x_b=e^{-bz}$ for every length in the union, put $d=\prod_b(1-x_b^2)>0$, and set $A=dK$, $A'=dK'$.
Using $\coth(bz)=(1+x_b^2)/(1-x_b^2)$ and $\operatorname{csch}(bz)=2x_b/(1-x_b^2)$ shows that every entry of either matrix is a real polynomial of degree at most two in each separate variable $z,x_b$.
Thus, for each cross entry, Cramer's rule gives

$$
Z_{ij}-Z'_{ij}=\frac{d\,N_{ij}}{\det A\det A'},\qquad N_{ij}=(\operatorname{adj}A)_{ij}\det A'-(\operatorname{adj}A')_{ij}\det A.
$$

The polynomial $N_{ij}$ has degree at most $4n-2$ in every separate variable. After substitution and collection of coincident scales it is

$$
F(z)=\sum_{\lambda}P_\lambda(z)e^{-\lambda z},\qquad \lambda=\sum_b k_b b,\quad k_b\in\{0,\ldots,4n-2\},\quad \deg P_\lambda\le4n-2.
$$

There are at most $(4n-1)^q$ distinct scales; arbitrary length collisions or resonances only reduce that number.
For completeness, a sum of $N$ distinct real exponential scales with nonzero polynomial coefficients of degrees $d_1,\ldots,d_N$ is nonzero and has at most $\sum_j(d_j+1)-1$ distinct zeros on any real interval.
Induct on $N$, the one-term assertion being the polynomial zero bound. Multiply by $e^{\lambda_1 z}$ and differentiate $r=d_1+1$ times.
The first term disappears; each other coefficient becomes $(\partial_z+\lambda_1-\lambda_j)^rP_j$, still nonzero of degree $d_j$, since $\lambda_1\ne\lambda_j$.
The induction hypothesis bounds the zeros of this nonzero derivative. Repeated Rolle's theorem, applied to any finite set of original zeros, adds at most $r$ and gives the asserted bound.
Hence a nonzero $F$ has at most $(4n-1)^{q+1}-1$ zeros. Positive definiteness makes both determinants nonzero, so the stated samples force every cross difference to vanish identically. $\square$

Attach one fixed known positive cable from each core vertex to its own named measured degree-one tip. The same result applies to cross Dirichlet-to-Neumann curves, with all lead lengths included in $q$.
Indeed $\Lambda_{ij}=-c_i(K_L^{-1})_{ij}c_j$, where $c_i=\ell_i z\operatorname{csch}(\beta_i z)>0$, $K_L=K+\operatorname{diag}(\ell_i z\coth(\beta_i z))$ and the lead effusivities $\ell_i$ and lengths $\beta_i$ are known and positive. Dividing by $-c_ic_j$ reduces to the same polynomial argument.
The bound is an exact uniqueness bound; it asserts neither optimal sample count nor numerical stability, and it does not remove cross-curve nonuniqueness.

**Theorem 71.2 (One represented length: exact fibre and sharp sixfold bound).** Take precisely two labelled vertices, one in each part, joined by at least one cable, with no observation leads.
The complete cross curve fixes the lengths and $w_b=a_{12}(b)/(m_1m_2)>0$ by Theorem 69.1. Define

$$
C=\sum_b w_b\coth(bz),\quad S=\sum_b w_b\operatorname{csch}(bz),\quad c=\sum_b w_b,\quad T=C^2-S^2.
$$

Put $M=m_1+m_2$, $X=m_1m_2$, $U=u_1+u_2$, $P=u_1u_2$ and $J=m_1u_1+m_2u_2$. The cross entry is strictly positive and determines

$$
D(z)=\frac{zS(z)}{Z_{12}(z)}=z^4+Mz^3C(z)+z^2\bigl(U+XT(z)\bigr)+JzC(z)+P.
$$

Indeed $K_{ii}=m_i(z^2+u_i)+XzC$ and $K_{12}=-XzS$, so $D=\det K/X$ by direct inversion.
Since $C-c$ and $T-c^2$ decay exponentially at infinity, the polynomial asymptote $z^4+cMz^3+\mathcal L z^2+cJz+P$ uniquely fixes $M,\mathcal L=U+c^2X,J,P$.
When there is only one represented length $b$, write $w=w_b=c$; then $T\equiv w^2$. The entire labelled aggregate thermal fibre is given by the following finite prescription.
Retain exactly the real roots $X$ satisfying

$$
(2J-MU(X))^2=(M^2-4X)\bigl(U(X)^2-4P\bigr),\qquad U(X)=\mathcal L-w^2X,
$$

and $0<X\le M^2/4$, $U(X)\ge0$, $U(X)^2\ge4P$.
For each retained root, assign to $(m_1,m_2)$ the roots of $y^2-My+X$, and to $(u_1,u_2)$ the roots of $y^2-U(X)y+P$, in exactly those orders for which

$$
(m_1-m_2)(u_1-u_2)=2J-MU(X);\qquad a_{12}(b)=Xw,\quad g_i=m_i u_i.
$$

These tests ensure positive masses and nonnegative grounds. The ordering identity is equivalent to $m_1u_1+m_2u_2=J$, so every listed configuration gives the prescribed $D$ and cross curve, and every configuration in the fibre is listed.
Each root contributes one simultaneous label-swap orbit of size at most two, also when either quadratic has a repeated root.
After division by four, the scalar equation is $X\bigl((\mathcal L-w^2X)^2-4P\bigr)-MJ(\mathcal L-w^2X)+J^2+M^2P=0$, a cubic with leading coefficient $w^4>0$. Thus there are at most six labelled aggregate thermal configurations.

This bound is attained with $b=w=1$, $M=4$, $\mathcal L=19/4$, $J=3/2$, $P=0$. For each $t\in\{1/2,3/2,2\}$ take

$$
(m_1,m_2)=(t,4-t),\qquad (u_1,u_2)=\left(\frac{3}{2t},0\right),\qquad a_{12}(1)=t(4-t).
$$

Here $U+X=19/4$ and $J=3/2$ in all three cases, while $X$ takes the distinct values $7/4,15/4,4$.
Their simultaneous label swaps give six distinct configurations, including two at $X=4$ because the grounds differ. All have the same full cross curve and are realized by one physical cable with $L=1$, $\kappa=\mu=a_{12}(1)$ and $g_i=m_i u_i\ge0$. $\square$

**Theorem 71.3 (Multiple lengths: recovery up to simultaneous label swap).** In the same two-vertex model, if at least two represented thermal lengths are distinct, the cross curve determines the aggregate thermal parameters up to simultaneous exchange of the two vertex labels.

Proof. The preceding extraction still fixes $M,\mathcal L,J,P$ and all $b,w_b$. For distinct positive $b,d$,

$$
\coth(bz)\coth(dz)-\operatorname{csch}(bz)\operatorname{csch}(dz)-1=\frac{\cosh((b-d)z)-1}{\sinh(bz)\sinh(dz)}>0.
$$

The equal-length terms vanish, so summing with the positive weights $w_bw_d$ gives $T(z)>c^2$ for every $z>0$.
Consequently $D-z^4-Mz^3C-\mathcal L z^2-JzC-P=Xz^2(T-c^2)$ determines $X$ at any positive $z$, and then $U=\mathcal L-c^2X$.
The two quadratics above recover the unordered mass and ground pairs; the ordering identity fixes their alignment. This leaves precisely one simultaneous swap orbit, possibly a singleton, with $a_{12}(b)=Xw_b$ and $g_i=m_i u_i$. $\square$

Within that orbit, self data separate the labels according to $Z_{11}-Z_{22}=\bigl((m_2-m_1)z^2+m_2u_2-m_1u_1\bigr)/\det K$.
A full self curve at one named vertex distinguishes every nontrivial swap; so do two distinct positive-shift self readings there. If the masses coincide, one self reading at any positive shift suffices; if they differ, at most one positive shift can fail.

These fibres concern aggregate thermal data. Equal-length parallel cables remain free to split effusivity positively; each individual $(a,b)$ has all physical realizations $L>0$, $\kappa=aL/b$, $\mu=ab/L$.
A known ratio $r=\mu/\kappa>0$ instead fixes $L=b/\sqrt r$, $\kappa=a/\sqrt r$, $\mu=a\sqrt r$; the sharp example already has known ratio and physical length. Theorem 71.1 transfers both two-vertex classifications to finite exact cross samples whenever the stated length bound is available.

## 追加锚（本行以下为增补区）

## 72. Sharp local stability, cubic cusps, and collisions in the single-length inverse

Use the two-vertex aggregate thermal model of §71.2. Write $p=(b,w,m_1,m_2,u_1,u_2)$ with $b,w,m_i>0$ and $u_i\ge0$. The cable effusivity is $A=wm_1m_2$ and the grounds are $g_i=m_i u_i$.
These coordinates are smoothly equivalent to $(b,A,m_1,m_2,g_1,g_2)$. Individual cable material/length gauges and parallel splittings remain outside this inverse.
Put $k=w^2$, $M=m_1+m_2$, $X=m_1m_2$, $U=u_1+u_2$, $L=U+kX$, $J=m_1u_1+m_2u_2$, $P=u_1u_2$ and $q=(b,w,M,L,J,P)$. Then
$$ Z_q(z)=\frac{zw\operatorname{csch}(bz)}{D_q(z)},\qquad D_q=z^4+wMz^3\coth(bz)+Lz^2+wJz\coth(bz)+P. $$

**Theorem 72.1 (Six samples give locally Lipschitz invariant recovery).** At every physical reference q0, fix distinct ti>0. For all sufficiently large fixed R,
the six samples Y(q)=(log Z_q(Rti))i have nonsingular q-Jacobian and give a local analytic inverse. Thus ||q-q0|| is comparable to ||Y(q)-Y(q0)||.
Proof. In column order b,w,M,L,J,P the exact logarithmic derivatives are, with c=coth(bz), s=csch(bz),
$$ -zc+\frac{w(Mz^4+Jz^2)s^2}{D},\quad \frac1w-\frac{(Mz^3+Jz)c}{D},\quad-\frac{wz^3c}{D},\quad-\frac{z^2}{D},\quad-\frac{wzc}{D},\quad-\frac1D. $$
Their respective leading terms at infinity are -z, 1/w, -w/z, -1/z², -w/z³, -1/z⁴, all with nonzero constants.
Multiply the six Jacobian columns by R^-1,1,R,R²,R³,R⁴. The limit has rows (-ti,1/w,-w/ti,-ti^-2,-w ti^-3,-ti^-4).
Multiplying row i by ti^4 gives a reversed monomial Vandermonde; consequently
$$ \det D_qY=R^{-9}\left(w\prod_i t_i^{-4}\prod_{i<j}(t_j-t_i)+O(R^{-1})\right)\ne0. $$
The inverse function theorem applies in an open q-neighborhood, even when the physical image has a boundary. Constants depend on the fixed shifts.
The six derivative functions are analytic and linearly independent on every open positive interval: an identity extends to all z>0 and their distinct leading orders eliminate coefficients successively.
Hence some six shifts inside any nondegenerate band I=[z-,z+] subset (0,infinity) also work. On such a band raw Z and log Z errors are locally equivalent. $\square$

**Theorem 72.2 (Complete sharp stability classification at a physical reference).** Set d=m1-m2, e=u1-u2, and let d0,e0 denote their reference values.
For p near p0 define delta=||Y(p)-Y(p0)||, with any six shifts from 72.1. The largest exponent alpha for which ||p-p0||<=C delta^alpha holds is:
(i) d0 e0!=0: alpha=1/r, where r in {1,2,3} is the multiplicity of X0 in the cubic F_q0 below;
(ii) exactly one of d0,e0 is zero: alpha=1;
(iii) d0=e0=0, m1=m2=m, u1=u2=u: alpha=1/2 if u!=k0 m²/4, and alpha=1/4 if u=k0 m²/4.
The same sharp exponents hold with delta replaced by sup_I |Z_p-Z_p0| on any such band. Each bound is centered at the fixed reference.
Proof of (i). Section 71.2 gives the exact cubic
$$ F_q(X)=X((L-kX)^2-4P)-MJ(L-kX)+J^2+M^2P=0,\qquad [X^3]F=k^2>0. $$
Factor F_q0(X)=(X-X0)^r H(X), H(X0)!=0. For a nearby physical p, F_q(X)=0 implies |F_q0(X)|<=C||q-q0||, so |X-X0|<=C delta^(1/r).
Recover U=L-kX, masses from M,X, and normalized grounds from U,P. Both discriminants are nonzero at p0, so choose their signs locally and recover p with the same bound.
Sharpness also holds for r=2,3: at a physical point F_X+k F_L=e², so F_L=e0²/k0>0 at a multiple root.
Fix b,w,M,J,P and solve F(X,L(X))=0 near X0. Then L(X)-L0=c(X-X0)^r+O((X-X0)^(r+1)), c!=0, while ||p(X)-p0|| is comparable to |X-X0|.
The recovered masses/grounds stay physical; if P0=0, the zero ground stays zero and the other stays positive. This path proves sharpness; a regular direction proves it for r=1.
Proof of (ii). If d0=0,e0!=0, F_X=e0²>0 gives X,U with error O(delta), then e is smooth and d=(2J-MU)/e has error O(delta).
If e0=0,d0!=0 and U0>0, F_X=k0 d0²U0/2>0; recover d smoothly and e=(2J-MU)/d with error O(delta).
If e0=U0=0, physical nonnegativity gives U<=J/min(mi)=O(delta), hence X=(L-U)/k and then both masses have error O(delta). Grounds do also. Regular physical paths show sharpness.
If "equal grounds" instead means g1=g2 with unequal masses, F_X=e²+k d(g1-g2)=e² gives Lipschitz recovery when the common ground is positive; the zero-ground boundary was just covered.
Proof of (iii). Since M,w have error O(delta), their variations can be absorbed into O(delta) below. Set h=U-2u and B=k0 m/2. Directly from L,J,P,
$$ h=k_0d^2/4+O(\delta),\quad d(e+Bd)=O(\delta),\quad e^2=k_0u d^2+k_0^2d^4/16+O(\delta). $$
If B²!=k0u, the quadratic pair (d(e+Bd), e²-k0u d²) has no common nonzero real zero. Compactness of the unit circle gives
d²+e²<=C(delta+d^4), and smallness absorbs d^4. Thus ||p-p0||=O(delta^1/2). Taking d=t,e=0,U=2u gives L-L0=-k0t²/4 and proves sharpness, including u=0.
If B²=k0u, put v=e+Bd. Then dv=O(delta) and k0²d^4/16=-2Bdv+v²+O(delta).
When d²>=delta>0, v²=O(delta²/d²)=O(delta), hence d^4=O(delta); when d²<delta the preceding equation for e² suffices. Thus d,e=O(delta^1/4), h=O(delta^1/2).
At delta=0 the same identities force d=e=h=0. Sharpness follows from the exact physical path
$$ d=t,\quad e=-Bt,\quad U=2u+k_0t^2/4,\quad M=2m,\quad b=b_0,\ w=w_0: \quad L=L_0,\ J=J_0,\ P=P_0+k_0^2t^4/64. $$
Here u=k0m²/4>0, so both grounds stay strictly positive. Sharpness for the band norm follows because all displayed paths change the response by O(t^(1/alpha)) uniformly on I; 72.1 proves the upper bounds. QED.

**Corollary 72.3 (An exact physical cubic cusp).** Fix b,w,a0>0 and M=3a0, J=w²a0³, P=0. For a near a0 put
$$ m_1=a,\quad m_2=M-a,\quad u_1=J/a,\quad u_2=0,\quad A=wa(M-a),\quad g_1=J,\quad g_2=0. $$
Then L(a)=J/a+w²a(M-a), and the exact identity is
$$ L(a)-L(a_0)=-\frac{w^2(a-a_0)^3}{a},\qquad L(a_0)=3w^2a_0^2. $$
At the reference X0=2a0² and F_q0(X)=w^4(X-2a0²)^3. Both mass and ground pairs are unequal, so 72.2(i) gives the sharp O(delta^1/3) bound with all six invariants unknown.
In particular b=w=a0=1 gives p0=(1,1,1,2,1,0), q0=(1,1,3,3,1,0), and L(1+t)=3-t³/(1+t).
Strict positivity does not remove the cubic cusp: b=w=1, (m1,m2)=(1,2), (u1,u2)=(3/4,1/4) give (M,L,J,P)=(3,3,5/4,3/16) and F=(X-2)^3.
Both gi are positive. The fixed-b,w,M,J,P path in 72.2 has L-L0=-4(X-2)^3+O((X-2)^4), proving the same sharp exponent inside the positive cone.

**Theorem 72.4 (Deterministic noise, including choices made after previous observations).** On the cusp slice in 72.3 with b,w,M,J fixed and P=0,
restricted to a sufficiently small fixed closed a-interval containing a0, the minimax physical-tuple error under absolute noise <=epsilon is Theta(epsilon^1/3).
One fixed positive-shift sample suffices for the upper bound; the lower bound holds even if the entire response on all z>0 is supplied with uniform error <=epsilon.
Proof of the lower bound. Choose $p_0$ and $p_t$ from 72.3 at $a_0$ and $a_0+t$, with $t>0$ small, before any shift is selected. Their tuple distance is at least t, and exactly
$$
 Z_t(z)-Z_0(z)=-\frac{wz^3\operatorname{csch}(bz)\,[L(a_0+t)-L(a_0)]}{D_t(z)D_0(z)}.
$$
All denominator coefficients are nonnegative. Since $z\coth(bz)\ge1/b$, each denominator is at least $wJ/b$ and at least $z^4$. Also $\operatorname{csch}(bz)\le1/(bz)$. The multiplier of $|L(a_0+t)-L(a_0)|$ is therefore bounded uniformly on all $z>0$, using the first denominator bound for $z\le1$ and the second for $z\ge1$. Thus $\sup_{z>0}|Z_t(z)-Z_0(z)|\le C t^3$. Choose $t=(2\varepsilon/C)^{1/3}$. The single midpoint response $(Z_t+Z_0)/2$ is admissible for either fixed tuple.
Every adaptive schedule receives the same transcript; the triangle inequality forces worst-case error at least t/2, also in expectation for randomized procedures. No pair depends on the chosen sample locations.
For the upper bound, a fixed-shift response has a nonzero L derivative and hence estimates L to O(epsilon). Moreover |L'(a0+h)| is comparable to h² locally.
Integrating h² over an interval of length s gives at least s³/12, so |a-a'|³<=C|L(a)-L(a')|. Clipping to the physical slice gives the asserted minimax upper bound. QED.

**Proposition 72.5 (What fails when all six invariants are free).** At the cubic reference, restrict to a fixed small neighborhood of p0. The radius of the local physical feasible set for data within delta of its exact data is Theta(delta^1/3).
This follows from 72.2 and the same predetermined pair; its uniform all-positive-shift bound also supplies an Omega(epsilon^1/3) noise lower bound in the full model.
However no fixed full physical neighborhood admits a consistent tuple estimator, even modulo simultaneous label swap, because exact three-orbit aliases occur arbitrarily near p0.
Indeed set b=w=1, M=3, J=1, L=3+ell, P=-ell-2ell², with ell<0 sufficiently small, and write X=2+y. Then exactly
$$ F_q(2+y)=y\bigl(y^2-2\ell y+2\ell+9\ell^2\bigr). $$
Its three distinct real roots are y=0 and y=ell +/- sqrt(-2ell-8ell²). Each satisfies the physical tests of §71.2 for small |ell|: X near 2, U near 1, and P>0.
Choose m1 near 1, m2 near 2 and u1 near 1, u2 near 0 with the prescribed alignment; positivity follows from U>0,P>0 and the nonzero discriminants. All three tuples have the identical full curve.
Any fixed neighborhood contains one such separated pair, forcing a positive error floor at arbitrarily small noise. Thus a full-model Theta(epsilon^1/3) minimax assertion would be false.
The valid conclusions are the sharp reference-centered modulus, the sharp minimax theorem on the specified injective cusp slice, and finite-fibre recovery as in §71.2.

The simultaneous-collision example $b=w=m=1$, $u=1/4$ has $(M,L,J,P)=(2,3/2,1/2,1/16)$ and $F=(X-1)^3$. Its physical exponent is $1/4$ by Theorem 72.2(iii).
Its sharp path is mi=1+/-t/2, (u1,u2)=(1/4-t/4+t²/8,1/4+t/4+t²/8), with only P changing, by t^4/64. The shift derivative with respect to $P$ is nonzero at each fixed positive shift.

**Corollary 72.6 (Sharp noise rate at the simultaneous collision).** On the displayed quartic family with $t\in[0,t_0]$ for sufficiently small $t_0>0$, the minimax physical-tuple error is $\Theta(\varepsilon^{1/4})$. One fixed positive shift suffices to attain the rate. The same lower bound holds for observations on the whole positive axis with uniform error at most $\varepsilon$.

*Proof.* The denominator changes only by $t^4/64$, and it remains bounded below by $z^4+P_0$ with $P_0=1/16$. The response difference divided by $t^4/64$ is therefore uniformly bounded on $z>0$, by $z\operatorname{csch}z\le1$ and positivity. The midpoint construction of Theorem 72.4 with a predetermined pair $0,t$ gives the lower bound. At a fixed shift invert the response for $P$, clip to the observed family and use $|t^4-v^4|\ge|t-v|^4$ for $t,v\ge0$ to obtain the upper bound. $\square$

## 追加锚（本行以下为增补区）

## 73. Same-port self readings and sharp inverse rates

Use the two-vertex, one-represented-length aggregate model of §§71–72 without observation leads. Put $k=w^2$, $M=m_1+m_2$, $X=m_1m_2$, $U=u_1+u_2$, $L=U+kX$, $J=m_1u_1+m_2u_2$, and $P=u_1u_2$. Define $C(z)=w\coth(bz)$ and $S(z)=w\operatorname{csch}(bz)$. In the physical response the cross entry is $Z_{12}(z)=zS(z)/D(z)>0$, with
$$
 D(z)=z^4+Mz^3C(z)+Lz^2+JzC(z)+P.
$$
Taking the diagonal entry of the same inverse gives
$$
 Z_{11}(z)=\frac{(z^2+u_2)/m_1+zC(z)}{D(z)},\qquad
 H(z)=zS(z)\frac{Z_{11}(z)}{Z_{12}(z)}-zC(z)=\frac{z^2+u_2}{m_1}.
 \tag{73.1}
$$
The normalized read $H$ is locally Lipschitz in the raw data and the six cross invariants at every physical reference and fixed positive $z$.

**Theorem 73.1 (Two fixed self shifts are sufficient and necessary).** The complete cross curve and two readings at the same named port at arbitrary distinct positive shifts determine the labelled aggregate tuple. At every physical reference the two self reads combined with six cross shifts from Theorem 72.1 give a locally Lipschitz inverse. Every prescribed single fixed self shift admits an alias with strictly positive grounds. Given exact cross data, a self shift chosen outside a finite exceptional list separates the entire cross fibre.

*Proof.* At port 1, two values of $H$ determine the slope $1/m_1$ and intercept $u_2/m_1$ of the line in $z^2$. Then $m_2=M-m_1$ and $u_1=(J-m_2u_2)/m_1$. All divisions are by nonzero quantities at the reference, proving local stability by Theorem 72.1. At port 2 exchange the indices.

For prescribed $q=z_0^2>0$ choose $m_1=1$, $m_2=2$, $u_2>0$ and $u_1=q+2u_2$. Simultaneously exchange the two labels. The cross curve is invariant and $(q+u_2)/m_1=(q+u_1)/m_2$, so (73.1) makes the designated self reading invariant. Both configurations are physical with arbitrary fixed $b,w>0$.

For the final claim, use the finite cross fibre of Theorem 71.2. Distinct members have distinct affine lines $H$ because equality of these lines gives $m_1,u_2$ and hence the whole tuple. Each unordered pair has at most one positive intersection in $z^2$. Avoid these intersections. $\square$

**Theorem 73.2 (One self reading at a simultaneous collision).** Take $m_1=m_2=m>0$ and $u_1=u_2=u\ge0$ at a fixed reference, and add the raw self reading at port 1 and $z_0>0$ to any six cross readings chosen as in Theorem 72.1. Write $q=z_0^2$. The sharp exponent for physical-tuple error relative to this reference is
$$
 \begin{cases}
  1 & u=0,\\
  1/3 & u=km^2/4\ \text{and}\ q=u,\\
  1/2 & u>0\ \text{in the other cases}.
 \end{cases}
 \tag{73.2}
$$

*Proof.* Let $\delta$ be the data norm relative to the reference. Theorem 72.1 and (73.1) give $O(\delta)$ control of $b,w,M,L,J,P,H$ relative to their reference values. In expressions below $b,w,k,m,u,q$ without perturbations denote the fixed reference, $d=m_1-m_2$, $e=u_1-u_2$, $h=U-2u$, $B=km/2$ and $A=(q+u)/m$. The identities $X=(M^2-d^2)/4$, $2J=MU+de$ and $2m_1H=2q+U-e$ give
$$
 h=kd^2/4+O(\delta),\qquad d(e+Bd)=O(\delta),\qquad e+Ad=h+O(\delta).
 \tag{73.3}
$$
Also $4P=U^2-e^2$, so $e^2=ku d^2+k^2d^4/16+O(\delta)$. If $u=0$, nearby nonnegative grounds give $U\le J/\min_i m_i=O(\delta)$ and $|e|\le U$. The last relation in (73.3) gives $d=O(\delta)$ since $A=q/m>0$. A change of $b$ alone supplies a regular physical path and shows sharpness.

If $u>0$ and $A\ne B$, (73.3) gives $(B-A)d^2+kd^3/4=O(\delta)$, hence $d,e=O(\delta^{1/2})$ locally. If $A=B$ and $u\ne km^2/4$, substituting $e=-Ad+O(d^2+\delta)$ into the equation for $e^2$ gives $(A^2-ku)d^2=O(|d|^3+\delta)$, with nonzero coefficient. This gives the same rate. In the remaining case $A=B$ and $u=km^2/4$, one has $q=u$ and (73.3) gives $kd^3/4=O(\delta)$. It follows that $d,e=O(\delta^{1/3})$.

For sharpness at positive $u$, use the exact physical family with $b,w,M,L$ and normalized read $H=A$ fixed. Parameterize it by $d$ and set
$$
 U=2u+kd^2/4,\qquad e=-Ad+kd^2/4.
 \tag{73.4}
$$
Both grounds and masses remain positive for all sufficiently small $|d|$. Its changing cross invariants are exactly
$$
 J-J_0=\frac{B-A}{2}d^2+\frac{k}{8}d^3,\qquad
 P-P_0=\frac{ku-A^2}{4}d^2+\frac{Ak}{8}d^3.
 \tag{73.5}
$$
The data change to order $d^2$, or to order $d^3$ when the two quadratic coefficients vanish at the indicated resonance. The raw self changes to the same order because its ratio to $Z_{12}$ at $z_0$ is fixed. The parameter distance is at least a constant times $|d|$. This proves sharpness in both cases. $\square$

**Corollary 73.3 (Signed-slice stability and exact aliases).** Let $u>0$ and restrict to a sufficiently small fixed signed interval of the family (73.4). If $kq\ne A^2$, or if $u=km^2/4$ and $q=u$, the worst error under uniform bounded noise $\varepsilon$ in the cross curves and the fixed self is $\Theta(\varepsilon^{1/3})$. Six fixed positive cross shifts suffice to attain the rate. If $0<u<km^2/4$, the two positive roots
$$
 q^2+(2u-km^2)q+u^2=0
 \tag{73.6}
$$
instead give exact distinct signed-slice configurations arbitrarily near the reference with identical cross curves and designated self, even up to simultaneous label exchange.

*Proof.* The coefficient matrix from $(d^2,d^3)$ to $(J-J_0,P-P_0)$ in (73.5) has determinant $k(kq-A^2)/32$. With nonzero determinant, stable recovery of the cross invariants on a sufficiently small slice gives $d^3$ to $O(\varepsilon)$. The real cube root is uniformly $1/3$-Hölder. In the resonant case the first quadratic coefficient vanishes and $J-J_0=kd^3/8$, giving the same conclusion.

For the lower bound choose a pair $d,-d$ before the observations. The differences of $J,P$ are $O(|d|^3)$. With $b,w$ fixed and $J_0,P_0>0$, nearby $D(z)$ is bounded below by $c+z^4$ for some $c>0$. The difference of the cross curves is therefore uniformly $O(|d|^3)$ for all $z>0$, by the inverse formula and the elementary bounds on $zS(z)$ and $zC(z)$. The fixed self reading has the same bound by (73.1). Their common midpoint is admissible under noise $\varepsilon$ at every shift after taking $|d|=c'\varepsilon^{1/3}$. This forces the lower bound for all adaptive choices of cross shifts, also in expected error under private randomization.

When (73.6) holds and $u<km^2/4$, $B-A\ne0$. Both components in (73.5) then depend on a single scalar of the form $a_2d^2+a_3d^3$, with $a_2a_3\ne0$. On opposite sides of zero its local ranges overlap with equal nonzero data at two distinct $d$ values. These values have different absolute magnitudes, since the cubic term is odd and nonzero. Their masses consequently differ even as unordered pairs, proving the alias claim. $\square$

## 追加锚（本行以下为增补区）

## 74. Complete three-vertex cross fibres and a degree-one boundary alias

This section continues §§67–73 at source revision `8c20818deaa895b12abf943b6530a199cd12a163` of `trureturing-source-theories`, using their physical, absolutely calibrated impedance convention. The extraction and two-vertex arguments needed below are recalled explicitly. The classification concerns precisely three labelled core vertices $0,1,2$, with bipartition $\{0\}\mid\{1,2\}$, at least one cable from $0$ to each leaf, and no other edges, loops or observation leads. All masses, grounds, cable counts and cable parameters are unknown. The separate boundary construction below includes unknown observation leads and has a different observation model.

On each cable, conductivity $\kappa_e$, heat capacity density $\mu_e$ and physical length $L_e$ are positive constants. Vertex masses satisfy $m_i>0$ and Robin grounds satisfy $g_i\ge0$. Write
$$
a_e=\sqrt{\kappa_e\mu_e},\qquad b_e=L_e\sqrt{\mu_e/\kappa_e},\qquad u_i=g_i/m_i.
$$
Aggregate equal-length parallel cables at each pair into $a_{0j}(b)$, and put
$$
w_j(b)=\frac{a_{0j}(b)}{m_0m_j},\quad
F_j(z)=z\sum_b w_j(b)\coth(bz),\quad
G_j(z)=z\sum_b w_j(b)\operatorname{csch}(bz),\quad
h_j=z^2+u_j+m_0F_j,\qquad j=1,2.
$$
Each $w_j$ is a nonzero, nonnegative function of finite positive-length support; missing coefficients are zero. Data are the two full curves $Z_{01}(z),Z_{02}(z)$ for $z=\sqrt{s}>0$, where inputs are total vertex heat currents and outputs are temperatures, with zero applied current at unused vertices and zero initial state.

**Theorem 74.1 (Physical reduction and recoverable layers).** The physical impedance is $Z=K^{-1}$, where
$$
\begin{aligned}
A_0&=m_0(z^2+u_0+m_1F_1+m_2F_2),\\
K&=\begin{pmatrix}
A_0&-m_0m_1G_1&-m_0m_2G_2\\
-m_0m_1G_1&m_1h_1&0\\
-m_0m_2G_2&0&m_2h_2
\end{pmatrix},\\
S&=A_0-m_0^2\sum_{j=1}^2\frac{m_jG_j^2}{h_j}>0.
\end{aligned}
$$
In particular,
$$
Z_{00}=S^{-1},\qquad Z_{0j}=\frac{m_0G_j}{h_jS}>0,\qquad
Z_{jj}=\frac1{m_jh_j}+\frac{(m_0G_j/h_j)^2}{S}. \tag{74.1}
$$
The cross curves determine every length and coefficient $w_j(b)$ and, at every represented length,
$$
\begin{aligned}
\sigma_{01}(b)&=(m_0+m_1)w_1(b)+m_2w_2(b),\\
\sigma_{02}(b)&=m_1w_1(b)+(m_0+m_2)w_2(b).
\end{aligned} \tag{74.2}
$$
No rational independence of lengths is required.

*Proof.* The interval equation $\kappa v''=z^2\mu v$ has outward conormal block
$$
az\begin{pmatrix}\coth(bz)&-\operatorname{csch}(bz)\\-\operatorname{csch}(bz)&\coth(bz)\end{pmatrix}.
$$
Its eigenvalues are $az\tanh(bz/2)$ and $az\coth(bz/2)$, both positive. Summing cable blocks and adding $\operatorname{diag}(m_i z^2+g_i)$ proves $K>0$, and block inversion gives (74.1).

Here is the layer extraction of §69.1 with its normalization. Extend $w$ symmetrically by $w_{0j}=w_{j0}=w_j$ and set all other $w_{iv}$ to zero. Let $M=\operatorname{diag}(m_i)$, $U=\operatorname{diag}(u_i)$, $t=z^{-1}$, and
$$
r_i(b)=\sum_v m_vw_{iv}(b),\quad R_i=\sum_b r_i(b)\coth(bz),\quad
W_{ij}=\sum_b w_{ij}(b)\operatorname{csch}(bz).
$$
Then $K=M^{1/2}z^2(I+tD+t^2U)M^{1/2}$, with $D_{ii}=R_i$ and $D_{ij}=-\sqrt{m_im_j}W_{ij}$. Bipartiteness gives, across the parts,
$$
(z^2Z)_{ij}=tW_{ij}-t^2W_{ij}(R_i+R_j)+O(t^3). \tag{74.3}
$$
To separate these coefficients, take the finite union of two candidates' lengths and introduce $x_b=e^{-bz}$. The rational formulas for $\coth$ and $\operatorname{csch}$ make the normalized inverse analytic near $(t,x)=(0,0)$. Group its convergent power series by exponential scale $\lambda=\sum_b n_bb$. These scales are locally finite and each grouped coefficient is analytic in $t$. If the evaluated difference vanishes and a grouped coefficient is nonzero, choose its least scale. After multiplication by $e^{\lambda z}$, all later scales are exponentially small, whereas that coefficient at $t=1/z$ has a nonzero polynomial leading order. This is impossible. The tail estimate follows from absolute convergence on a common polydisc, evaluated at one sufficiently large fixed $z_0$, and the gap to the next scale. Thus every grouped coefficient vanishes, including each of its $t$ coefficients.

In the first layer, the smallest length at which $w_{ij}$ differs has an uncancelled contribution $2\Delta w_{ij}(b)e^{-bz}$; shorter odd-multiple contributions already cancel. Hence all $w_{ij}$ agree. Divide the negative second layer by the positive first layer $W_{ij}$ to recover $R_i+R_j$. In a finite sum of $\coth(bz)$, first subtract its constant limit at infinity and then take the smallest length with a nonzero coefficient. Its term $2e^{-2bz}$ cannot cancel. This recovers all $r_i(b)+r_j(b)$ and gives (74.2). Coincident exponential scales were grouped throughout. $\square$

We shall also use independence of $1$ and the finitely many functions $z\coth(bz)$ at distinct positive lengths. A vanishing linear combination first has zero linear and constant asymptotes. The smallest remaining length then has a nonzero leading term $2cz e^{-2bz}$, a contradiction. In particular, $F_1-F_2$ is constant only if $w_1=w_2$.

**Theorem 74.2 (Uniqueness outside the twin locus).** If $w_1\ne w_2$ or $u_1\ne u_2$, the two cross curves determine the entire labelled aggregate configuration uniquely, including all masses and grounds. This conclusion does not require full rank of the second-layer mass system.

*Proof.* Suppose first $w_1\ne w_2$. From (74.2),
$$
\sigma_{01}-\sigma_{02}=m_0(w_1-w_2),\qquad
E_b=m_1w_1(b)+m_2w_2(b)
$$
determine $m_0$ and $E$. The data also give
$$
R(z)=\frac{Z_{01}G_2}{Z_{02}G_1}=\frac{h_2}{h_1}.
$$
For any second candidate, let $\delta_j=u'_j-u_j$. Equality of $R$ implies $\delta_2h_1-\delta_1h_2=0$. Since $F_j=O(z)$, division by $z^2$ and passage to infinity give $\delta_1=\delta_2=\delta$. Thus
$$
\delta\bigl[u_1-u_2+m_0(F_1-F_2)\bigr]=0.
$$
Independence forces $\delta=0$. Both $h_j$ are known, and hence so is $S=m_0G_1/(h_1Z_{01})$. Moreover,
$$
u_0=\lim_{z\to\infty}\left(\frac{S(z)}{m_0}-z^2-z\sum_b E_b\right). \tag{74.4}
$$
Indeed the errors in the $F_j$ asymptotes and the terms $G_j^2/h_j$ decay exponentially up to polynomial factors.

If $w_1,w_2$ are linearly independent, $E$ fixes both leaf masses. Otherwise $w_2=cw_1$ for some $c>0$, $c\ne1$. Then $E$ fixes $T_c=m_1+cm_2$. Put
$$
B_j=F_j-\frac{m_0G_j^2}{h_j},\qquad
V=\frac S{m_0}-z^2-u_0=m_1B_1+m_2B_2.
$$
Direct subtraction gives
$$
B_1-B_2/c=\frac{m_0G_1^2\bigl((c-1)z^2+cu_1-u_2\bigr)}{h_1h_2}. \tag{74.5}
$$
This is nonzero except at possibly one positive shift. At any other shift,
$$
m_1=\frac{V-T_cB_2/c}{B_1-B_2/c},\qquad m_2=(T_c-m_1)/c.
$$

Now suppose $w_1=w_2=w$ but $u_1\ne u_2$, and write $F,G$ for the common functions. Equation (74.2) determines $M=m_0+m_1+m_2$. Comparing another candidate, put $d=m'_0-m_0$ and $\delta_j=u'_j-u_j$. Equality of $h_2/h_1$ gives
$$
dF(u_1-u_2)+(\delta_2-\delta_1)(z^2+m_0F)+\delta_2u_1-\delta_1u_2=0.
$$
The $z^2$ term gives $\delta_1=\delta_2=\delta$, and the remaining identity gives $dF+\delta=0$. Independence yields $d=\delta=0$. Consequently $T=m_1+m_2=M-m_0$, both $h_j$, and $S$ are known; (74.4), with $E_b=Tw(b)$, fixes $u_0$. Finally,
$$
B_1-B_2=\frac{m_0G^2(u_1-u_2)}{h_1h_2}\ne0
$$
and, with $B_j,V$ defined as above, $V=m_1B_1+m_2B_2$ together with the known sum $T$ fixes both masses. Recover $a_{0j}(b)=m_0m_jw_j(b)$ and $g_i=m_iu_i$. $\square$

**Theorem 74.3 (Complete exceptional fibre).** The only non-singleton fibres occur on the twin locus
$$
w_1=w_2=w,\qquad u_1=u_2=u. \tag{74.6}
$$
Collapse the leaves into mass $T=m_1+m_2$ and normalized ground $u$. For each tuple $(m_0,T,u_0,u,w)$ in the resulting two-vertex cross fibre, the complete three-vertex fibre contains exactly the interval
$$
\begin{gathered}
0<t<T,\qquad m_1=t,\quad m_2=T-t,\quad u_1=u_2=u,\\
a_{01}(b)=m_0tw(b),\quad a_{02}(b)=m_0(T-t)w(b),\\
g_0=m_0u_0,\quad g_1=tu,\quad g_2=(T-t)u.
\end{gathered} \tag{74.7}
$$
There are at most six such connected components at one represented length, and at most two at two or more distinct lengths. In the latter case the bases are precisely a simultaneous centre/total-leaf swap orbit; there is one component exactly when that orbit is a singleton. The alternatives are detectable: the first layer gives the profiles, and when they agree, $Z_{01}/Z_{02}\equiv1$ holds exactly when $u_1=u_2$.

*Proof.* In (74.6), put $h=z^2+u+m_0F$. Formula (74.1) becomes
$$
Z_{01}=Z_{02}=\frac G D,\qquad
D=(z^2+u_0+TF)(z^2+u+m_0F)-m_0TG^2. \tag{74.8}
$$
This is exactly the cross inverse of
$$
\begin{pmatrix}m_0(z^2+u_0)+m_0TF&-m_0TG\\-m_0TG&T(z^2+u)+m_0TF\end{pmatrix},
$$
whose determinant is $m_0TD$. Conversely every candidate with these data has the same $w$ and ratio one, so is itself twin. Collapse and positive splitting therefore give precisely (74.7).

For completeness the finite collapsed fibre can be solved explicitly, as in §§71.2–71.3. Set
$$
\begin{gathered}
C=F/z,\quad Q=G/z,\quad c=\sum_b w(b),\quad \Theta=C^2-Q^2,\\
M=m_0+T,\quad X=m_0T,\quad U=u_0+u,\quad J=m_0u_0+Tu,\quad P=u_0u.
\end{gathered}
$$
Then
$$
D=z^4+Mz^3C+z^2(U+X\Theta)+JzC+P.
$$
Its polynomial asymptote fixes $M,\mathcal L=U+c^2X,J,P$, since $C-c$ and $\Theta-c^2$ decay exponentially. At one length, write $k=w^2$; then $\Theta=k$. Retain exactly the real roots of
$$
\Phi(X)=X\bigl((\mathcal L-kX)^2-4P\bigr)-MJ(\mathcal L-kX)+J^2+M^2P=0 \tag{74.9}
$$
with $0<X\le M^2/4$, $U=\mathcal L-kX\ge0$, and $U^2\ge4P$. For each, take masses as the roots of $y^2-My+X$ and grounds as the roots of $y^2-Uy+P$, retaining exactly the orders satisfying
$$
(m_0-T)(u_0-u)=2J-MU. \tag{74.10}
$$
Here $P\ge0$ because the data are physical. These tests give positive masses, nonnegative grounds, and exactly the prescribed invariants. Equation (74.9) is equivalent to the square of (74.10), using the two discriminants. Each root contributes one simultaneous swap orbit of size at most two, including repeated-discriminant cases. The cubic has leading coefficient $k^2>0$, proving the six-base bound.

At multiple lengths, for $b\ne d$,
$$
\coth(bz)\coth(dz)-\operatorname{csch}(bz)\operatorname{csch}(dz)-1
=\frac{\cosh((b-d)z)-1}{\sinh(bz)\sinh(dz)}>0.
$$
Equal-length terms vanish, so $\Theta>c^2$. Thus
$$
X=\frac{D-z^4-Mz^3C-\mathcal Lz^2-JzC-P}{z^2(\Theta-c^2)}
$$
is determined at any positive shift. Recover $U=\mathcal L-c^2X$ and use the same quadratics and alignment identity. Exactly one swap orbit remains. Finally projection to the finite set of collapsed tuples separates the intervals (74.7); each interval is connected and is therefore exactly one connected component. $\square$

**Theorem 74.4 (Sharp six and two components with positive grounds).** Both component bounds in Theorem 74.3 are attained with strictly positive masses, grounds, conductivities and densities, even with known material ratio $\mu/\kappa=1$.

*Proof.* For six components take one length $b=1$, $w=1$, and
$$
M=3,\qquad \mathcal L=\frac{611}{204},\qquad J=1,\qquad P=\frac{101}{20808}.
$$
The cubic factors exactly as
$$
\Phi(X)=\frac{(X-2)(68X-129)(204X-427)}{13872}.
$$
For $X\in\{2,129/68,427/204\}$ put
$$
U=\mathcal L-X,\quad d=\sqrt{M^2-4X},\quad e=\frac{2J-MU}{d},\qquad
(m_0,T)=\left(\frac{M+d}{2},\frac{M-d}{2}\right),\quad
(u_0,u)=\left(\frac{U+e}{2},\frac{U-e}{2}\right).
$$
The respective values are
$$
U=\frac{203}{204},\frac{56}{51},\frac{46}{51};\qquad
M^2-4X=1,\frac{24}{17},\frac{32}{51};\qquad
U^2-4P=\frac{4489}{4624},\frac{121}{102},\frac{27}{34}.
$$
In each case $(M^2-4X)(U^2-4P)=(2J-MU)^2$. Hence $e^2=U^2-4P<U^2$, so both normalized grounds are positive. Include each simultaneous swap. The distinct products $X$ and nonzero mass discriminants give six distinct bases, hence six full intervals (74.7). Realize each edge by $L=1$ and $\kappa=\mu=m_0m_j$.

For two components take $w(1)=w(2)=1$ and collapsed tuples
$$
(m_0,T,u_0,u)=(1,4,2,3),\qquad (4,1,3,2).
$$
They are distinct swaps and, by Theorem 74.3, exhaust the bases. Split each $T$ positively. At each pair use cables with $L=1,2$ and $\kappa=\mu=m_0m_j$. All parameters and grounds are positive. Multiple lengths remove additional collapsed aliases, but not the twin split. $\square$

**Theorem 74.5 (Finite exact acquisition).** In the class where each three-vertex candidate has at most $B$ distinct thermal lengths, cross blocks at any $11^{2B+1}$ distinct positive shifts determine exactly the fibre classified above. This inherited bound is neither an optimality nor a stability assertion.

*Proof.* This is Theorem 71.1 with $n=3$; its zero-count argument is short. For two candidates with $q\le2B$ lengths in their union, put $x_b=e^{-bz}$, $d=\prod_b(1-x_b^2)$, $A=dK$ and $A'=dK'$. Every matrix entry has degree at most two separately in $z$ and each $x_b$. Cramer's rule writes each cross difference as
$$
\frac{dN}{\det A\det A'},\qquad
N=(\operatorname{adj}A)_{ij}\det A'-(\operatorname{adj}A')_{ij}\det A.
$$
The separate degrees of $N$ are at most ten. After substitution it is a sum of at most $11^q$ distinct real exponential scales, with polynomial coefficients of degree at most ten. A nonzero sum $\sum_{\lambda}P_\lambda(z)e^{-\lambda z}$ has at most $\sum_\lambda(\deg P_\lambda+1)-1$ distinct zeros on an interval: multiply by one exponential, differentiate one more time than its polynomial degree, and apply induction and repeated Rolle's theorem. The other polynomial coefficients retain their degrees and remain nonzero because their exponential rates differ. Thus $11^{q+1}$ zeros force identity. Positive definiteness excludes denominator zeros. Apply Theorems 74.2–74.3. $\square$

**Theorem 74.6 (Self augmentation of the exceptional fibre).** The full cross curves, two centre self readings at distinct positive shifts, and one leaf self reading at any positive shift determine the entire labelled twin configuration. Within a fixed collapsed component, one leaf self reading is necessary and sufficient; no number of centre self readings identifies its leaf split.

*Proof.* With $D=G/Z_{01}$ from (74.8), direct inversion gives
$$
DZ_{00}-F=\frac{z^2+u}{m_0}.
$$
Two shifts recover the slope $1/m_0$ and intercept $u/m_0$. The cross invariants $M,J$ give $T=M-m_0$ and $u_0=(J-Tu)/m_0$. Thus $h,S$ are known, and (74.1) gives
$$
m_1=\left\{h\left[Z_{11}-\frac{(m_0G/h)^2}{S}\right]\right\}^{-1},\qquad m_2=T-m_1.
$$
The bracket is positive. The centre self $S^{-1}$ is independent of the split, proving necessity within a component. No optimal global count is asserted. $\square$

**Theorem 74.7 (An exact degree-one boundary alias).** There are two positive heat-cable systems on the same labelled metric tree with exactly three degree-one tips, identical edge lengths, known common ratio $\mu/\kappa=1$, positive vertex masses and grounds, and common total heat capacity $47/3$, whose complete cross impedances from one tip to the other two coincide. Their unordered leaf core mass pairs differ. Equality holds at all positive Laplace shifts and heat ages, and for all locally integrable causal current inputs at the source tip. A parallel-core-edge version has two represented core lengths and common total capacity $71/3$. In either version one receiving-tip self reading separates the displayed pair at every positive shift.

*Proof.* Start with centre $o$ and leaves $v_1,v_2$; attach a tip $p_i$ to each core vertex $i$. Set the mass and ground at both $o,p_o$ equal to one, and
$$
(t_1,t_2)=(1,3)\text{ in system I},\qquad (t_1,t_2)=(2,2)\text{ in system II},\qquad
m_{v_j}=g_{v_j}=m_{p_j}=g_{p_j}=t_j.
$$
The edge $o v_j$ has $L=1$ and $\kappa=\mu=t_j$. All tip leads have length $\beta=1/3$; their $\kappa=\mu$ equal one on $op_o$ and $t_j$ on $v_jp_j$. These tips are precisely the degree-one vertices. For the two-core-length version add, at each pair $ov_j$, an edge with $L=2$ and $\kappa=\mu=t_j$. That version has cycles and is not asserted to be a tree.

Put $T=t_1+t_2=4$ and
$$
F=z\coth z,\quad G=z\operatorname{csch}z,\quad
\ell=z\coth(\beta z),\quad c=z\operatorname{csch}(\beta z),\quad f=-G,
$$
replacing $F,G$ by $z(\coth z+\coth(2z)),z(\operatorname{csch}z+\operatorname{csch}(2z))$ in the second version. In the order $(o,p_o),(v_1,p_1),(v_2,p_2)$, the centre block and unscaled leaf block are
$$
C=\begin{pmatrix}z^2+1+TF+\ell&-c\\-c&z^2+1+\ell\end{pmatrix},\qquad
B=\begin{pmatrix}z^2+1+F+\ell&-c\\-c&z^2+1+\ell\end{pmatrix}.
$$
The leaf blocks are $t_jB$, and the centre/leaf blocks are $t_jf ee^{\mathsf T}$ with $e=(1,0)^{\mathsf T}$. These are the exact interval conormal matrices, so the full matrix is positive definite. Write $B^{-1}=(b_{kl})$ and
$$
A=C-Tf^2b_{11}ee^{\mathsf T}>0.
$$
Unit current at $p_o$, with zero current elsewhere, gives
$$
x=\binom{V_o}{V_{p_o}}=A^{-1}\binom{0}{1},\qquad
\binom{V_{v_j}}{V_{p_j}}=-fB^{-1}eV_o.
$$
The factor $t_j$ cancels in each branch, and the centre depends on the split only through $T$. In particular,
$$
Z_{p_op_j}=-fb_{21}(A^{-1})_{12},\qquad
Z_{p_jp_j}=\frac{b_{22}}{t_j}+f^2b_{12}^2(A^{-1})_{11}. \tag{74.11}
$$
The cross entries are identical for both systems. Since $b_{22}>0$, their $p_1$ self difference, system I minus system II, is $b_{22}/2>0$. Thus their full boundary matrices do differ.

The vertex capacities sum to $2+2T=10$, the core cable capacities to $T=4$ (or $3T=12$), and the lead capacities to $\beta(1+T)=5/3$. This proves the stated totals. The pairs $(1,3)$ and $(2,2)$ remain distinct after receiver interchange.

For the time statement, use the heat Hilbert norm and energy
$$
\|v\|_H^2=\sum_e\int_e\mu_e|v_e|^2+\sum_i m_i|v_i|^2,\qquad
\mathfrak a(v,v)=\sum_e\int_e\kappa_e|v'_e|^2+\sum_i g_i|v_i|^2
$$
on continuous edgewise $H^1$ functions. Trace continuity makes this a densely defined closed nonnegative form, with compact embedding on the finite compact graph. Let $A_H$ be its self-adjoint generator. The current injection map $J_B$ into the boundary atoms is bounded: current $I_i$ gives atom coordinate $I_i/m_i$, and $J_B^*$ reads temperature. Hence the continuous bounded impulse kernel is $J_B^*e^{-tA_H}J_B$, whose Laplace transform is the boundary block of $K(\sqrt{s})^{-1}$. Equality in (74.11) for all $s>0$ and Laplace uniqueness imply equality of the cross kernels for every $t>0$. Convolution gives the causal waveform assertion with zero currents at receiving tips; reciprocity gives the reversed orientation as well. $\square$

**Theorem 74.8 (Exact mass-estimation obstruction).** For the two systems of Theorem 74.7, estimation of $(m_{v_1},m_{v_2})$ under squared Euclidean loss, using only the two boundary cross channels, has minimax risk exactly $1/2$. This holds with noiseless full curves or arbitrary adaptive acquisition using parameter-independent observation noise with the same mechanism in both systems. One $p_1$ self sample removes this particular alias in the exact experiment.

*Proof.* Couple private randomization and observation-noise innovations across the two systems. Identical cross response operators give identical observations, and inductively identical subsequent choices and transcript laws, at any budget. The same reasoning applies to causal waveform experiments. The target vectors $a=(1,3)$ and $b=(2,2)$ satisfy $\|a-b\|^2=2$. For any estimate $Y$ with their common transcript law,
$$
\frac12\mathbb E\bigl(\|Y-a\|^2+\|Y-b\|^2\bigr)
=\mathbb E\left\|Y-\frac{a+b}{2}\right\|^2+\frac{\|a-b\|^2}{4}\ge\frac12.
$$
The constant midpoint $(3/2,5/2)$ attains this bound in both systems. The self separation follows from (74.11). $\square$

The component counts concern aggregate thermal configurations only: positive effusivity splittings among equal-length parallel cables and individual material gauges are excluded. At fixed $(a,b)$, all physical realizations are $L>0$, $\kappa=aL/b$, $\mu=ab/L$; a known ratio fixes this gauge. The existence of a fixed-base twin interval is the antecedent §69.4; the new classification permits all three masses and all grounds to vary. Known, separated, calibrated leads as in §69.3 are a different inverse problem and may restore uniqueness. The boundary construction uses unknown scaled leads, current input, temperature output, and zero current at unused tips. Equality of its cross inverse entries implies neither equality of partial Dirichlet-to-Neumann maps nor equality of full boundary operators. In particular it transfers no conclusion to the smooth-manifold, fixed-frequency, disjoint Dirichlet/Neumann problem of [Daudé–Kamran–Nicoleau](https://arxiv.org/abs/1701.09056v2). No pairwise stability assertion on an aliased neighborhood, general-tree classification, or formal kernel certification is claimed.

**Corollary 74.9 (Disjoint Dirichlet-to-current data separate the scaled branches).** In the degree-one example of this section impose unit temperature at the input tip $p_o$ and zero temperature at the two output tips $p_1,p_2$. At each positive shift the vector of applied currents at the two output tips determines the split of the known total branch scale $T$.

*Proof.* Use the centre block $C$, common leaf block $B$, coupling $f$, and lead coefficient $c$ in the boundary construction above. The two leaf interior equations give $V_{v_j}=-f V_o/B_{11}$ because the positive factor $t_j$ cancels. The centre interior equation then gives
$$
 V_o=\frac{c}{C_{11}-T f^2/B_{11}}>0.
$$
The denominator is positive by the Schur complement of the positive definite matrix restricted to the three interior vertices. Each output current is
$$
 I_{p_j}=-t_j c V_{v_j}
        =\frac{c f V_o}{B_{11}}t_j .
$$
The common coefficient is nonzero at every positive shift because $c>0$ and $f<0$. Consequently $t_j=T I_{p_j}/(I_{p_1}+I_{p_2})$. The pair of Neumann-to-Dirichlet aliases from the preceding theorem is separated by these disjoint Dirichlet-to-current data. $\square$

## 追加锚（本行以下为增补区）

## 75. Sharp finite recovery at a labelled three-vertex twin star

Use the actual heat impedances of Theorem 74.1. There is one cable on each of $01$ and $02$, with independent positive thermal lengths $b_j$ and normalized weights $w_j$. The three masses and normalized grounds are strictly positive. The ten labelled parameters are $(b_1,b_2,w_1,w_2,m_0,m_1,m_2,u_0,u_1,u_2)$, with actual effusivities $a_j=m_0m_jw_j$ and grounds $g_i=m_i u_i$. At a twin reference write $b_j=b$, $w_j=w$, $u_1=u_2=u$, $m_0=a$, $T=m_1+m_2$ and $u_0=v$. Define the collapsed invariants and differences
$$
 k=w^2,\quad M=a+T,\quad X=aT,\quad U=v+u,\quad
 L=U+kX,\quad J=av+Tu,\quad P=vu,\quad d=a-T,\quad e=v-u.
$$
Use $\Phi(X)=0$ with
$$
 \Phi(x)=x[(L-kx)^2-4P]-MJ(L-kx)+J^2+M^2P .
$$
The common twin cross curve is $G/D$ with $G=zw\,\operatorname{csch}(bz)$, $F=zw\coth(bz)$ and $D=z^4+Mz^2F+Lz^2+JF+P$.

**Theorem 75.1 (Ten raw readings and sharp reference-centred recovery).** Fix any positive self shift $z_*$ and any nondegenerate compact positive band. There exist six distinct shifts $z_i$ in the band whose six $Z_{02}$ readings, three $Z_{01}(z_i)$ readings for $i\le3$, and single $Z_{11}(z_*)$ reading form a measurement map $Y$. For every sufficiently nearby physical parameter tuple $\theta$,
$$
 \|\theta-\theta_0\|\le C\|Y(\theta)-Y(\theta_0)\|^\alpha.
$$
If $de\ne0$ at the reference and $X$ has multiplicity $r$ as a root of $\Phi$, then $\alpha=1/r$. If exactly one of $d,e$ vanishes then $\alpha=1$. If both vanish then $\alpha=1/2$ for $u\ne ka^2/4$ and $\alpha=1/4$ for $u=ka^2/4$. These exponents are sharp with both complete cross curves and the same prescribed self shift.

*Proof.* Let $\eta=(b_1-b_2,w_1-w_2,u_1-u_2)$ and denote by $\bar\theta$ the tuple obtained by setting $\eta=0$ while keeping the other seven coordinates. At each twin tuple the derivatives of $\log(Z_{01}/Z_{02})$ in $\eta$ are, with $h=z^2+u+aF$,
$$
 -z\coth(bz)+awz^2\operatorname{csch}^2(bz)/h,\qquad
 1/w-az\coth(bz)/h,\qquad -1/h .
$$
Their leading orders at infinity are $-z,1/w,-z^{-2}$, so they are linearly independent. The six derivatives of the collapsed $\log(G/D)$ in $(b,w,M,L,J,P)$ have leading orders $-z,1/w,-w/z,-1/z^2,-w/z^3,-1/z^4$. They too are independent. Each evaluation determinant is analytic in the shifts and is nonzero for some shifts in the band by independence and analytic continuation. Indeed, if the evaluation vectors span a proper subspace, a nonzero functional annihilates the functions on the whole band. The two nonzero loci, for the three and six evaluations, are open dense in the sixfold interior of the band. Choose the shifts at their intersection and away from repeats.

The log cross ratio vanishes identically along the twins. Its transverse Jacobian for the three chosen shifts is uniformly invertible near the reference, so Taylor expansion in $\eta$ gives $|\eta|\le C\|Y(\theta)-Y(\theta_0)\|$. Raw and logarithmic errors are comparable at the positive finite readings. Replacing $\theta$ by $\bar\theta$ costs at most a constant times $|\eta|$. The inverse function theorem for the six collapsed evaluations now gives the same Lipschitz error for the six invariants. Denote this error scale by $\delta$.

At nonzero $d,e$, $\Phi_{\theta_0}(x)$ factors as $(x-X_0)^r$ times a function nonzero near $X_0$. Since $\Phi_\theta(X)=0$ and the coefficients vary by $O(\delta)$, $|X-X_0|=O(\delta^{1/r})$. The nonzero local signs and the identities
$$
 U=L-kX,\qquad d^2=M^2-4X,\qquad e^2=U^2-4P,\qquad de=2J-MU
$$
give the rest of the collapsed bound. If exactly one difference vanishes, the identity
$$
 \Phi_X(X)=e^2+\tfrac{k}{2}d^2U+\tfrac{k}{2}Mde
$$
is strictly positive. Recover $X$ smoothly, the nonzero signed difference smoothly, and the other difference from the alignment $de$.

At a simultaneous collision use the reference $m=a=T$, $B=km/2$, and reference $k,u$. The same invariant identities give
$$
 U-2u=kd^2/4+O(\delta),\quad d(e+Bd)=O(\delta),\quad
 e^2=ku d^2+k^2d^4/16+O(\delta).
$$
If $B^2\ne ku$, the quadratic forms $d(e+Bd)$ and $e^2-ku d^2$ have no common nonzero real zero. Their absolute sum bounds $d^2+e^2$ below up to a positive constant, and the fourth-order term is absorbed locally. If $B^2=ku$, set $w'=e+Bd$. When $d^2\ge\delta>0$, we have $(w')^2=O(\delta)$ and $d w'=O(\delta)$. Thus $k^2 d^4/16=-2Bd w'+(w')^2+O(\delta)=O(\delta)$. When $d^2<\delta$ the third invariant estimate already controls $e$. The same identities give the zero-error conclusion. This proves the stated collapsed moduli.

At a twin base, $Z_{11}(z_*)=1/(h m_1)+aG^2/(hD)$. In particular the exact lift
$$
 m_1=\big[h\,y_0-aG^2/D\big]^{-1},\qquad m_2=T-m_1,
 \tag{75.1}
$$
evaluated at $z_*$, keeps the raw self read fixed at its reference value $y_0$. The denominator is positive at the reference and the split stays strictly interior. The same formula with measured $y$ in place of $y_0$ controls the split analytically from the collapsed base and its self data. This proves the full upper bound.

For sharpness at a multiple root with nonzero differences, $\Phi_X+k\Phi_L=e^2$ gives $\Phi_L>0$. Keep $b,w,M,J,P$ fixed and solve for $L(x)$ near $X_0$. The leading variation $L(x)-L_0$ is nonzero of order $r$. The local signed discriminants reconstruct positive bases, and (75.1) lifts them with constant raw self. Strictly positive fold and cusp examples with $b=w=1$ and $(a,T)=(1,2)$ have $(v,u)=(7/16,3/16)$ and $(3/4,1/4)$ respectively. Their cubics are $(x-2)^2(x-5/4)$ and $(x-2)^3$.

At the simultaneous nonresonant collision fix $M=2m,U=2u,e=0$ and take $d=t\ge0$, varying only $L$ by $-kt^2/4$. At the resonant collision take $d=t\ge0$, $M=2m$, $U=2u+kt^2/4$ and $e=-kmt/2$. Exactly $L=L_0$, $J=J_0$ and $P=P_0+k^2t^4/64$. Again lift with (75.1). Along all these paths the raw cross change is bounded uniformly on $z>0$ by $C(|L-L_0|+|P-P_0|)$, since $0<G\le w/b$ and $D\ge c+z^4$ on the positive local families. Parameter displacement is bounded below by a constant times $|x-X_0|$ or $t$ as applicable. At a regular reference, a split-only path changes the self regularly with the full cross curves fixed. $\square$

**Theorem 75.2 (Local minimax rates and exact aliases).** A reference is regular precisely when $\Phi_X(X)\ne0$. At regular references the ten-reading map has a local analytic inverse and a smaller fixed closed neighborhood has minimax norm error $\Theta(\epsilon)$ under deterministic additive errors of magnitude at most $\epsilon$ per reading. Ten scalar readings are necessary for a fixed smooth observation map with a locally Lipschitz inverse on the ten-dimensional open stratum. At every singular reference, every fixed physical neighborhood contains distinct exact aliases for both full cross curves and the prescribed leaf self. Its minimax error has a strictly positive lower bound even with arbitrary causal and privately randomized cross sampling. On the one-sided paths used for sharpness in Theorem 75.1 the minimax norm error is $\Theta(\epsilon^\alpha)$, and the squared error rate is $\Theta(\epsilon^{2\alpha})$.

*Proof.* The determinant of the Jacobian of $(a,T,v,u)\mapsto(M,L,J,P)$ is $\Phi_X(X)$. Order the local coordinates by transverse deviations, collapsed base, and split. In the transformed data use the three cross ratios first, then the six collapsed evaluations, and the self last. The measurement Jacobian is block triangular there. Its split derivative is $-1/(h m_1^2)$, so all blocks are invertible at regular references. The inverse gives the stated upper bound and the split path the lower bound. A Lipschitz inverse forces an injective derivative, proving the scalar count.

At a double root with nonzero differences, $L(x)$ has a nondegenerate extremum and takes common values at distinct points arbitrarily close to the reference. At a triple root use the coefficient map from $(L,J,P)$ to the lower coefficients of $\Phi$ at fixed $M,k$. Its determinant is $-2k(kM^3-4ML+8J)=-2kd(kMd+4e)$. It is nonzero at a triple root. Indeed $\Phi_{XX}=0$ gives $U=kX/2$, and $kMd+4e=0$ would then give $\Phi_X=-k^2d^4/16\ne0$. Thus the nearby cubics $k^2[(x-X_0)^3-\rho^2(x-X_0)]$ occur for $\rho>0$ small. Their nearby distinct roots reconstruct positive bases with the same invariants. At simultaneous collisions the labelled simultaneous centre/total-leaf swaps of nearby unequal masses approach the reference and preserve all six invariants. In every case (75.1) lifts the aliases with the same raw self data. Two such fixed tuples force a risk at least half their parameter distance, since their entire observations coincide.

On an explicit one-sided multiple-root path $|L'(X_0+t)|\ge c t^{r-1}$ with fixed sign. Integrating gives a pairwise inverse exponent $1/r$. The power paths have the corresponding pairwise estimate directly. One fixed positive cross shift determines the only changing invariant with Lipschitz inverse, since its $L$ or $P$ derivative is nonzero. The analytic lift then supplies the upper rate on the slice. For the lower rate choose two fixed parameters before any private sampling seed, at the reference and at displacement of order $\epsilon^\alpha$. The preceding whole-curve estimate makes their common midpoint data admissible under both systems at every shift. It also preserves the exact self value. This gives the same transcript for every causal rule and yields the claimed norm and squared-loss lower bounds. $\square$

**Theorem 75.3 (Known total heat capacity).** Suppose the actual total heat capacity $\mathcal E=m_0+m_1+m_2+\sum_{j=1}^2 b_j a_j$ is fixed exactly. The sharp reference-centred exponents become one if $(d,e)\ne(0,0)$ and one-half at the simultaneous collision. The first case has local Lipschitz pairwise recovery on the capacity level. The second retains exact aliases in every fixed neighborhood.

*Proof.* On the twin locus the capacity is $M+bwX$, independent of the split. Projection to the twin locus changes capacity by $O(\delta)$, so the fixed-capacity condition and recovered invariants determine $X$ to $O(\delta)$. The difference and alignment formulas prove the upper exponents. At a noncollision reference the measurement derivative restricted to the capacity tangent is injective. A zero-data tangent has zero transverse variation and zero invariant variation, then zero $X$ by capacity, zero differences by the discriminants and alignment, and zero split by the self. The capacity level is smooth since the capacity derivative in a mass coordinate is positive. A square submatrix in a local chart gives a Lipschitz inverse. The split-only path proves sharpness and keeps capacity fixed.

At a simultaneous collision take the two normalized grounds equal to reference $u$, fix $b,w$, and vary $d=t\ge0$. Let $c=bw$ and
$$
 M(t)=\frac{2}{c}\{\sqrt{1+c\mathcal E+c^2t^2/4}-1\}.
$$
Then $X=(M(t)^2-t^2)/4$ and $M(t)+cX=\mathcal E$ exactly. Lift with (75.1). The denominator changes by $(M(t)-M(0))[F(z)(z^2+u)-(k/c)z^2]$. The bracket is strictly positive for $z>0$ since $F(z)>w/b=k/c$. The raw cross variation is $O(t^2)$ uniformly on $z>0$, while $|d|=t$ gives first-order parameter separation. At a fixed positive shift the varying denominator recovers $M(t)$ with Lipschitz error, and $M(t)-M(0)$ is analytic in $t^2$ with nonzero derivative. This proves sharpness and the square-root minimax rate on this slice. The swapped base has the same capacity and cross data and also lifts with the same self, proving the neighborhood claim. $\square$

The physical reductions use §§72 and 74. They apply with material ratio one by taking $L_j=b_j$ and $\kappa_j=\mu_j=a_j$. The independent exact checks cover the collapsed Jacobians, positive witnesses and capacity lift.

## 追加锚（本行以下为增补区）

## 76. Heat star cross fibres and sharp finite readout

Use the labelled aggregate heat model of §§67–75 with a centre $0$ and $k\ge2$ leaves. All masses are positive and all grounds are nonnegative. The data consist of the $k$ absolutely calibrated centre-to-leaf curves $Z_{0j}(z)$ with $z>0$, zero currents at the unused vertices, and zero initial state. Put $a=m_0$ and $w_j(b)=a_{0j}(b)/(a m_j)$. Each $w_j$ is a nonzero finite positive-length profile. Define
$$
 F_j=z\sum_b w_j(b)\coth(bz),\quad
 G_j=z\sum_b w_j(b)\operatorname{csch}(bz),\quad
 h_j=z^2+u_j+aF_j,\quad
 S=a\bigl[z^2+u_0+\sum_j m_jF_j-a\sum_j m_jG_j^2/h_j\bigr].
$$
The actual star matrix has centre diagonal $a(z^2+u_0+\sum_jm_jF_j)$, leaf diagonals $m_j h_j$, and off-diagonal entries $-a m_jG_j$ only on the star edges. Its positive Schur complement and inverse satisfy
$$
 S>0,\qquad Z_{00}=S^{-1},\qquad
 Z_{0j}=\frac{aG_j}{h_jS},\qquad
 Z_{jj}=\frac1{m_jh_j}+\frac{(aG_j/h_j)^2}{S}.
 \tag{76.1}
$$

**Theorem 76.1 (Complete reduction for arbitrary star profiles).** The full cross data recover all profiles $w_j$ and decide whether all pairs $(w_j,u_j)$ coincide. When they do not all coincide, the data recover $a$ and every $u_i$. The entire remaining fibre is the intersection of the positive mass orthant with the linear system
$$
 \sum_j m_j w_j(b)=E_b\quad\text{for each }b,\qquad
 \sum_j m_j G_j(z)^2/h_j(z)=V(z)\quad(z>0),
 \tag{76.2}
$$
where $E_b$ and $V(z)$ are determined by the cross data. This is the relative interior of a bounded convex polytope in its affine solution space. The functional equation reduces to a finite linear system by clearing the explicit denominators and grouping equal exponential scales. When all pairs coincide, replacing all leaves by one with their total mass gives the entire two-vertex cross curve and retains $Z_{00}$. The fibre is exactly the union of positive split simplices over the two-vertex fibre of Theorems 71.2–71.3.

*Proof.* The layer extraction in Theorem 69.1 applies because the partition is the centre and all leaves. In the notation above it recovers all $w_j$ and
$$
 \sigma_{0j}(b)=a w_j(b)+E_b,\qquad E_b=\sum_i m_iw_i(b).
$$
The ratios with known cable factors give $Z_{0i}G_j/(Z_{0j}G_i)=h_j/h_i$. If some profiles differ then the $\sigma$ differences determine $a$. Compare two candidates and write $\delta_j=u'_j-u_j$. Equality of each ratio gives $\delta_j h_i-\delta_i h_j=0$. Because $h_i=z^2+O(z)$, all $\delta_j$ agree. If the common value is nonzero, all $h_j$ agree. Independence of $1$ and the finitely many $z\coth(bz)$, proved by the smallest nonzero exponential scale as in §74, excludes this when profiles differ.

If the profiles all agree, write $F$ for the common function. All ratios are one exactly when all leaf grounds agree. Otherwise compare candidates with centre change $\delta a$ and leaf changes $\delta_j$. After cross multiplication the $z^2$ coefficient again gives common $\delta_j=\delta$. An unequal pair then gives $(u_i-u_j)(\delta a F+\delta)=0$, so $\delta a=\delta=0$. This also recovers $E_b$ from the known centre. In either case, (76.1) gives $S$ and
$$
 u_0=\lim_{z\to\infty}(S/a-z^2-z\sum_b E_b),\qquad
 V(z)=a^{-1}\bigl[z^2+u_0+\sum_b E_b z\coth(bz)-S/a\bigr].
$$
The limit uses exponential decay of $G_j^2/h_j$ and of the remainders of $\coth(bz)$. Equations (76.2) are necessary and sufficient by (76.1). The first equations imply boundedness because each leaf has a positive profile entry. To see finite reduction of the second, fix any physical reference in the fibre and take mass differences. Clear the finitely many $h_j$ and hyperbolic denominators from the homogeneous identity. One obtains a finite exponential polynomial in $z$, linear in the mass differences. Different exponential scales multiplied by polynomials in $z$ are independent by successive extraction of their leading scales. This proves finite reduction without restrictions on resonant lengths.

In the common-pair case put $T=\sum_jm_j$ and let $(w,u)$ be the common pair. The expression $S/a=z^2+u_0+TF-aTG^2/h$ depends on the split only through $T$, and gives exactly the centre Schur complement of the collapsed two-vertex matrix. Also $Z_{0j}=aG/(hS)$ for every leaf. Every competing candidate has the same common profiles and ratios one, so it likewise collapses. Any positive splitting of any collapsed base realizes the given cross data. $\square$

**Theorem 76.2 (Exact proportional-profile fibre and self readings).** Suppose $w_j=c_j w$ for $c_j>0$ and one common nonzero positive profile $w$ of arbitrary finite length support. Outside the all-common case, the cross data determine exactly the centre mass, all normalized grounds and profiles, and the total mass in each group of identical pairs $(c_j,u_j)$. If there are $r$ such groups, the remaining fibre is the product of their positive fixed-total simplices. Its dimension is $k-r$. Precisely $k-r$ self readings suffice there, one at an arbitrary positive shift on each of all but one leaf in each group. Fewer measured leaf labels cannot suffice even with their entire self curves and the centre self curve.

In the all-common case use one self shift at the centre chosen after determining the finite collapsed cross fibre, and $k-1$ distinct leaf self readings. This recovers the labelled parameters with $k$ scalar self values. Every preassigned design with at most $k-1$ scalar self values has positive physical aliases somewhere in this class.

*Proof.* Take $F=z\sum_b w(b)\coth(bz)$ and $G=z\sum_b w(b)\operatorname{csch}(bz)$. Then $F_j=c_jF$, $G_j=c_jG$, so (76.2) includes
$$
 \sum_j \frac{m_j c_j^2}{z^2+u_j+a c_j F}=V/G^2.
$$
The meromorphic function $F(z)$ is transcendental over $\mathbb R(z)$. Indeed it has a pole at each nonzero pole of any component $\coth(bz)$. At any such imaginary point $z_*$ the residue is $z_*\sum_{b:\,bz_*\in i\pi\mathbb Z} w(b)/b$, which is nonzero. A polynomial relation with rational function coefficients would force every pole outside the finite poles of the coefficients to lie among the finite zeros of its highest nonzero coefficient, by dividing by the highest power of $F$. This contradicts infinitely many poles. Thus the mass difference identity lifts to an identity of rational functions in a formal variable $X$ over $\mathbb R(z)$. The linear poles $X=-(z^2+u_j)/(a c_j)$ agree exactly for equal pairs. Their residues are the corresponding mass differences summed over the group and multiplied by $c_j/a$. They must vanish separately. Conversely, these sums alone enter both equations (76.2). The first self assertion follows from solving (76.1) for $m_j$, since its other terms are fixed across the fibre. Two unread leaves in a group can exchange a small positive mass without altering any read.

For a collapsed base in the all-common case let $D=hS/a$. The cross data determine $D=G/Z_{0j}$ and, by §§71.2–71.3, the collapsed invariants $M=a+T$ and $J=a u_0+T u$. Equation (76.1) gives
$$
 D Z_{00}-F=(z^2+u)/a .
$$
Distinct collapsed bases give distinct affine lines in $z^2$: equality of their slopes and intercepts would give $a,u$ and then $T,u_0$ from the invariants. Choose a positive shift off the finitely many intersections. The subsequent $k-1$ leaf reads recover the split using (76.1).

For the fixed-design lower bound, at least $k-1$ different leaves must be read on the split simplex. With at most $k-1$ prescribed scalar reads this forces one at each of $k-1$ distinct leaves. Use equal positive normalized grounds at the centre and all leaves, one positive common length, and collapsed masses $(a,T)=(1+\tau,1)$ and $(a',T')=(1,1+\tau)$ for small $\tau>0$. These are a simultaneous swap pair with equal cross data. In the first choose the equal split. In the second solve (76.1) separately for the $k-1$ read masses with their prescribed self values from the first. At $\tau=0$ both solutions coincide and the remaining mass is positive. By continuity these values and the remaining mass stay positive for sufficiently small $\tau>0$. The distinct centre masses preserve the separation. $\square$

**Theorem 76.3 (Pole separation for nonproportional profiles).** Outside the all-common case, group leaves with identical $(w_j,u_j)$. For each group use one representative $j$. Given $z_0>0$, put $C_j^0=F_j(z_0)/z_0$, $G_j^0=G_j(z_0)/z_0$ and consider the real monic polynomials
$$
 Q_j(X)=
 \begin{cases}
 X^2+a C_j^0 X+u_j & u_j>0,\\
 X+a C_j^0 & u_j=0.
 \end{cases}
$$
If these polynomials are pairwise coprime at some $z_0$, then the exact fibre is the product of positive fixed-total group simplices, with the same sharp self-read count as in Theorem 76.2. This holds in particular when all leaf grounds have a common normalized value, for arbitrary profiles with distinct types. For fixed unequal profiles and centre mass, distinct leaf types have pairwise coprime polynomials at any fixed $z_0$ for an open dense set of strictly positive leaf grounds.

*Proof.* Clear denominators in the mass-difference identity in (76.2) with the formal variables $X$ in place of $z$ in its polynomial factors and $t_b$ in place of $e^{-bz}$ in its hyperbolic factors. Substitution $X=z,t_b=e^{-bz}$ gave zero for all $z>0$. The grouped exponential independence in Theorem 76.1 shows that the numerator is a finite sum whose coefficients vanish as polynomials in $X$ after grouping identical scales. Consequently it also vanishes when $X$ is independent and $t_b=e^{-bz_0}$ for any $z_0>0$. Canceling the common factor $X^2$ gives the rational identity
$$
 \sum_{j:\,u_j>0} \frac{\delta m_j (G_j^0)^2}{Q_j(X)}
 +\sum_{j:\,u_j=0}\frac{\delta m_j(G_j^0)^2}{X Q_j(X)}=0,
$$
where $\delta m_j$ denotes the group total difference. Each numerator coefficient is nonzero unless $\delta m_j=0$. All $G_j^0$ are positive and no $Q_j$ has zero constant term, so multiplication by $X\prod_j Q_j$ and reduction modulo $Q_j$ isolates $\delta m_j$. Pairwise coprimality proves it is zero. The converse and read counts follow as before.

For a common normalized ground, analytic independence of the profiles implies that some $z_0>0$ makes all $C_j^0$ distinct. If the common ground is zero the linear polynomials have distinct nonzero roots. If it is positive, any common root of a pair of quadratics would be a root of $a(C_i^0-C_j^0)X$, which is impossible. For generic positive grounds each pairwise resultant is a polynomial in the grounds that is not identically zero. With one ground fixed there are only finitely many possible values of the other that yield a common root. The complements of the resultant zero sets are simultaneously open and dense. $\square$

**Theorem 76.4 (Full four-vertex star classification).** For $k=3$, every star outside the all-common case has exactly the product of simplices described in Theorem 76.2, with groups defined by identical $(w_j,u_j)$. Neither proportionality nor pole separation is required. In particular, three pairwise distinct types give global labelled recovery.

*Proof.* The frozen-variable argument of Theorem 76.3 does not require its coprimality hypothesis to give the identity $\sum_j \delta m_j(G_j^0)^2/(X^2+a C_j^0X+u_j)=0$ for every $z_0$. Multiplying by $X^2$ and letting $X$ tend to infinity yields an additional functional moment
$$
 \sum_j\delta m_j [G_j(z)/z]^2=0\qquad(z>0).
$$
The first equations of (76.2) already give $\sum_j\delta m_jw_j=0$ as a vector identity. If the three profiles are independent this proves the claim directly. If they span one dimension, apply Theorem 76.2. If they span two dimensions and a pair is proportional, the independently directed third mass difference vanishes in the vector identity. The remaining two terms in the functional equation have proportional profiles. The residue argument of Theorem 76.2 applied just to them gives the claimed group sums.

It remains to consider three pairwise nonproportional profiles spanning a plane. Any nonzero relation has all three coefficients nonzero. Since their entries are nonnegative and each profile is nonzero, the coefficients have both signs. After relabelling write $w_3=\lambda w_1+\mu w_2$ with $\lambda,\mu>0$. Thus $G_3=\lambda G_1+\mu G_2$. A nonzero homogeneous mass kernel must be a multiple of $(\lambda,\mu,-1)$. The functional moment would then give
$$
 (\lambda^2-\lambda)(G_1/G_2)^2+2\lambda\mu(G_1/G_2)+(\mu^2-\mu)=0
$$
identically. But $G_1/G_2$ is nonconstant by independence of the finite family $z\operatorname{csch}(bz)$. This independence follows from the smallest nonzero exponential scale, since the shortest length has a nonzero leading term. The nonzero cross coefficient rules out the polynomial identity. The two mass identities therefore give the claimed exact fibre in every case. $\square$

**Theorem 76.5 (Sharp scalar count and local Lipschitz recovery).** At a reference with at least two distinct types and strictly positive grounds, satisfying the assumptions of Theorem 76.2, 76.3 or 76.4, use a labelled length slot for each distinct represented length within each leaf. Vary the lengths and normalized weights independently in those slots, including coincident reference lengths on different leaves. Write $D=2\sum_j \#\operatorname{supp}w_j+2(k+1)$ for the local coordinate dimension. Then $D-k+r$ scalar cross readings in any prescribed nondegenerate positive band give reference-centred Lipschitz distance to the exact local cross fibre. Adding the $k-r$ self readings of Theorem 76.2 gives a full local analytic inverse. Both scalar counts are minimal in their respective settings for fixed smooth observation maps with the stated Lipschitz estimates.

*Proof.* First compute the kernel of the full cross derivative. Use the first layers of (74.3) with the leaf-slot lengths as independent coordinates and $t=1/z$. Varying a length sends its variable $x_b=e^{-bz}$ to $-z x_b$ times the length variation. The lowest power of $t$ in the differentiated cross layer is therefore zero, coming exclusively from length derivatives of $t W_{0j}$. For any fixed leaf, the leading exponential at the first slot with nonzero length variation has a nonzero coefficient because its weight is positive and shorter slots have zero variation. Grouping coincident exponentials as in §74 with this finite-order differentiation forces all length variations to vanish if the cross derivative is zero. With lengths fixed in the derivative, the first and second layers force all weight and $\sigma$ variations to vanish. The grouped asymptotic proof applies to the derivatives because the normalized inverse remains analytic in $t,x$ after multiplication by at most one power of $t^{-1}$.

If some profiles differ, the differentiated $\sigma$ differences give zero centre variation. The derivative of the corrected ratios then gives a common ground variation which vanishes as in Theorem 76.1. If all profiles agree but grounds differ, the same ratio derivative gives common ground variation $\delta$ and then $(u_i-u_j)(\delta a F+\delta)=0$. In both cases the derivative of $S$ is zero and its large-shift limit gives zero centre ground variation. Equation (76.2) now reduces the remaining tangent to the mass kernel with zero group sums, by applying the appropriate mass-kernel argument of Theorems 76.2–76.4 to the linearized relation. Conversely these tangent directions preserve the exact cross data. The kernel has dimension $k-r$.

Take local coordinates $(\eta,\xi)$ with $\xi$ the internal group mass variables and the exact cross fibre given by $\eta=0$. The cross derivative in $\eta$ is injective. Its analytic coordinate functions are separated by finitely many scalar evaluations in the specified band, since a linear combination vanishing for every leaf and shift in an open band vanishes identically. Select $D-k+r$ linearly independent evaluations. The resulting normal Jacobian remains invertible near the reference, and the observation map is constant on $\eta=0$. Taylor expansion in $\eta$, with its derivative at $(0,\xi)$ and a uniform quadratic remainder, now gives the reference-centred distance bound. The chosen self reads have injective derivative on internal group mass variables using (76.1), so the combined square Jacobian is invertible. The local analytic inverse gives pairwise Lipschitz recovery. Finally the centred Lipschitz estimate forces an injective derivative on the $D-k+r$ normal directions, by taking straight parameter increments. Pairwise Lipschitz recovery forces injection on all $D$ directions. These give the two lower bounds. $\square$

The exact classifications transfer to finitely many cross shifts with the length-count bound in Theorem 71.1. The single-length results include genuine stars of any degree. The scalar count of Theorem 76.5 is local and concerns the slot coordinates, with each thermal profile aggregated at equal lengths.

## 追加锚（本行以下为增补区）

## 77. Sharp mass risk for partial self access

Use a fixed component of a heat-star cross fibre from Theorems 76.2–76.4. Hold all leaf groups except one fixed. The remaining group has $k\ge2$ labelled leaves of identical profile $w$ and normalized ground $u$, with unknown masses $m_i>0$ and known total $T$. All thermal capacities, conductivities and grounds use the original physical model. The group split changes each incident effusivity to $a m_i w(b)$ and each ground to $m_i u$. Its total heat capacity is independent of the split because the vertex contributions sum to $T$ and the cable capacities sum to $aT\sum_b b w(b)$.

**Theorem 77.1 (Observation and sharp estimation within a group).** The entire physical off-diagonal impedance is invariant under the group split, as are all self curves outside the group. A self query at any positive shift on a leaf in the group is equivalent to reading its exact mass. For $0\le q\le k-1$, give an estimator the invariant observations and permit it to query at most $q$ individual leaf masses, with arbitrary positive shifts, adaptive label selection and private randomization, and use squared Euclidean loss for the entire group mass vector. On the strictly positive simplex the minimax risk is
$$
 T^2\frac{k-q-1}{k}.
$$
For deterministic strategies the exact minimax risk is $T^2(1-1/(k-q))$. A uniform subset of $q$ leaf labels, followed by equal allocation of the unqueried total among the remaining leaves, attains the randomized risk. Arbitrary exact adaptive access to off-diagonal heat kernels or their causal current-to-temperature responses gives the same risks.

*Proof.* Block inversion gives, for distinct leaves,
$$
 Z_{ij}=\frac{(aG_i/h_i)(aG_j/h_j)}{S}.
$$
Together with (76.1), this proves invariance of every stated entry. A self observation in the group reads $1/(m_i h_i)$ plus a known common value. Since $h_i>0$, this is invertible at each shift. It remains to compute a finite-dimensional minimax risk under exact coordinate queries.

Fix $0<\varepsilon<T/k$ and put a uniform prior on $m^{(i)}=\varepsilon\mathbf 1+(T-k\varepsilon)e_i$, for $i=1,\ldots,k$. Until a policy reads the exceptional mass, all replies are $\varepsilon$. Conditional on its private seed the no-hit path queries a fixed ordered set of at most $q$ distinct labels. We may enlarge it to exactly $q$ labels because extra reads can be ignored. The no-hit probability is $(k-q)/k$, and given no hit the exceptional label is uniform on the remaining $k-q$. The posterior variance in squared Euclidean norm is $(T-k\varepsilon)^2(1-1/(k-q))$. Thus the Bayes risk is at least $(T-k\varepsilon)^2(k-q-1)/k$. This is a minimax lower bound even for adaptive randomized policies. Take $\varepsilon\downarrow0$.

For a fixed query subset, filling the remaining coordinates by their mean is a linear orthogonal projection of the parameter vector. The squared error of this linear estimate is convex in $m$. After averaging over the uniform query subset the risk is still convex and symmetric in the coordinates. On the closed simplex it is therefore bounded above by its common value at the vertices $Te_i$. At a vertex the queried set hits $i$ with probability $q/k$, in which case the estimate is exact. Otherwise the error is $T^2(1-1/(k-q))$. This proves the claimed upper bound on the positive simplex. For a deterministic policy use the same finite family with $\varepsilon>0$. On the no-hit path the unqueried alternatives share a single transcript. Their uniform conditional Bayes risk lower-bounds the worst error by $(T-k\varepsilon)^2(1-1/(k-q))$. A fixed query subset with mean fill attains its limit by the same convexity calculation.

For the time-domain claim take the heat Hilbert space with its distributed heat density and vertex masses. Continuity across vertices and the closed quadratic form for conductance and Robin grounds give the self-adjoint heat generator $H$. The current injection operator $J$ maps total vertex currents to the atomic coordinates divided by their masses, and $J^*$ reads the temperatures. Both are bounded. The Laplace transform of the continuous vertex response $J^*e^{-tH}J$ equals $K(\sqrt{s})^{-1}$ for $s>0$, by the weak resolvent equation and the cable conormal reduction of §67. Uniqueness of Laplace transforms then gives identical off-diagonal heat kernels throughout the split simplex. The same equality holds after convolution with any locally integrable causal currents. Thus these time-domain observations provide no additional information about the split. $\square$

**Example 77.2 (Positive four-vertex systems of equal capacity).** Take three length-one cables with $\kappa_j=\mu_j=a_j$, centre mass one, centre normalized ground two, $w=(1,1,2)$ and leaf normalized grounds $(3,3,4)$. Take leaf masses $(1,3,2)$ and $(2,2,2)$. The respective effusivities are $(1,3,4)$ and $(2,2,4)$, and the total capacities are both $15$. All off-diagonal heat responses and the centre and third-leaf self curves agree exactly. The difference of first-leaf self curves is
$$
 \frac{1}{2[z^2+3+z\coth z]}>0
$$
at every positive shift, by (76.1). On this exact two-system subfamily the squared minimax risk before any group self access is $1/2$ for the first two masses, from the common-transcript midpoint lower bound and its constant midpoint estimator.

## 追加锚（本行以下为增补区）

## 78. A sharp adaptive gain across two leaf groups

Take a fixed classified cross fibre with two distinct groups of $k\ge 3$ identical leaves, each of known total mass $T>0$. Other parts of the star are fixed. The groups can, for example, have the same positive normalized cable profile and two distinct positive normalized grounds. By Theorem 77.1, the invariant observations are equivalent to no additional information about the group splits, and each self query reads one exact mass. Use squared Euclidean loss on the concatenated vector of both group splits.

**Theorem 78.1 (Exact gain for two shared self queries).** With at most two self queries in total, the minimax risks on the strictly positive product of the two simplexes are
$$
R_{\rm adaptive}=T^2\left(2-\frac4k-\frac1{k^2}\right),
\qquad
R_{\rm fixed}=T^2\left(2-\frac4k\right).
$$
Here the fixed design may randomize privately but must choose both labels before observing either mass. An optimal adaptive design chooses the first group and label uniformly. If the observed mass is at least $T/k$, choose a uniform label in the other group. Otherwise choose a uniform remaining label in the first group. In each group, fill the unread coordinates by their mean given the observations.

*Proof.* Divide all masses by $T$. Independently in both groups, take a uniform exceptional index and put mass $1-(k-1)\varepsilon$ there and $\varepsilon$ elsewhere, with $0<\varepsilon<1/k$. Let $b=1-k\varepsilon$. In a group whose exceptional index is still uniform among $n$ candidates, the posterior squared risk is $b^2(1-1/n)$. Querying a candidate reduces this risk in expectation by $b^2/n$ for $n\ge2$, since a hit resolves the group and a miss changes the candidate count to $n-1$. These statements apply conditional on the design seed. The first query reduces the total risk by $b^2/k$. After a hit, the best second query reduces the risk by $b^2/k$ in the other group. After a miss, it reduces the risk by $b^2/(k-1)$ in the first group. The expected second reduction is $b^2(1/k+1/k^2)$. The initial total risk is $2b^2(1-1/k)$. If the two labels are fixed, the expected second reduction is at most $b^2/k$, including when both are in the same group and distinct. Taking $\varepsilon\downarrow0$ gives both lower bounds. For a fixed design, sampling one uniform label in each group and using mean fill attains the stated risk by Theorem 77.1.

For the adaptive upper bound let $x,y$ be the two unit mass vectors. Let $V(x)=\sum_i(x_i-1/k)^2$ and let $L_i(x)$ be the squared error when reading only $x_i$ and mean-filling the rest. For $n\ge2$ unread coordinates, reading one uniform coordinate reduces the current squared error by its $1/(n-1)$ multiple in expectation. Indeed, reading coordinate $j$ removes $n/(n-1)$ times the squared difference of that coordinate from the unread mean, by decomposing the sum of squares about the two means. Averaging over $j$ gives the claim.

Put $P(x)=\#\{i:x_i\ge 1/k\}$ and $D(x)=\sum_{i:x_i\ge 1/k}L_i(x)$. If the policy always uses both reads in its first group, its risk averaged over the first group is $(k-2)(V(x)+V(y))/(k-1)$. For a given first group $x$, the switch on $x_i\ge1/k$ adds $L_i(x)/(k-2)$ in its own group and removes $V(y)/(k-1)$ in the other. Thus the proposed policy has risk
$$
\frac{k-2}{k-1}(V(x)+V(y))
+\frac{D(x)+D(y)}{2k(k-2)}
-\frac{P(x)V(y)+P(y)V(x)}{2k(k-1)}.
$$
Write $G(x)=1-\sum_i x_i^2=(k-1)/k-V(x)$. For each selected $i$, the other coordinates have total $1-x_i$, so
$$
L_i(x)\le\frac{k-2}{k-1}(1-x_i)^2
\le\frac{k-2}{2}G(x).
$$
The second inequality follows from $(1-x_i)\le(k-1)x_i$ and $G(x)\ge2x_i(1-x_i)$. Hence $D(x)/(2k(k-2))\le G(x)/4$. Also $P(x)\ge1$. With $A=(k-2)/(k-1)-1/[2k(k-1)]\ge1/4$, the risk is at most
$$
A(V(x)+V(y)) +\frac{G(x)+G(y)}4
\le 2A\frac{k-1}{k}
=2-\frac4k-\frac1{k^2}.
$$
Restoring the factor $T^2$ proves the result. The two-group rules and bounds apply to the physical time-domain experiment by the data equivalence of Theorem 77.1. $\square$

## 追加锚（本行以下为增补区）

## 79. All centre-to-leaf cross fibres of physical heat stars

Use the calibrated centre-to-leaf experiment and notation of §76. Let $C_j=F_j/z$ and $B_j=G_j/z$. The profile identity $\coth(t/2)-\coth(t)=\operatorname{csch}(t)$ gives
$$
B_j(z)=C_j(z/2)-C_j(z).
$$

**Theorem 79.1 (Exact grouping for arbitrary positive cable profiles).** For any finite leaf count and any positive-length profiles of the physical model, the cross fibres in the case of at least two distinct leaf types are exactly products of positive fixed-total simplices, one for each identical pair $(w_j,u_j)$. The curves determine the centre mass, all normalized grounds, all profiles, and the total mass of every type. Exactly $k-r$ distinct leaf self readings are needed to recover every mass, where $r$ is the number of types. Read all but one leaf in each type, at any positive shift on each chosen leaf. In the all-common case the fibre and read counts are those of the collapsed two-vertex model in Theorems 76.1–76.2.

*Proof.* Apply Theorem 76.1 and group identical types. Write $x_j$ for a hypothetical difference of the resulting masses. The frozen-polynomial argument of Theorem 76.3, before using coprimality, gives the following rational identity in $X$, at every fixed positive $z$:
$$
\sum_j\frac{x_j B_j(z)^2}{X^2+a C_j(z)X+u_j}=0.
\tag{79.1}
$$
This form also includes zero grounds, whose denominators share a factor $X$. It suffices to prove that every $x_j$ vanishes.

Put $\lambda_j=\sum_b w_j(b)/b>0$. Near $z=0$, $C_j(z)=\lambda_j/z+O(z)$. The two roots of each denominator are meromorphic germs. Indeed the square root of $(az C_j(z))^2-4u_j z^2$ has an analytic branch with value $a\lambda_j$ at zero. The large root is $-a\lambda_j/z+O(z)$. The small root is identically zero for $u_j=0$ and is $-u_jz/(a\lambda_j)+O(z^3)$ for $u_j>0$. On a sufficiently small positive interval two roots coincide exactly when they are the same germ. Roots of different sizes never coincide on this interval.

Make a bipartite graph whose vertices are the large root germs and the nonzero small root germs. A leaf with $u_j>0$ gives one edge between its roots. Distinct types do not give parallel edges, since the two roots determine $u_j$ and $C_j$, and the profile functions are linearly independent by the smallest-exponential-scale argument of Theorem 76.1. In any connected component, choose one large root germ $L$. The product of the roots on an edge equals the positive constant $u_j$. Propagating along paths gives large roots $k_iL$ and small roots $t_\ell/L$, with $k_i,t_\ell>0$. Distinct vertices on each side have distinct constants. Attach any zero-ground leaf to its own large root with parameter $t=0$. If a large vertex has no positive-ground edge, use its own germ as $L$ and $k_i=1$. There is at most one zero-ground type at any large vertex.

For a fixed component put
$$
r(z)=L(z)^{-2},\qquad v(z)=[L(z)L(z/2)]^{-1}.
$$
Both tend to zero, $v/r\to1/2$, and $r$ is nonconstant. For an edge with constants $k_i,t_\ell$, even when $t_\ell=0$, the coefficient of $X$ in its denominator gives $aC_j=-k_iL-t_\ell/L$. The profile identity therefore yields
$$
B_j(z)=-\frac{L(z/2)-L(z)}{a}(k_i-t_\ell v).
$$
Taking the residue at the large root node and cancelling the common nonzero factor gives
$$
\sum_\ell x_{i\ell}\frac{(k_i-t_\ell v)^2}{k_i-t_\ell r}=0.
\tag{79.2}
$$
Missing edges have coefficient zero. Taking $z\downarrow0$ in (79.2) gives $\sum_\ell x_{i\ell}=0$ for every large node. Similarly the residue at any nonzero small root has the opposite sign in the denominator. Cancelling the same factor and taking the limit gives
$$
\sum_i k_i x_{i\ell}=0
\quad\text{at every positive }t_\ell.
\tag{79.3}
$$
No residue at the common zero root is needed.

Write $S_i=\sum_\ell x_{i\ell}t_\ell$ and define a rational function
$$
R_i(y)=\sum_\ell\frac{x_{i\ell}t_\ell^2}{k_i-t_\ell y}.
$$
Expanding $(k_i-t_\ell v)^2$ about $k_i-t_\ell r$ in (79.2) gives
$$
(r-v)^2R_i(r)=-(r-2v)S_i.
\tag{79.4}
$$
For small positive $z$, $r-v\ne0$. If $S_i=0$, the nonconstant $r$ forces $R_i$ to vanish as a rational function. Distinct positive $t_\ell$ give distinct simple poles. Thus all positive-ground coefficients on this row vanish, and the zero row sum forces the remaining coefficient to vanish as well.

For any remaining nonzero row $i$, $S_i\ne0$ and $R_i$ is nonzero. By (79.4), the rational functions $R_i/S_i$ of all such rows in the component agree, because they agree on the image of $r$ in a positive interval. Their pole sets are identical. In particular the largest ratio $\lambda_*=\max(t_\ell/k_i)$ among positive-ground edges carrying a nonzero coefficient is the same in every nonzero row. Choose such a row with largest $k_i$, and take its edge with $t_\ell=k_i\lambda_*$. Any other nonzero coefficient in that column would lie at a strictly smaller $k_{i'}$ and have $t_\ell/k_{i'}>\lambda_*$. Therefore that small-root column has only one nonzero coefficient. This contradicts (79.3). The argument applies to each component. This proves the required mass uniqueness.

Conversely, every internal split of a type keeps (76.2) fixed. The self formula (76.1) recovers a single mass at each chosen leaf. Two unread leaves of the same type can exchange a sufficiently small positive mass while preserving every measurement at the other leaves as well as the centre self curve. This yields the stated read count. $\square$

**Example 79.2 (Permanent root coincidence on a four-leaf star).** Take $a=1$, thermal lengths 1 and 2, and four types indexed by $k_i\in\{3,4\}$ and $t_\ell\in\{1,2\}$. Put $w_{i\ell}(1)=k_i-t_\ell$, $w_{i\ell}(2)=2t_\ell$, and $u_{i\ell}=k_i t_\ell$. All weights and grounds are positive. Since $2\coth(2z)-\coth z=\tanh z$, the frozen denominator factors as
$$
(X+k_i\coth z)(X+t_\ell\tanh z).
$$
Each pair sharing a row or column has a common root for every positive $z$. Theorem 79.1 recovers all four masses. The exact rational replay checks full residue rank using two frozen evaluations, also after adding two zero-ground leaves. [Exact replay](../heat-star-exact-fibres-79/replay.py)

**Theorem 79.3 (Sharp finite reading counts without a pole condition).** The conclusion of Theorem 76.5 holds for every reference with at least two distinct types and strictly positive grounds. In its $D$-dimensional slot coordinates, $D-k+r$ centre-to-leaf scalar cross readings in any prescribed nondegenerate positive band suffice for a reference-centred local Lipschitz bound to the exact fibre. Augmenting these with $k-r$ leaf self readings gives a local analytic inverse. The respective counts are sharp for fixed smooth designs with the specified local Lipschitz properties.

*Proof.* The derivative proof of Theorem 76.5 identifies the remaining tangent, after all profile, centre mass and ground variations have been recovered, with the homogeneous linearized equations (76.2). The proof of Theorem 79.1 applies to exactly those equations. The kernel therefore consists precisely of the $k-r$ independent internal mass variations. The finite evaluation, local inverse and dimension arguments of Theorem 76.5 then apply with this kernel at the designated reference. In particular, coincident lengths on different leaves retain their independent slot coordinates. $\square$

The mass-reading risks of Theorems 77.1 and 78.1 therefore apply to the corresponding groups of every such star. For stars with at least two distinct types, the entire off-diagonal time-domain experiment has the same exact fibre as the centre-to-leaf curves. Its centre-to-leaf responses determine the impedance curves by Laplace transformation, and (76.1) and the off-diagonal formula in Theorem 77.1 recover the full off-diagonal impedance from those curves. Laplace uniqueness then recovers every remaining off-diagonal time response.

**Corollary 79.4 (Sharp calibrated mass recovery from one cross channel).** Fix the centre mass, all normalized grounds, and all profiles. For any chosen leaf and any nondegenerate positive band, $r$ shifts of its cross channel recover the $r$ distinct type totals globally. This count is minimal for fixed designs, even when they can choose the leaf separately at every shift. The same count is minimal for deterministic causal designs that must recover every positive mass vector's type totals.

*Proof.* At any positive shift, (76.1) gives $S$ from the chosen cross value and thus one linear observation of the type totals with coefficient functions $F_j-aG_j^2/h_j$. To see that these functions are independent, suppose a linear combination with coefficients $x_j$ vanishes. The exponential-polynomial argument of Theorem 76.3, applied after clearing denominators, gives the frozen identities

$$
Xsum_j x_j C_j(z)
-aX^2sum_jrac{x_j B_j(z)^2}{X^2+a C_j(z)X+u_j}=0.
$$

Divide by $X$ and let $X$ tend to positive infinity to obtain $sum_j x_j C_j(z)=0$ for every $z>0$. What remains is (79.1), for which Theorem 79.1 gives $x_j=0$. Analyticity implies the evaluation vectors over any positive band span $mathbb R^r$, so $r$ shifts suffice. For the lower bound take the transcript at any strictly positive type totals. With fewer than $r$ scalar reads there is a nonzero vector in the kernel of the resulting coefficient matrix. A small perturbation in this direction preserves positivity and every response on the transcript. For a deterministic causal design, identical earlier replies force identical later choices. Thus the two distinct vectors of totals produce the same transcript. $square$

**Example 79.5 (Four actual shifts at a persistent collision).** Use the profiles of Example 79.2 with $k_iin{3,5}$, $t_ellin{1,2}$, and $a=u_0=1$. For the calibrated mass inverse, take $z_n=nlog 2$ for $n=1,2,3,4$ and read the cross channel at the leaf of type $(3,1)$. The determinant of the matrix with entries $F_j(z_n)-G_j(z_n)^2/h_j(z_n)$ is strictly positive. The replay substitutes $e^{-z_n}=2^{-n}$, computes the rational determinant in $log 2$, and bounds its sign by rational interval arithmetic using $56/81<log 2<1123/1620$. [Actual shift replay](../heat-star-exact-fibres-79/actual_shifts.py)

## 追加锚（本行以下为增补区）

## 80. Calibrated two-centre heat trees

Use the passive metric heat model of §79. The network has two labelled centres $0,1$ joined by an edge, a nonempty set $I$ of leaves at $0$, and a nonempty set $J$ of leaves at $1$. Each adjacency has a nonzero finite positive profile of thermal effusivities, with equal thermal lengths combined. There are no other edges. Each vertex has mass $m_v>0$ and ground $g_v\ge0$. The known cable data are the thermal lengths and the normalized profiles $w_{vw}(b)=A_{vw}(b)/(m_vm_w)$. Here $A_{vw}(b)$ is the aggregate effusivity at thermal length $b$ on that adjacency. At every $z>0$ apply unit total current at $0$ and zero current at all other vertices, in the zero initial temperature experiment at Laplace shift $z^2$. Measure $Y_v(z)=Z_{0v}(z)$ for every $v\ne0$.

For a profile $w$ use the pair $z\sum_b w(b)\coth(bz),z\sum_b w(b)\operatorname{csch}(bz)$. Denote the bridge pair by $(F,G)$, the left pairs by $(f_i,q_i)$, and the right pairs by $(p_j,r_j)$. Set $a=m_0$, $c=m_1$, $x_i=m_i$, $y_j=m_j$, and $u_v=g_v/m_v$. Define

$$
\begin{aligned}
h_i&=z^2+u_i+af_i,& k_j&=z^2+u_j+cp_j,\\
A_0&=z^2+u_0+cF+\sum_{i\in I}x_i(f_i-aq_i^2/h_i),\\
A_1&=z^2+u_1+aF+\sum_{j\in J}y_j(p_j-cr_j^2/k_j),\\
\Delta&=A_0A_1-acG^2.
\end{aligned}
$$

**Theorem 80.1 (Complete fibre with two distinct left types).** Suppose at least two left leaves differ in normalized profile or normalized ground. The measured curves determine both centre masses, all normalized grounds, and the total mass of each group of equal $(w,u)$ on either side. Every arbitrary positive redistribution within such a group leaves the measured curves fixed. Thus the fibre of aggregate thermal data is a product of open simplices at the known group totals.

*Proof.* Cable conormal blocks are $Az\left(\begin{smallmatrix}\coth(bz)&-\operatorname{csch}(bz)\\-\operatorname{csch}(bz)&\coth(bz)\end{smallmatrix}\right)$. Their eigenvalues are $Az\tanh(bz/2)$ and $Az\coth(bz/2)$. Adding the positive mass terms and nonnegative ground terms gives a positive definite vertex matrix. Eliminating the leaves gives the two-centre Schur matrix $\left(\begin{smallmatrix}aA_0&-acG\\-acG&cA_1\end{smallmatrix}\right)$. Its inverse and the leaf equations give

$$
Y_1=G/\Delta,\qquad
Y_i=(q_iA_1/(Gh_i))Y_1,\qquad
Y_j=(cr_j/k_j)Y_1.
\tag{80.1}
$$

All divisions here have strictly positive denominators. For any $j\in J$, $r_jY_1/Y_j-p_j=(z^2+u_j)/c$ recovers $c$ and $u_j$. For a left pair, $Y_iq_\ell/(Y_\ell q_i)=h_\ell/h_i$. If a second admissible network has $a'=a+d$ and $u_i'=u_i+e_i$, this identity yields

$$
d(f_\ell h_i-f_i h_\ell)+e_\ell h_i-e_i h_\ell=0 .
\tag{80.2}
$$

Write $f_i=zC_i$ for the finite sum of coth profiles. Clearing their denominators and using independence of finite polynomial-exponential sums as in Theorem 76.3 allows the polynomial powers of $z$ in (80.2) to be replaced by an independent variable while keeping all $C_i$ at any given $z>0$. The degree-three coefficient yields $d(C_\ell-C_i)=0$, and the degree-two coefficient makes all $e_i$ equal. If the profiles of the distinguished pair differ, $C_\ell-C_i$ is not identically zero, by comparison at the first unequal exponential length after subtracting the constant limit. Then $d=0$ and (80.2) forces the common $e_i$ to vanish. If they have equal profiles but $u_i\ne u_\ell$, the degree-one coefficient becomes $dC_i(u_i-u_\ell)$ and the constant coefficient becomes $e_i(u_i-u_\ell)$. These also give $d=e_i=0$.

Now $A_1=(G/q_i)(Y_i/Y_1)h_i$ and $A_0=(G/Y_1+acG^2)/A_1$ are known. For each centre the leading growth of $A_v-z^2$ is linear in $z$ and its constant term is $u_v$. This follows from $\coth(bz)=1+O(e^{-2bz})$ and exponential decay of the csch terms. The slope and then the constant term are recovered by the limits at infinity. After subtracting the known terms, the only unknowns appearing in $A_0$ and $A_1$ are the masses multiplied by $f_i-aq_i^2/h_i$ and $p_j-cr_j^2/k_j$, respectively. Within each side these functions depend only on its leaf type. The linear independence by type of Corollary 79.4 gives unique type totals, including a side with just one type where the sole function is positive. The formulas (80.1) also show that every redistribution within a type preserves all observed curves. Each such redistribution is physical by setting the cable effusivities to the prescribed $m_vm_ww_{vw}(b)$ and grounds to $m_vu_v$. $\square$

**Theorem 80.2 (Sharp calibrated scalar count).** Fix the cable data, both centre masses and all normalized grounds. Let $r_L,r_R$ be the respective counts of distinct types. Exactly $r_L+r_R$ scalar reads suffice in any nondegenerate open positive shift band to recover all type totals. A fixed design uses the bridge and one chosen left leaf. Every deterministic causal scalar design that recovers all type totals on the positive class must allow at least $r_L+r_R$ reads in the worst case.

*Proof.* A pair of bridge and chosen left reads at the same shift gives $A_1$ and $A_0$ separately by (80.1). Take $\min(r_L,r_R)$ paired shifts. Once the lower-dimensional side has been recovered, its entire response $A_v$ is known. Each further bridge read yields the other $A_v$ at that shift by $\Delta=A_0A_1-acG^2$. There are $|r_L-r_R|$ such shifts. All the required evaluation matrices can be chosen invertible together in any prescribed band. Indeed the independent analytic functions span their coefficient spaces by evaluation there. Each required determinant is therefore a nontrivial real analytic function of the tuple of shifts. The finite intersection of their nonvanishing sets is open and dense.

For the lower bound start with a connected open patch of strictly positive type totals, of dimension $r_L+r_R$. On any nonempty connected open submanifold of totals having one common partial transcript, a deterministic rule chooses a fixed next read, unless it has already stopped. The resulting scalar response is smooth on that submanifold by (80.1). If constant, it preserves the entire patch. Otherwise some tangential derivative is nonzero, and one can choose a smaller connected regular level patch on which the new response is fixed. Each read reduces the patch dimension by at most one. With fewer than $r_L+r_R$ reads this gives a transcript attained at distinct positive type totals. $\square$

**Corollary 80.3 (Sharp self readings on a fixed fibre).** In the experiment of Theorem 80.1, $|I|+|J|-r_L-r_R$ leaf self readings recover the individual leaf masses on the fibre. This lower bound holds even if each queried leaf supplies its complete self curve and the two centres also supply their complete self curves.

*Proof.* Block inversion gives

$$
Z_{ii}=\frac1{x_i h_i}+(aq_i/h_i)^2 Z_{00},\qquad
Z_{jj}=\frac1{y_j k_j}+(cr_j/k_j)^2 Z_{11},
$$

where $Z_{00}=A_1/(a\Delta)$ and $Z_{11}=A_0/(c\Delta)$. At any positive shift the only unknown in the corresponding formula is the individual mass. Read all but one leaf in each group. If fewer distinct leaves are read, some group has two unread leaves and permits an opposite small mass perturbation at those leaves. Every observation on that transcript is then preserved. $\square$

**Example 80.4 (Exact aliases on a seven-vertex metric tree).** Use the adjacencies $01,02,03,04,15,16$, all of thermal length $b=\log2$. In that order the normalized coefficients are $(5/4,1,1,2,3/2,3/2)$, and the normalized grounds in vertex order are $(0,2,0,0,1,0,0)$. The mass vectors $(2,3,1,4,2,2,5)$ and $(2,3,2,3,2,3,4)$ have identical observed curves. On each cable choose the physical length $L=b$ and $\kappa=\mu=m_vm_w w_{vw}$, so all six cables are strictly positive and the conormal blocks use the actual physical coefficients. The fibre is the product of the two positive split intervals with totals $m_2+m_3=5$ and $m_5+m_6=7$, with the other masses fixed. At $z=1$ the first tree minus the second has self differences $Z_{22}-Z'_{22}=3/26$ and $Z_{55}-Z'_{55}=1/51$. [Exact physical matrix replay](../heat-two-centres-80/replay.py)

### Corrected displays in §79

In Corollary 79.4 the frozen identity is

$$
X\sum_j x_j C_j(z)-aX^2\sum_j
\frac{x_j B_j(z)^2}{X^2+a C_j(z)X+u_j}=0.
$$

After division by $X$ and passage to infinity the first sum vanishes. The evaluation vectors span $\mathbb R^r$ as stated. In Example 79.5 the parameters are $k_i\in\{3,5\}$, $t_\ell\in\{1,2\}$ and the actual shifts are $z_n=n\log 2$. The replay bounds the sign of its rational determinant using $56/81<\log 2<1123/1620$.

## 追加锚（本行以下为增补区）

## 81. A fixed positive spectral prior for arbitrarily chosen heat ages

**Theorem 81.1 (A fixed hard positive prior gives a lower bound for private causal heat sensing).** Fix $N\ge1$, put $q=2N+2$, $d=q-1$, $n=q+2$, and choose
$$
0<\varepsilon\le {1\over4n(q-1)},\qquad \gamma=1-{1\over4n},\qquad R={1\over2q}.
$$
Set $\lambda_j=1+j\varepsilon$ for $0\le j<q$ and
$$
B=\left\{w:\sum_jw_j=1,\ \left\|w-{1\over q}{\bf1}\right\|_2\le R\right\}.
$$
There is a labelled complete $n$-vertex family $L_w$, $w\in B$, with every mass equal to one, no grounds, conductances at least $3/(4n)$, and common exact spectral gap $\gamma$. Its full physical two-port heat matrix is observed noiselessly. Its balanced unit-current DC dissipation and static two-port Kron matrix are
$$
Q(w)=\sum_j{w_j\over\lambda_j},\qquad K(w)={V\over Q(w)},\qquad V={1\over2}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$
Draw $w$ uniformly from $B$, independently before the algorithm’s private seed. Allow arbitrary Borel causal positive ages, repetitions, stopping, and randomized estimation, subject only to at most $N$ reads of the full two-by-two heat matrix. Define
$$
G_{ab}={\varepsilon\over(1+(a+b)\varepsilon)(1+(a+b+1)\varepsilon)},\quad0\le a,b\le N,
$$
let $G_-$ be its leading $N$-square principal submatrix, and put
$$
b_N={\det G\over\det G_-}>0,\qquad \delta_N={b_N\over2^{2N+1}},\qquad C_N={R^2\delta_N^2\over d+2}>0.
$$
Then every such algorithm satisfies
$$
\mathbb E_{w,\mathrm{seed}}(\widehat Q-Q(w))^2\ge C_N.
$$
Consequently its worst-case risk on this family is at least $C_N$, the same bound holds for squared Frobenius error in estimating $K(w)$, and
$$
\mathbb P_{w,\mathrm{seed}}\{\widehat Q=Q(w)\}=0.
$$
Thus a full-volume set of fixed inputs has zero probability of exact recovery for each algorithm. Conversely, every fixed countable subfamily of distinct $w$’s is identified almost surely by one read at a privately sampled age with a density on any prescribed nonempty open positive band. This contrast is asserted only for the experiment just stated.

**Proof.** Let $z=n^{-1/2}{\bf1}$, $e=(1,-1,0,\ldots,0)/\sqrt2$, and let $s$ have port entries $\sqrt{q/(2n)}$ and hidden entries $-\sqrt{2/(qn)}$. Choose an orthonormal frame $E$ for $\{z,s\}^{\perp}$ whose first column is $e$. For $v_w=(\sqrt{w_j})_j$, set $u=e_1-v_w$ and
$$
U_w=I-{2uu^T\over u^Tu},\qquad L_w=\gamma ss^T+EU_w\operatorname{diag}(\lambda_j)U_w^TE^T.
$$
Since $w_j\ge1/(2q)$, $u\ne0$ and $U_we_1=v_w$. The spectrum off $z$ is $\{\gamma,\lambda_0,\ldots,\lambda_{q-1}\}$, while $\|L_w-(I-zz^T)\|_{\rm op}\le1/(4n)$. Hence every off-diagonal entry is at most $-3/(4n)$, giving a strictly positive complete conductance network with fixed masses and ports.

Spectral calculus gives, with $J$ inserting the two ports,
$$
H_w(t)=J^Te^{-tL_w}J={O\over n}+{q\over2n}e^{-\gamma t}O+F_w(t)V,\qquad F_w(t)=\sum_jw_je^{-\lambda_jt},
$$
where $O$ is the all-ones two-by-two matrix. Thus each full read supplies exactly the scalar $F_w(t)=\operatorname{tr}(VH_w(t))$. Integrating the balanced component yields $Q(w)=e^TL_w^\dagger e=\sum_jw_j/\lambda_j$; the hidden principal block is positive definite, so its Schur complement is $K(w)=V/Q(w)$.

For queried ages $t_1,\ldots,t_k$, pad to $N$ values and put $x_i=e^{-\varepsilon t_i}$ and
$$
p(X)=(X-1)\prod_{i=1}^N(X-x_i)^2=\sum_{j=0}^{q-1}c_jX^j.
$$
Then $c$ annihilates normalization and all reads. Moreover $\|c\|_2\le2^{2N+1}$ and
$$
-a\cdot c={1\over\varepsilon}\int_0^1X^{1/\varepsilon-1}(1-X)\prod_i(X-x_i)^2\,dX,qquad a_j={1\over\lambda_j}.
$$
The right side is the squared norm of the monic degree-$N$ polynomial $\prod_i(X-x_i)$ for the positive weight above. Its monomial Gram matrix is $G$; minimizing over lower coefficients gives the Schur complement $b_N=\det G/\det G_->0$. Therefore, for the common null space $S$ of normalization and reads,
$$
\|P_Sa\|_2\ge {|a\cdot c|\over\|c\|_2}\ge\delta_N.
$$

Freeze the private seed. Points in the same affine fibre give identical noiseless replies and hence identical transcripts under the fixed causal policy. Conditional on any transcript, a uniform ball in the normalization hyperplane remains uniform on an affine section; the next Borel-chosen age is therefore fixed under that conditioning. Induction applies even for discontinuous causal policies, repetitions, and stopping. If the current section has radius $\rho$ and dimension $m$, a nonredundant read leaves radius $\sqrt{\rho^2-Y^2}$ and dimension $m-1$, and
$$
\mathbb E\left[{\rho_{\rm next}^2\over m_{\rm next}+2}\middle|\text{transcript}\right]={\rho^2\over m+2};
$$
redundant reads preserve the ratio. Padding stopped procedures to horizon $N$ and iterating gives $\mathbb E[\rho^2/(m+2)]=R^2/(d+2)$. Hence the conditional variance of $Q$ is $\rho^2\|P_Sa\|_2^2/(m+2)$, at least $\rho^2\delta_N^2/(m+2)$. Conditional mean-square optimality proves the stated bound after averaging seeds. The same conditional laws are nonatomic along $Q$, proving exact recovery has probability zero and, by Fubini, the fixed-input full-volume assertion.

For $K$, write $\kappa=1/Q$, so $1\le\kappa\le\lambda_{q-1}$. For any matrix estimate set $\widehat\kappa=\operatorname{tr}(V\widehat K)$ and clip it to this interval. Clipping cannot increase error, and $\kappa\mapsto1/\kappa$ is 1-Lipschitz there, so $\|\widehat K-K\|_F^2\ge(\widehat Q-Q)^2$. The bound follows.

Finally, for distinct $w,w'$, $F_w(t)-F_{w'}(t)=e^{-t}\sum_j(w_j-w'_j)e^{-j\varepsilon t}$ is a nonzero polynomial in $e^{-\varepsilon t}$ and has finitely many positive zeros. A density on any open positive band avoids each collision set almost surely; a countable union remains null. A fixed enumeration and first matching value give a Borel one-read decoder for every member of any countable family. Thus the continuous prior, chosen before the seed, is essential to this quantitative noiseless lower bound. $\square$

**Corollary 81.2 (Sharp fixed-budget coalescence order).** At fixed $N$, as the common pole spacing $\epsilon\downarrow0$, the optimal squared minimax risks for $Q$ and $K$ on the physical ball are each $\Theta_N(\epsilon^{4N+2})$. The upper bound uses the known mass and $N$ deterministic positive ages.

*Proof.* Set $a=1/\epsilon$. The Gram ratio $b_N$ of the lower bound is the squared norm of the monic degree-$N$ orthogonal polynomial for $a x^{a-1}(1-x)\,dx$ on $[0,1]$. It satisfies

$$
b_N=\frac{aN!(N+1)!(a+N)}
   {(a+2N+1)\,[(a+N)_{N+1}]^2},
\qquad
b_N\sim N!(N+1)!\epsilon^{2N+1},
$$

where $(x)_j=x(x+1)\cdots(x+j-1)$. To see this, divide the $N$-th derivative of $x^{a+N-1}(1-x)^{N+1}$ by $x^{a-1}(1-x)$. The quotient is a polynomial of degree $N$ with leading coefficient $(-1)^N\Gamma(a+2N+1)/\Gamma(a+N+1)$. Integration by parts $N$ times gives orthogonality to lower powers, with zero boundary terms. The squared norm of its monic normalization is its inner product with $x^N$. Integrating by parts again gives $aN!B(a+N,N+2)\Gamma(a+N+1)/\Gamma(a+2N+1)$, the displayed formula. Thus the causal lower bound has order $\epsilon^{4N+2}$.

For the upper bound let $t_1,\ldots,t_N$ be the distinct positive roots of the monic orthogonal polynomial of degree $N$ for the measure $t e^{-t}\,dt$ on $(0,\infty)$. Include $t_0=0$. Let the weights $\omega_i$ be the $e^{-t}\,dt$ integrals of the Lagrange cardinal polynomials at these nodes. The resulting Gauss–Radau quadrature integrates every polynomial of degree at most $2N$. Indeed divide such a polynomial by $t\prod_{i=1}^N(t-t_i)$. The remainder is interpolated at the nodes, and the quotient has degree at most $N-1$, so orthogonality makes the integral of the divisible term zero. Applying exactness to the square of each cardinal polynomial shows $\omega_i>0$, and the weights sum to one.

At each positive node recover $F_w(t_i)$ from the balanced heat observation. The value at zero is given by $F_w(0)=1$. Integrate $g_w(t)=e^t F_w(t)$ by the quadrature. The exact integral against $e^{-t}\,dt$ is $Q(w)$. Each term $e^{-j\epsilon t}$ in $g_w$ has remainder bounded by $(j\epsilon t)^{2N+1}/(2N+1)!$ after its degree-$2N$ Taylor polynomial, for all $t\ge0$. The polynomial terms cancel, and the integral and quadrature moments of order $2N+1$ are finite. Since $w_j\ge0$ and the weights sum to one, the uniform absolute error is $O_N(\epsilon^{2N+1})$. Clip the estimate to the known range $[1/(1+(2N+1)\epsilon),1]$ before computing $V/Q$. Inversion is uniformly Lipschitz there, giving the same squared-risk order. The lower bound applies to every admitted causal design. $\square$

## 追加锚（本行以下为增补区）
