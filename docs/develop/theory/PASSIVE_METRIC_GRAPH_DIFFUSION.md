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
