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
