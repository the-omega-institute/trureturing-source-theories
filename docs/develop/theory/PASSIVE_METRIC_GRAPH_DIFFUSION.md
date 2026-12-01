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
