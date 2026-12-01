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
