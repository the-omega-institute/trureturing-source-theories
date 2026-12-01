# Exact finite-data aliases for scalar Euclidean Neumann diffusion

For every prescribed finite schedule of heat ages and positive real Laplace-shift jets, there are two smooth scalar diffusions on one domain in $\mathbb R^3$ that agree on every measured port matrix and differ at DC. They use the same normalized flux profiles, the same temperature averages and the same total heat capacity. The proof gives a full symmetric-matrix Jacobian and attains exact equality at positive tube radius. This manuscript gives an ordinary mathematical proof based on the original construction and a separate independent audit. Corrections and extensions may be appended after the final anchor.

## 1. Physical experiment and exact matching

**Theorem 1.1 (Exact aliases at positive tube radius).** Fix an integer $p\ge2$, a proportionality constant $\tau>0$ and a nonzero balanced current $j\in\mathbb R^p$, so $\mathbf 1^\top j=0$. Prescribe distinct ages $t_b>0$ and distinct positive real Laplace shifts $s_l$, with derivative orders $0,\ldots,k_l-1$ at $s_l$ for an integer $k_l\ge1$. Either list can be empty, with $m=\#\{t_b\}+\sum_l k_l\ge1$. Write $d=p(p+1)/2$.

For every sufficiently small $\varepsilon>0$ there is a bounded connected $C^\infty$ domain $\Omega_\varepsilon\subset\mathbb R^3$ made from tubes of radius $\varepsilon$ and smooth junctions. It has $p$ disjoint relatively open boundary windows $W_i$ with nonnegative profiles $g_i\in C_c^\infty(W_i)$ of surface integral one. On this domain there is an open real-analytic $(m+1)d$-parameter family of smooth positive scalar conductivities $\kappa$ and capacities $\rho=\tau\kappa$. The domain, windows, profiles and coefficients near the windows are fixed across the family. Its total heat capacity $C_\ast=\int_{\Omega_\varepsilon}\rho\,dx$ is common across the family and all radii. The coefficients are bounded above and below by positive multiples of $\varepsilon^{-2}$, uniformly on the parameter neighborhood.

In the zero-initial-temperature experiment take

$$
\rho u_t-\operatorname{div}(\kappa\nabla u)=0,\qquad
\kappa\partial_n u=\sum_{i=1}^p I_i g_i,\qquad
(Cu)_i=\int_{\partial\Omega_\varepsilon}g_i u\,dS.
$$

Thus $I_i$ is integrated physical flux and the output is a surface-weighted temperature average. Let $H(t)$ be the impulse matrix for this input and output and let $R(s)$ be the response matrix for the loaded equation $(-\operatorname{div}(\kappa\nabla)+s\rho)u=0$. Put

$$
B=\lim_{s\downarrow0}\left(R(s)-\frac{\mathbf 1\mathbf 1^\top}{sC_\ast}\right).
$$

The map to the full tuple $(H(t_b),R^{(h)}(s_l),B)$, where $0\le h<k_l$, is a local real-analytic diffeomorphism at an interior model, with target $\operatorname{Sym}(p)^{m+1}$. For some $\delta_\ast>0$ independent of $\varepsilon$, and for every $|\delta|<\delta_\ast$, there is a model on the same domain with all the prescribed heat matrices and resolvent jets equal to those at the interior model and with

$$
B_\delta-B_0=\delta\,\frac{jj^\top}{\|j\|^2}.
$$

The models form a real-analytic path in $\delta$. The prescribed jets of $R(s)^{-1}$ agree as well. The balanced DC admittance is the inverse on $\mathbf 1^\perp$ of the compression of $B$ to that space. It differs for $\delta\ne0$, with an operator-norm gap bounded below by a positive constant times $|\delta|$ uniformly in $\varepsilon$. The signed ordinary steady dissipation change for $j$ is $\delta\|j\|^2$. For the unit-mass equilibrium mobility it is $C_\ast\delta\|j\|^2$.

## 2. Loaded forms and the constant mode

Use the forms $a(u,v)=\int\kappa\nabla u\cdot\nabla\overline v$ and $b(u,v)=\int\rho u\overline v$ on $V=H^1(\Omega_\varepsilon)$. On a finite metric graph, use edgewise integrals with conductivities $c_e$ and capacities $\tau c_e$ on continuous edgewise $H^1$ functions, and take $C$ to be evaluation at the marked vertices. In each case the norm is $(a(u,u)+b(u,u))^{1/2}$ and the embedding into the mass space is dense and compact, by the usual Sobolev compact embedding on the domain or on each of the finitely many intervals. The trace or endpoint inequality bounds $C$ on $V$. The nonnegative self-adjoint mass-space operator $A$ associated to the closed energy form has constants as its kernel, since zero energy forces constancy and the geometry is connected. Truncation to $[0,1]$ decreases energy and preserves the form domain, so the homogeneous semigroup is Markov and conservative.

The weak loaded equation is $(a+s b)(u,v)=I\cdot\overline{Cv}$. With $U=C(A+1)^{-1/2}$, form representation and the spectral theorem give

$$
R(s)=U(A+1)(A+s)^{-1}U^\ast,\qquad
H(t)=U(A+1)e^{-tA}U^\ast. \tag{1}
$$

In a mass-orthonormal eigenbasis with eigenpairs $(\phi,\lambda)$, the impulse gives spectral coefficients $I\cdot\overline{C\phi}$. Divided by $(1+\lambda)^{1/2}$ these coefficients are square summable since the load is in $V^\ast$. Propagation by $e^{-t\lambda}$ gives an element of $V$ at each positive time. Convolution against a time-dependent input gives the zero-initial-value weak forced equation coefficientwise. Diagonal Tonelli with the finite positive spectral measures of $U^\ast$, followed by polarization, gives $\int_0^\infty e^{-st}H(t)\,dt=R(s)$ for real $s>0$ and local integrability at $t=0$.

The normalized constant is $1/\sqrt{C_\ast}$ and $C1=\mathbf 1$. Its contribution to $R(s)$ is exactly $\mathbf 1\mathbf 1^\top/(sC_\ast)$. On the orthogonal complement there is a spectral gap and $(1+\lambda)/\lambda$ is bounded, giving the regular part $B$. Write $L(u)=b(u,1)$. Stabilize the energy with the form

$$
a^\sharp(u,v)=a(u,v)+L(u)L(\overline v)/C_\ast.
$$

For real coefficients the second factor is $\overline{L(v)}$. Writing it as $L(\overline v)$ also specifies the holomorphic extension in the coefficients. Testing the stabilized equation with $1$ gives $L(u)=\mathbf 1^\top I$. After subtracting the constant $(\mathbf 1^\top I)/C_\ast$, the solution is mass-mean-zero and solves the DC equation with load $I\cdot\overline{Cv}-(\mathbf 1^\top I)L(\overline v)/C_\ast$. Therefore the stabilized response is $B+\mathbf 1\mathbf 1^\top/C_\ast$. This prescription extends $B$ holomorphically when the stabilized equation remains coercive and the total capacity stays fixed.

For real models the matrices are symmetric by real spectral calculus. At $s>0$, $R(s)$ is positive definite because the load functionals are independent and the response quadratic is the positive loaded form evaluated on the solution. For the graph, continuous piecewise linear tests can prescribe port values independently. On the domain, smooth tests equal to one near one profile support and zero near the others give the same independence. Testing the balanced DC equation with its solution yields positive definiteness of the compression of $B$ to $\mathbf 1^\perp$.

## 3. A positive graph family with full matrix rank

Set $q=m+1$, $N=dq$ and $n=2p+N+1$. Let $w=\mathbf 1_n/\sqrt n$ and let $J:\mathbb R^p\to\mathbb R^n$ be the port coordinate inclusion. The $d$ unit vectors $v_a$ are the $e_i$ and the $(e_i+e_j)/\sqrt 2$ for $i<j$. Their projectors $M_a=v_av_a^\top$ form a basis of $\operatorname{Sym}(p)$ since off-diagonal entries first determine the pair coefficients and then the diagonals determine the rest.

Choose orthonormal $u_{ab}\in w^\perp$ for $1\le a\le d$, $1\le b\le q$ with $J^\top u_{ab}=\gamma v_a$, where $\gamma=1/\sqrt{8N}$. To construct them, let $T=(I-ww^\top)J$, $G=T^\top T=I_p-\mathbf 1\mathbf 1^\top/n\succeq I_p/2$, and let $Z$ be the matrix of desired port columns. Then $E_0=TG^{-1}Z$ has $J^\top E_0=Z$ and $E_0^\top E_0=Z^\top G^{-1}Z\preceq I_N/4$ because $\|Z\|_F^2=1/8$. As $n-1-p\ge N$, there is a matrix $F$ with $N$ orthonormal columns in $w^\perp\cap\operatorname{range}(T)^\perp$. The columns of $E_0+F(I_N-E_0^\top E_0)^{1/2}$ have the required properties.

Fix $0<\lambda_\ast<\Lambda$ and $D_0>4\Lambda$. For $x_{ab}$ in a small interval about $\lambda_\ast$ contained in $(0,\Lambda)$ with $|x_{ab}-\lambda_\ast|<\lambda_\ast/(2n)$, set

$$
S(x)=\lambda_\ast(I-ww^\top)+\sum_{a,b}(x_{ab}-\lambda_\ast)u_{ab}u_{ab}^\top.
$$

The perturbation norm is the largest $|x_{ab}-\lambda_\ast|$. Hence the off-diagonals are strictly below $-\lambda_\ast/(2n)$, and $Sw=0$. Use a positive complete graph with unit edges of conductivity $-S_{uv}$ and a unit loop at $v$ of conductivity $(D_\ell-S_{vv})/2$. A loop can be split into three edges of length $1/3$ with the same coefficient, preserving the form and the matching conditions at the inserted degree-two vertices. Fix $c_{\rm lead}>0$. For $\ell>0$ attach a lead of length $\ell$ and conductivity $c_{\rm lead}$ to each original port, moving the port to the free tip. Take $D_\ell=D_0-2pc_{\rm lead}\ell/n>4\Lambda$ for small $\ell$. The complete-graph edges have coefficient sum $\operatorname{tr}(S)/2$ and the loops have sum $(nD_\ell-\operatorname{tr}(S))/2$. With lead capacity included the total is

$$
C_\ast=\tau(nD_\ell/2+pc_{\rm lead}\ell)=\tau nD_0/2.
$$

At $\ell=0$, write $z=\sqrt{\tau s}$, $f(s)=z/\sinh z$ and $h(s)=D_0(\cosh z-1)$. Solving $u''=\tau su$ by the two endpoint basis functions $\sinh(z(1-r))/\sinh z$ and $\sinh(zr)/\sinh z$ gives the unit-edge conormal matrix with diagonal $cz\coth z$ and off-diagonal $-cf(s)$. A loop contributes $2cf(s)(\cosh z-1)$ to its vertex diagonal. The assembled matrix is $f(s)(S+h(s)I)$, so for real $s>0$,

$$
R_0(s)=f(s)^{-1}J^\top(S+h(s)I)^{-1}J. \tag{2}
$$

For $\theta=\arccos(1-\lambda/D_0)$ on the real spectrum, the heat multiplier is

$$
\begin{aligned}
\Phi_t(\lambda)
&=\frac{2}{D_0\tau}\sum_{k\in\mathbb Z}e^{-t(\theta+2\pi k)^2/\tau}\\
&=\frac{1}{D_0\sqrt{\pi\tau t}}\left[1+2\sum_{k\ge1}e^{-k^2\tau/(4t)}T_k(1-\lambda/D_0)\right],
\end{aligned} \tag{3}
$$

where $T_k$ is the Chebyshev polynomial of degree $k$. Indeed, the $2\pi$-periodization of $(z^2+\theta^2)^{-1}$ has Fourier coefficients $e^{-|k|z}/(2z)$, by the Fourier integral on the real line. Summing that geometric series gives $\sinh z/[2z(\cosh z-\cos\theta)]$. Termwise integration of the nonnegative first series in (3) against $e^{-st}$ then gives $f(s)^{-1}/(h(s)+\lambda)$, including at $\lambda=0$. Equation (1), Laplace uniqueness and continuity for $t>0$ identify the observed heat matrix as $J^\top\Phi_t(S)J$. The periodized Gaussian gives the second series. On every compact complex $\lambda$ set the Chebyshev recurrence bounds the Chebyshev values by a geometric sequence, so (3) is entire in $\lambda$. At $s=0$, the scalar contribution on the zero eigenspace in (2) is $2/(D_0\tau s)+1/(6D_0)+O(s)$. Its pole agrees with the common capacity and its finite part is fixed. Thus the variable part of $B_0$ is $J^\top S^\dagger J$, with $\dagger$ the inverse on $w^\perp$ and zero on $w$.

Use $q$ scalar rows $F_r$ consisting of $\Phi_{t_b}$, the powers $(\lambda+h(s_l))^{-i}$ for $1\le i\le k_l$ at each shift, and $1/\lambda$. Up to fixed terms, these rows give the target tuple after an invertible triangular row change. In fact derivative order $a$ of $f(s)^{-1}/(\lambda+h(s))$ at $s_l$ has highest pole order $a+1$ with coefficient $f(s_l)^{-1}(-1)^a a! h'(s_l)^a\ne0$ and all other terms have smaller order at the same pole.

The derivatives $F_r'$ are linearly independent on every open subinterval of $(0,\Lambda)$. A relation would make a linear combination of the $F_r$ constant. Meromorphic continuation and principal parts at zero and at the distinct points $-h(s_l)$ eliminate all rational rows. In the entire relation that remains, set $\lambda=D_0(1-\cos\theta)$ and compare nonconstant Fourier coefficients in (3). For all $k\ge1$ there is a vanishing linear combination of the numbers $t_b^{-1/2}e^{-k^2\tau/(4t_b)}$. Divide by the exponential for the largest age and take $k\to\infty$ to eliminate its coefficient. Repeat for the other ages. This also proves independence if either list is empty.

The columns $(F_r'(\lambda))_r$ therefore span $\mathbb R^q$ as $\lambda$ varies in the permitted interval. Choose distinct $\lambda_b$ giving a basis and put $x_{\ast,ab}=\lambda_b$. The reducing directions $u_{ab}$ stay fixed as $x$ varies, including when eigenvalues coincide. The variable part of each compressed row is $\gamma^2\sum_{a,b}F_r(x_{ab})M_a$. In the basis $(M_a)$ and the transformed scalar rows the joint derivative is the direct sum of $d$ copies of $\gamma^2[F_r'(\lambda_b)]_{r,b}$. It is invertible onto the entire symmetric matrix tuple.

## 4. Complex form estimates and positive leads

Use the real reference energy-plus-mass norms at $x_\ast$. Take a sector $|\arg s|\le\theta_0<\pi$ with $|s|\ge s_{\min}>0$, where $s_{\min}$ can be chosen below all specified shifts when there are any. The real part of the reference loaded form on $(u,u)$ after rotation by $e^{-i\arg(s)/2}$ is at least

$$
\cos(\theta_0/2)\big(a_{\rm ref}(u,u)+|s|b_{\rm ref}(u,u)\big).
$$

The coefficients in the graph and tube constructions are affine in $x$. On a small complex polydisk about $x_\ast$, their relative changes from the reference are uniformly bounded by a constant $\eta$ that can be made arbitrarily small. The change in the rotated form is bounded by $\eta(a_{\rm ref}(u,u)+|s|b_{\rm ref}(u,u))$ on $(u,u)$. The conjugation is in the test argument only. Complex Lax–Milgram gives a uniformly bounded inverse from the form dual to the form domain, using $|s|\ge s_{\min}$. The inverse-operator series gives local holomorphy in $x,s$. For the stabilized form it suffices to prove that $a_{\rm ref}+|L_{\rm ref}|^2/C_\ast$ uniformly controls the squared reference norm. Indeed, $|L_x(u)-L_{\rm ref}(u)|\le\eta\sqrt{C_\ast}\|u\|_V$ by mass Cauchy–Schwarz, so the stabilized perturbation is small in bounded form norm too.

As $\ell\downarrow0$, the core reference norms are uniformly equivalent to those at $\ell=0$. On a lead the difference from the core endpoint value is at most $\sqrt{\ell/c_{\rm lead}}\sqrt{a_{\rm ref}(u,u)}$. The core trace bound then gives uniformly bounded tip functionals, and the lead mass norm is at most $C\sqrt\ell\|u\|_V$. Along any simple graph path of uniformly bounded weighted length $\sum_e L_e/c_e$, temperature differences are bounded by $C\sqrt{a_{\rm ref}(u,u)}$ by Cauchy–Schwarz. Averaging with respect to the mass from a fixed core vertex and using $C_\ast$ yields uniform control of the full form norm by the stabilized reference form.

For load $I$, restrict the loaded solution $u_\ell$ to the core and test with a core function extended constantly along the leads. The lead energy vanishes and the lead mass pairing is $O(\ell)\|u_\ell\|_V\|v\|_V$ by the two lead mass bounds. The core coefficient change is $O(\ell)$, and the load on extended tests is exactly the core load. For the stabilized comparison, each mean changes by $O(\ell)$ in the relevant dual norm under restriction or constant extension, by the same mass estimates and the core coefficient change. Coercivity gives $\|u_\ell\|_V\le C\|I\|$. Comparing with the zero-lead solution and returning from the core endpoints to the tips therefore gives, on the common polydisk and sector,

$$
\|R_\ell(s,x)-R_0(s,x)\|\le C\sqrt\ell(1+|s|),
\qquad \|B_\ell(x)-B_0(x)\|\le C\sqrt\ell . \tag{4}
$$

For heat take $\pi/2<\theta_0<\pi$ and orient the contour $\mathcal C$ inward on the ray of angle $-\theta_0$ to radius $s_{\min}$, along the arc through the positive real axis, and outward on the ray of angle $+\theta_0$. For a real model,

$$
H(t)=\frac{1}{2\pi i}\int_{\mathcal C}e^{st}R(s)\,ds. \tag{5}
$$

In (1), $|s+\lambda|\ge\cos(\theta_0/2)(|s|+\lambda)$ for $\lambda\ge0$, so $(1+\lambda)/|s+\lambda|$ is uniformly bounded on the contour. Fubini is justified by the finite spectral measures of $U^\ast$ and exponential ray decay. For fixed $\lambda$, closing on a large left arc encloses $-\lambda$, including zero when $\lambda=0$, and gives the scalar inverse Laplace integral $e^{-\lambda t}$. The uniform loaded form and port bounds continue (5) holomorphically in $x$. The ray weight integrates the factor $1+|s|$ in (4) at every prescribed age. Cauchy estimates in $x$ on a smaller polydisk and in $s$ on disks around each $s_l$ now give convergence of the tuple including $B$ in $C^1$ in the real parameters as $\ell\downarrow0$. Fix $\ell>0$ small enough that its joint derivative at $x_\ast$ remains invertible. Denote this graph by $\Gamma$ and its tuple by $Y_\Gamma$.

## 5. Smooth embedding, windows and capacity

Subdivide loops into triangles, place the finitely many vertices in general position in $\mathbb R^3$ and join by segments. Segments with disjoint endpoint pairs are skew and incident directions are distinct. Scale the drawing until every length is shorter than its assigned graph length. On each open edge select a ball meeting the drawing only in an interior straight piece. In the ball add a transverse smooth oscillation with a compact cutoff equal to one on a subinterval. Its length for fixed nonzero small amplitude is unbounded with frequency, by integrating the absolute transverse derivative on that subinterval. The longitudinal coordinate stays strictly increasing, and the support and amplitude can keep the modified piece in the ball. With frequency fixed sufficiently large, continuous variation of amplitude realizes the assigned length. This gives fixed embedded smooth arcs, straight at the ends, with bounded curvature.

At a vertex of degree at least two use a reference ball of radius $R$ with outward cylinders of radius one along the unit incident rays $d$. For two rays $d,d'$ meeting at angle $\alpha>0$ and $z,z'\ge0$,

$$
|zd-z'd'|^2=(z-z')^2\cos^2(\alpha/2)+(z+z')^2\sin^2(\alpha/2).
$$

Choose $R$ large enough to separate the cylinders outside the ball and their seam neighborhoods. In axial coordinates $zd+y$, $y\perp d$, the seam is at $z=\sqrt{R^2-1}$. Replace the squared radial boundary $\max(R^2-z^2,1)$ in that neighborhood by

$$
\tfrac12\big(R^2-z^2+1+\psi(R^2-z^2-1)\big),
$$

where $\psi$ is the convolution of $|\cdot|$ with an even nonnegative smooth unit-integral function supported in a small interval. It equals $|\cdot|$ outside the interval, is at least $|\cdot|$ everywhere, and the squared radius stays positive at the seam. The exterior matches the sphere and each cylinder smoothly outside the seam region. Cut all cylinders at axial coordinate $A_v>R+2$, increasing it if needed for separation. The room is connected and Lipschitz including its cut faces, and smooth on its exterior away from the right-angle cut rims.

At a lead tip use the reference cap $F(|y|^2)+G(-z)<1$ before cutting. Choose smooth $F$ zero for $|y|^2\le1/4$, with $F(1)=1$ and $F'(r)>0$ for $r>1/4$, and $G$ zero for arguments $\le0$, with $G(1)=1$ and $G'(r)>0$ for $r>0$. For example, integrate smooth functions flat at their thresholds and strictly positive to the right, then normalize. The defining level has nonzero gradient since either $G$ contributes a nonzero axial derivative or $F$ contributes a nonzero transverse one at $|y|>0$. This gives a planar disk $z=-1$, $|y|<1/2$ and a straight cylinder for $z>0$, cut at some $A_v>1$.

Scale each reference room by $\varepsilon$ about its vertex and trim the incident arc by $A_v\varepsilon$ at that end, in its straight segment. Take the normal disk tube of radius $\varepsilon$ along each trimmed arc. For sufficiently small $\varepsilon$, normal coordinates are embedded by local invertibility and by compact separation of nonlocal pairs on each fixed arc. Distinct compact arc pieces away from the vertices have positive separation. Near a vertex the ray inequality separates outward pieces once $A_v\sin(\alpha/2)$ exceeds the reference cross-section radii. The portions beyond $A_v\varepsilon$ lie past the rounded ball, and the room on the same ray ends at its full perpendicular interface disk. Thus the only joins are the designated disks. These disks are internal interfaces and the exterior continues as the same straight cylinder on both sides. The glued domain is smooth, bounded and connected. Choose a window in each planar cap disk and a smooth nonnegative reference bump of integral one supported inside it. The scaled profile is $g_i(v_i+\varepsilon z)=\varepsilon^{-2}g_i^{\rm ref}(z)$ on its support. Its flux measure is non-atomic and has integral one for every positive radius.

Let $A_\varepsilon=\pi\varepsilon^2$ and $d\nu=dx/A_\varepsilon$. Use provisional conductivity $c^0=c_e(x)$ on each tube. In a room take a smooth convex interpolation of the incident coefficients, with weights equal to their corresponding edge indicators near the separated cuts. The tip room has coefficient $c_{\rm lead}$ throughout. The common collars make the provisional coefficient smooth across the joins. The normalized volume of each tube is $L_e+O(\varepsilon)$, where $L_e$ is its graph length, and each room has normalized volume $O(\varepsilon)$. Thus $\int\tau c^0\,d\nu=C_\ast+O(\varepsilon)$ uniformly on the complex polydisk. Take a fixed nonnegative nonzero longitudinal bump $\chi$ on a core edge, supported away from the joins and constant on each disk section. Its normalized integral stays bounded and bounded away from zero. Set

$$
c=c^0+\frac{(C_\ast-\int\tau c^0\,d\nu)\chi}{\tau\int\chi\,d\nu},
\qquad \kappa=c/A_\varepsilon,\qquad \rho=\tau\kappa. \tag{6}
$$

The correction is affine in $x$ and uniformly $O(\varepsilon)$. The real coefficients $c$ stay in a fixed positive box on a common small neighborhood. The capacity is exactly $C_\ast$, and the coefficients on the caps are independent of $x$. The normalized-volume forms with $c,\tau c$ are exactly the physical forms with $\kappa,\rho$ and Lebesgue volume.

## 6. Form convergence for the normalized boundary loads

In an arclength coordinate $r$ on a fixed arc choose an orthonormal parallel normal frame, whose normal vectors have purely tangential derivatives. For $y$ in the unit disk use physical displacement $\varepsilon y$ in this frame and put $\mu=1-\varepsilon\,\mathrm{curv}(r)\cdot y$, with the curvature vector expressed in the frame. The axial metric factor is $\mu^2$ and the transverse one is $\varepsilon^2 I$, with zero cross terms. Parametrize the trimmed arclength by $r=A_v\varepsilon+\beta_e X$, where $X\in[0,L_e]$ and $\beta_e=1-(A_v+A_w)\varepsilon/L_e$. Relative to $dX\,dy/\pi$ the normalized volume multiplier is $\beta_e\mu$ and the axial energy multiplier is $(\beta_e\mu)^{-1}$. Both are uniformly $1+O(\varepsilon)$, and the transverse gradient term controls $\varepsilon^{-2}|\partial_y u|^2$.

Write $V_\varepsilon,V_\Gamma$ for the real reference form norms on the two geometries. The squared tube-domain norm is uniformly equivalent to $\int(|\nabla u|^2+|u|^2)\,d\nu$. Denote the unweighted disk average on an edge by $m_e(X)$. Jensen gives $\|m_e\|_{H^1}\le C\|u\|_{V_\varepsilon}$ and $\|m_e'\|_{L^2}\le C\|\nabla u\|_{L^2(d\nu)}$. Disk Poincaré gives $\|u-m_e\|_{L^2(\mathrm{tube},d\nu)}\le C\varepsilon\|\nabla u\|_{L^2(\mathrm{tube},d\nu)}$.

On a fixed connected Lipschitz reference room $D_v$, the difference of its volume mean and either a cut-disk mean or the normalized cap-bump mean is a bounded trace functional on $H^1(D_v)$ that annihilates constants. Trace and Poincaré bound it by $C\|\nabla u_{\rm ref}\|_{L^2(D_v)}$. Scaling yields $\|\nabla u_{\rm ref}\|_{L^2(D_v)}^2=\pi\varepsilon\|\nabla u\|_{L^2(\varepsilon D_v,d\nu)}^2$. If $U_v$ is the physical room mean, this gives

$$
\begin{aligned}
|m_e(\mathrm{end})-U_v|&\le C\sqrt\varepsilon\,\|\nabla u\|_{L^2(\mathrm{room},d\nu)},\\
|C_{\varepsilon,i}u-U_{\mathrm{tip},i}|&\le C\sqrt\varepsilon\,\|\nabla u\|_{L^2(\mathrm{cap},d\nu)} .
\end{aligned} \tag{7}
$$

The traces from both sides of a cut agree for $H^1$ functions. The endpoint of the disk average equals the interface mean by density and continuity of the cylinder trace. The one-dimensional endpoint inequality and (7) bound each $|U_v|$ by $C\|u\|_{V_\varepsilon}$, and they bound the port operators uniformly. Scaled Poincaré in a room gives $\|u-U_v\|_{L^2(\mathrm{room},d\nu)}\le C\varepsilon\|\nabla u\|_{L^2(\mathrm{room},d\nu)}$. The $O(\varepsilon)$ normalized room volume then gives $\|u\|_{L^2(\mathrm{room},d\nu)}\le C\sqrt\varepsilon\|u\|_{V_\varepsilon}$.

Extend a graph function by $Ev=v_e(X)$ on each tube and by its incident vertex value constantly in each room. Matching traces give an $H^1$ extension with $\|Ev\|_{V_\varepsilon}\le C\|v\|_{V_\Gamma}$. In the reverse direction define $Pu$ by adding affine endpoint corrections to $m_e$ to attain $U_v$ at each vertex. By (7) and the fixed edge lengths the corrections have graph $H^1$ norm at most $C\sqrt\varepsilon\|\nabla u\|_{L^2(d\nu)}$. Thus $PE$ is the identity and

$$
\begin{aligned}
\|Pu\|_{V_\Gamma}&\le C\|u\|_{V_\varepsilon},&
\|(Pu)'\|_{L^2(\Gamma)}&\le C\|\nabla u\|_{L^2(d\nu)},\\
\|u-EPu\|_{L^2(d\nu)}&\le C\sqrt\varepsilon\,\|\nabla u\|_{L^2(d\nu)},&
C_\varepsilon E&=C_\Gamma,\\
\|C_\varepsilon u-C_\Gamma Pu\|&\le C\sqrt\varepsilon\|u\|_{V_\varepsilon}.
\end{aligned} \tag{8}
$$

The difference $u-EPu$ uses disk Poincaré and the corrections on tubes and room Poincaré in rooms. The load identity uses the cap integral one.

On each tube, $a_\varepsilon(u,Ev)$ has main term $c_e\int m_e'\overline{v_e'}$. The axial multiplier and (6) change this by at most $C\varepsilon\|u\|_{V_\varepsilon}\|v\|_{V_\Gamma}$ by Cauchy–Schwarz. The mass pairing has main term $\tau c_e\int m_e\overline{v_e}$ with the same error from the volume multiplier and (6). The room energy against $Ev$ vanishes, and each room mass pairing is $O(\varepsilon)\|u\|_{V_\varepsilon}\|v\|_{V_\Gamma}$ because each factor has an $O(\sqrt\varepsilon)$ room mass bound. Adding the endpoint corrections gives

$$
|a_\varepsilon(u,Ev)-a_\Gamma(Pu,v)|+
|b_\varepsilon(u,Ev)-b_\Gamma(Pu,v)|
\le C\sqrt\varepsilon\|u\|_{V_\varepsilon}\|v\|_{V_\Gamma} . \tag{9}
$$

This holds on the complex polydisk. Setting $v=1$ compares $L_\varepsilon(u)$ with $L_\Gamma(Pu)$. Taking $u=Ew$ in the same comparison and using $PE=\mathrm{Id}$ also compares $L_\varepsilon(Ew)$ with $L_\Gamma(w)$. The mean functionals have uniform norm. Using the common $C_\ast$ in their product gives (9) with the stabilized energies in place of $a$.

At the real reference, the graph path bound gives $\|Pu\|_{V_\Gamma}\le C(\|(Pu)'\|_{L^2(\Gamma)}+|L_\Gamma(Pu)|)$. The extension and (8) give $\|u\|_{V_\varepsilon}\le C(\|\nabla u\|_{L^2(d\nu)}+\|Pu\|_{V_\Gamma})$. Substitute the derivative bound from (8) and the mean comparison from (9), then absorb $C\sqrt\varepsilon\|u\|_{V_\varepsilon}$ for small $\varepsilon$. The result is $\|u\|_{V_\varepsilon}\le C(\|\nabla u\|_{L^2(d\nu)}+|L_\varepsilon(u)|)$, yielding uniform stabilized coercivity at the reference. By (6) the affine coefficient changes in the tube family have uniformly small relative size on a common small polydisk. Section 4 now gives the corresponding uniform complex coercivity for both loaded forms.

For a load $I$, the Euclidean solution has $\|u_\varepsilon\|_{V_\varepsilon}\le C\|I\|$ by the uniform port bound and coercivity. Testing against $Ev$ gives exactly the graph load. By (9), $Pu_\varepsilon$ solves the graph equation with a form-dual defect at most $C\sqrt\varepsilon(1+|s|)\|I\|$. Graph coercivity and (8) then imply

$$
\|R_\varepsilon(s,x)-R_\Gamma(s,x)\|\le C\sqrt\varepsilon(1+|s|),
\qquad
\|B_\varepsilon(x)-B_\Gamma(x)\|\le C\sqrt\varepsilon. \tag{10}
$$

For the second estimate apply the same test to the stabilized equations, then subtract the identical $\mathbf 1\mathbf 1^\top/C_\ast$ terms. This controls the DC regular part directly at the singular shift. The bounds concern the physical boundary pairings, including the normalized loads on the shrinking windows.

Integrate (10) against the heat contour (5), apply Cauchy in $s$ on fixed disks at the specified positive shifts, and apply Cauchy in $x$ on a smaller polydisk. On a fixed compact real parameter ball $K$ about $x_\ast$ the joint tuple satisfies

$$
\|Y_\varepsilon-Y_\Gamma\|_{C^1(K)}\le C_K\sqrt\varepsilon. \tag{11}
$$

The contour also gives uniform transfer for compact positive age intervals with any fixed number of time derivatives by inserting the corresponding power of $s$. Cauchy gives the analogous bounded-order transfer on compact positive shift intervals. The inverse bound at a schedule is a separate estimate. For example, as two heat ages merge their two rows coincide in the limiting data map of a fixed construction.

## 7. Inverting the full tuple on the fixed domain

Give the output the Euclidean product of Frobenius norms and the parameters their Euclidean norm. Let $J_\ast=DY_\Gamma(x_\ast)$ and $M=\|J_\ast^{-1}\|$. Choose a closed parameter ball $K$ of radius $r$ centered at $x_\ast$ in the positive chart, with $\|J_\ast^{-1}(DY_\Gamma-J_\ast)\|\le1/4$ there. By (11), for all sufficiently small $\varepsilon$ the corresponding bound with $DY_\varepsilon$ is $1/2$. For any target $Z$ with $\|Z-Y_\varepsilon(x_\ast)\|\le r/(4M)$, consider

$$
x\longmapsto x+J_\ast^{-1}(Z-Y_\varepsilon(x)).
$$

On $K$ the map is $1/2$-Lipschitz by the derivative estimate and convexity. It moves the center by at most $r/4$, so it maps $K$ into its interior and has a unique fixed point there. At that point $Y_\varepsilon(x)=Z$. The derivative is invertible throughout $K$ by the inverse series with inverse norm at most $2M$. The map and its local inverse are real analytic by the preceding holomorphy and the real-analytic inverse function theorem. The uniqueness of the fixed point makes these local inverses agree on the target ball.

Change only the $B$ coordinate of $Y_\varepsilon(x_\ast)$ by $\delta jj^\top/\|j\|^2$, whose Frobenius norm is $|\delta|$. The fixed-point argument applies for $|\delta|<r/(4M)$, the same interval for every sufficiently small positive radius. Its inverse path has tangent of norm at most $2M$ and the tangent is nonzero since its image under $DY_\varepsilon$ is the unit $B$ direction. The absolute ordinary dissipation derivative in the normalized parameter tangent is at least $\|j\|^2/(2M)$.

Since $R(s)$ is positive definite at each real $s>0$, its inverse is analytic near each $s_l$. The identity $R_1^{-1}-R_0^{-1}=R_1^{-1}(R_0-R_1)R_0^{-1}$ preserves vanishing through derivative order $k_l-1$. At DC let $P_0=I_p-\mathbf 1\mathbf 1^\top/p$. The port-temperature class modulo constants for balanced loads is represented by the compression $T=P_0 B P_0|_{\mathbf 1^\perp}$. Its inverse is the balanced admittance. For the reference and the point at parameter $\delta$, with difference $\delta jj^\top/\|j\|^2$ in $B$, multiply the identity for the inverses on the two sides by the balanced resistances to obtain

$$
\|T_1^{-1}-T_0^{-1}\|\ge \frac{|\delta|}{\|T_0\|\|T_1\|}.
$$

Here the norms are operator norms, and the denominator is bounded above uniformly by (10) on $K$.

For a balanced load $j$ the mean-zero DC solution satisfies $a(u_j,u_j)=j^\top B j$ by the weak equation. This is the ordinary dissipated power. Indeed the stationary flux $q_\ast=-\kappa\nabla u_j$ has zero divergence and weak normal trace $-\sum_i j_i g_i$. It minimizes $\int |q|^2/\kappa\,dx$ among square-integrable fluxes with those constraints. The difference of any feasible flux and $q_\ast$ has zero divergence and zero normal trace, so the cross term vanishes by weak Green's identity. The unit-mass equilibrium has density $1/C_\ast$ relative to $\rho\,dx$, with mobility $\kappa/C_\ast$. Its minimum inverse-mobility quadratic is $C_\ast j^\top B j$. These identities give the signed gaps in Theorem 1.1.

For clarity, differentiating the balanced weak equation at fixed $j$ and testing with $u_j$ gives $D(j^\top B j)[\dot\kappa]=-\int\dot\kappa|\nabla u_j|^2\,dx$. The balanced observation annihilates the constant from differentiating the mass gauge. At positive $s$, differentiating the loaded equation and using reciprocity gives for real currents $I,J$ and their solutions $u_I,u_J$

$$
I^\top\dot R(s)J=-\int\left(\dot\kappa\,\nabla u_I\cdot\nabla u_J+s\dot\rho\,u_Iu_J\right)dx .
$$

Any estimator using the matched data has worst-case expected absolute error on the pair at least half the dissipation gap. The triangle inequality holds under the common data law, including when the matched measurements are perturbed by the same signal-independent noise law.

## 8. Bounded coefficients and the data scope

Scaling $(\kappa,\rho)$ simultaneously by $a>0$ fixes the generator and multiplies $R,H,B$ by $a^{-1}$ at the same integrated current. This follows from the weak forms, which are both multiplied by $a$ with the load unchanged. Capacity is multiplied by $a$. To impose any specified common capacity $C_{\rm req}>0$ in Theorem 1.1, use $a=C_{\rm req}/C_\ast$ throughout. The tuple is rescaled by a fixed scalar and its Jacobian stays invertible.

For the bounded-coefficient variant take $a=A_\varepsilon$ in (6), giving uniform positive upper and lower bounds for $\kappa=c$ and $\rho=\tau c$. At each radius the pair shares capacity $A_\varepsilon C_\ast$. More generally if the physical current is also multiplied by $b>0$, the ordinary and equilibrium dissipation gaps relative to the original pair and $j$ are multiplied by $b^2/a$ and $b^2$. At fixed physical current $j$ in the bounded-coefficient variant, the ordinary gap is $|\delta|\|j\|^2/A_\varepsilon$ and the equilibrium gap is $C_\ast|\delta|\|j\|^2$. With physical current $A_\varepsilon j$, the temperatures for input label $j$ recover the original transfer convention. The ordinary gap is then $A_\varepsilon|\delta|\|j\|^2$ and the equilibrium gap is $A_\varepsilon^2 C_\ast|\delta|\|j\|^2$. The common capacity in this variant tends to zero. In fact the domain volume is $A_\varepsilon(\sum_e L_e+O(\varepsilon))$, so a radius-independent upper bound on $\rho$ forces vanishing capacity on these shrinking domains.

An interior accumulation of matching positive heat ages or matching positive shifts determines the entire respective positive curve by (1) and analyticity. It then determines $B$ by the Laplace transform and the constant-mode pole. Equivalently,

$$
B=\int_0^\infty \left(H(t)-\mathbf 1\mathbf 1^\top/C_\ast\right)dt.
$$

After removing constants, diagonal Tonelli is justified by the bound for $(1+\lambda)/\lambda$ on the positive spectral space. Polarization gives the matrix identity. In particular, even the scalar collocated heat waveform $j^\top H(t)j$ of one fixed balanced input determines $j^\top B j$ if known exactly on an open positive-time interval.

For a fixed pattern of age counts and shift multiplicities, choose one reference schedule and use its construction to fix the domain, windows, parameter family and reference $x_\ast$. The determinant of the tuple derivative at $x_\ast$ is real analytic on the connected chamber of ordered distinct positive ages and ordered distinct positive shifts with those multiplicities. For the heat rows this follows from local convergence of (5) at complex ages near positive real ages and Cauchy's estimates in $x$. For the frequency rows it follows from joint form holomorphy. This determinant is nonzero at the reference schedule, so its zero set is null and has empty interior. Almost every schedule in the chamber therefore has full rank on this fixed construction, with its own target radius. Literal duplicate rows would force singularity.

The construction chooses the geometry and windows. The rank and exact-alias problem on an externally preassigned Euclidean domain with prescribed windows remains open here. The question of conductivity recovery from one generic applied current and its entire spatially resolved boundary voltage also remains open within the scope of this work. The latter is the one-experiment question in Alberti, Poletti, Sanna and Santacesaria, §1.5. Its observable is a whole boundary function, whereas this theorem concerns finitely many matrices of window averages at a prescribed temporal schedule. [Alberti–Poletti–Sanna–Santacesaria, arXiv:2608.14324v2, §1.5](https://arxiv.org/pdf/2608.14324v2)

## 9. Provenance and literature scope

The graph calculation starts from the unit-loop lift and its heat multiplier in Theory #137, §§1–2. That construction varies one symmetric port direction and its lead extension there matches frequency data. Theory #142 adds mixed lead-tip aliases in that direction and supplies the short-lead contour comparison. The present proof obtains independent variation in every symmetric direction and transfers that rank to normalized Neumann loads on a Euclidean domain. The original proof and a separate independent mathematical audit established the result, including a high-precision check of the scalar derivative matrix. The manuscript incorporates the audit's explicit junctions, uniform stabilized estimates and calibration corrections. [Theory #137 at merge](https://github.com/the-omega-institute/trureturing-source-theories/blob/663154457f73b17f77fffbc6dac1b58be0711377/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md) · [Theory #142 at merge, §6](https://github.com/the-omega-institute/trureturing-source-theories/blob/6acc2ccd94604721196241162435f5501f5e7fa6/docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md#6-mixed-heat-and-resolvent-data-at-every-lead-tip)

- Dörfler and Bullo give the finite Kron Schur complement in §2.1 and Lemma 2.1. Post's Lemma 5.5 and Theorem 5.7 identify the Weyl function of the equilateral metric-graph problem with a discrete spectral change $1-\cos\sqrt z$ away from edge Dirichlet poles. Equations (2) and (3) derive the weighted lift and its observed heat multiplier directly. [Dörfler–Bullo, arXiv:1102.2950v1](https://arxiv.org/pdf/1102.2950v1) · [Post, arXiv:0712.1501v2](https://arxiv.org/pdf/0712.1501v2)
- Exner and Post's §5 and Theorem 5.2 establish spectral convergence to a Kirchhoff graph in the fast-decaying vertex-volume regime. Cherednichenko, Ershova and Kiselev's §1 and Theorems 1 and 3 treat norm-resolvent convergence for resonant vertex volumes of the same order as edge volumes, with vertex components in the effective space. The loaded boundary estimates (7)–(11) control the shrinking surface profiles and their parameter dependence for the smaller rooms used here. [Exner–Post, arXiv:math-ph/0312028v2](https://arxiv.org/pdf/math-ph/0312028v2) · [Cherednichenko–Ershova–Kiselev, Mathematics 12 (2024), 1161](https://doi.org/10.3390/math12081161)
- Feizmohammadi's (1.1), (1.5), (IP), Hypothesis 1.1 and Theorem 1.2 concern the lateral Dirichlet-to-Neumann map on a finite time interval for every admissible Dirichlet input. The theorem identifies the smooth spacetime coefficients when both families of conformal metrics are simple. For autonomous coefficients Feizmohammadi refers to Canuto and Kavian. Their published abstract concerns all admissible Dirichlet inputs and spatially resolved flux at a fixed output time or averaged in time on overlapping input and output regions. It asserts recovery of boundary spectral data, then coefficient identification under additional hypotheses. The comparison with that paper is based on the publisher's abstract and Feizmohammadi's discussion. [Feizmohammadi, arXiv:2203.13742v1](https://arxiv.org/pdf/2203.13742v1) · [Canuto–Kavian, SIAM J. Math. Anal. 32 (2001), 963–986](https://doi.org/10.1137/S003614109936525X)
- Alberti, Poletti, Sanna and Santacesaria's Theorem 2.6 gives almost-sure injectivity over an entire analytic model class of dimension $D$ from $2D+1$ independent scalar observations under its separation, nondegeneracy and sampling hypotheses. Section 1.5 asks about one generic current with the whole voltage and about extending a generic dichotomy to nonlinear parameter-to-operator maps. Here the parameter dimension is $(m+1)d$ with $md$ prescribed scalar coordinates. [Alberti–Poletti–Sanna–Santacesaria, arXiv:2608.14324v2](https://arxiv.org/pdf/2608.14324v2)
- Kian's equation (2.1) constructs one Dirichlet input from a dense sequence of spatial profiles with a boundary cutoff and separate time functions. Theorem 2.1 uses the spatially resolved conormal trace on $(0,\tau_2)\times\Gamma_{\rm out}$ with coefficient agreement and further structural hypotheses. Theorem 2.2 assumes a known fractional order $\alpha\ne1$ and additional regularity and boundary agreement. It uses both $\partial_\nu u$ and $\partial_\nu\operatorname{div}(a\nabla u)$ on the later time-window product. [Kian, arXiv:2007.08947v4](https://arxiv.org/pdf/2007.08947v4)
- Chen, Jiang, Liu, Lo and Tao's Theorem 2.9 uses the passive trace on $\partial\Omega\times\mathbb R_+$ for a whole-space evolution from an unknown initial state $f$. Their (2.15)–(2.16) and common prescribed profile hypothesis give recovery of $f/\mu$. The additional separated initial-state profile and interface assumptions give recovery of $f$ and of the diffusivity $\mu$ on $\operatorname{supp}(f)$. [Chen–Jiang–Liu–Lo–Tao, arXiv:2505.08473v8](https://arxiv.org/pdf/2505.08473v8)
- Avdonin, Mikhaylov and Nurtazina treat the leaf-peeling step for finite trees from reduced Titchmarsh–Weyl data or reduced time-dependent wave responses in §§1–4. Their introduction attributes the full tree uniqueness results with those data to Avdonin and Kurasov. The present graph is cyclic and the data are finite heat ages and Laplace jets. [Avdonin–Mikhaylov–Nurtazina, arXiv:2505.07466v1](https://arxiv.org/pdf/2505.07466v1) · [J. Math. Sci. 224 (2017)](https://doi.org/10.1007/s10958-017-3388-2)

The independent numerical check took $p=3$, $\tau=1$, $D_0=30$, $\lambda_\ast=1$, one age $0.60$ and one shift $0.37$ through order one. The nodes $0.996,0.998,1.002,1.004$ gave determinant approximately $3.95293609870509\times10^{-23}$ and smallest singular value approximately $4.11971700130497\times10^{-12}$ for the scalar derivative matrix in heat, first resolvent power, second resolvent power and reciprocal order. The example checks the scalar block used in the $24$-parameter graph. The exact existence of full rank follows from §3, and positive-radius equality follows from §§4–7.

## 追加锚（本行以下为增补区）
