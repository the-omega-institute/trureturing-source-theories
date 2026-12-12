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


## 10. Exact mixed observation aliases on a prescribed spherical annulus

**Theorem 10.1 (Full regular DC variation on a fixed spherical annulus).** For every $0<A<B$, fix $\Omega=\{X\in\mathbb R^3:A<|X|<B\}$. The two windows are the entire inner and outer spheres. On each, use the constant profile of surface integral one for both the conormal load and the temperature average. Fix any $\tau>0$ and any common total heat capacity $C_\ast>0$. Write $R(s)$ for the two-port response to $(-\nabla\cdot(k\nabla)+s\rho)u=0$ and $H(t)$ for the two-port heat impulse response at positive time with zero initial temperature. Put $e=(1,1)^\top$ and $B_{\rm reg}=\lim_{s\to0^+}(R(s)-ee^\top/(sC_\ast))$.

There exist a smooth positive radial base conductivity $k_0$ and two fixed interior radial intervals, independent of the observation schedule. For every finite list of distinct positive real shifts $s_l$ with integers $m_l\ge1$, and every finite list of distinct heat ages $t_b>0$, set $d=3(\sum_l m_l+\#\{t_b\})$. Either list may be empty, including when both are empty. There is a $(d+3)$-dimensional affine chart of smooth positive radial conductivities through $k_0$, with $\rho=\tau k$, total capacity exactly $C_\ast$, and perturbations compactly supported in the two intervals. In particular, $k$ and $\rho$ agree throughout fixed collars of both spheres. The chart maps by
$$
k\longmapsto \big((R^{(h)}(s_l))_{l,\ 0\le h<m_l},\ (H(t_b))_b,\ B_{\rm reg}\big)
$$
as a local real-analytic diffeomorphism at $k_0$. Hence every sufficiently small real symmetric $2\times2$ increment of $B_{\rm reg}$ is attained with every observed matrix equal to its base value, entry by entry. The matching extends to the indicated jets of $R^{-1}$.

For any prescribed $j=(J,-J)^\top$ with $J\ne0$, there is also a $(d+1)$-dimensional chart with the same properties and $D_j=j^\top B_{\rm reg}j$ in place of $B_{\rm reg}$. Any sufficiently small signed gap $\delta$ in ordinary DC dissipation is attainable. The corresponding gap in unit-mass equilibrium dissipation is $C_\ast\delta$. The neighborhoods of attainable increments can depend on the schedule.

**Proof.** Write $r=|X|$, $a=r^2k$ and $Cu=(u(A),u(B))^\top$. Rotations fix the windows and loads. Uniqueness for $s>0$ implies the loaded solution is radial. The radial subspace reduces the homogeneous heat operator, and the load annihilates its orthogonal complement. These claims also follow by replacing each test function against a radial solution by its spherical average. The radial forms and the integrated outward conormal conditions for $I=(I_1,I_2)^\top$ are
$$
\begin{aligned}
E(u,v)&=4\pi\int_A^B a u'\overline{v'}\,dr,
& M(u,v)&=4\pi\tau\int_A^B a u\bar v\,dr,\\
(au_I')'&=\tau s a u_I,
& -4\pi a(A)u_I'(A)&=I_1,\qquad 4\pi a(B)u_I'(B)=I_2.
\end{aligned}
$$
The weak load is $I^\top\overline{Cv}$ on $H^1(A,B)$. Compact embedding in the mass space gives a real mass-orthonormal eigenbasis $u_n$ with eigenvalues $\nu_n\ge0$. Put $v_n=Cu_n$. Boundedness of endpoint evaluation in the form norm, applied to the form-orthonormal basis $u_n/\sqrt{1+\nu_n}$, gives $\sum_n |v_n|^2/(1+\nu_n)<\infty$. Testing the loaded equation and the heat impulse against $u_n$ yields
$$
R(s)=\sum_n\frac{v_n v_n^\top}{s+\nu_n},\qquad H(t)=\sum_n e^{-\nu_n t}v_n v_n^\top.
$$
The heat series for the solution converges in the form norm before taking its trace at $t>0$. The constant mode is $1/\sqrt{C(a)}$, where $C(a)=4\pi\tau\int_A^B a\,dr$. In the calculation allowing capacity to vary, subtract $ee^\top/(sC(a))$ to define $B_{\rm reg}(a)$. The steady balanced equation gives $au_j'=-J/(4\pi)$ and
$$
D_j=E(u_j,u_j)=j^\top B_{\rm reg}j=\frac{J^2}{4\pi}\int_A^B\frac{dr}{a(r)} .
$$
The projected spectral expansion gives the middle equality, since $j^\top e=0$. With unit-mass equilibrium mobility $k/C_\ast$, the inverse-mobility energy at the same integrated current is multiplied by $C_\ast$.

*Base conductivity and response derivatives.* Let $L=B-A$, $p_1=1/L$ and $p_2=2/L$. Choose a smooth nondecreasing $p$ equal to $p_1$ on the left third and $p_2$ on the right third, strictly increasing in the middle third. For instance take $p=p_1+(p_2-p_1)\chi(3(r-A)/L-1)$ with $\chi(z)=\eta(z)/(\eta(z)+\eta(1-z))$, where $\eta(z)=e^{-1/z}$ for $z>0$ and zero otherwise. Set $b=c\exp(\int_A^r p)$ and $a_0=b^2$ with $c>0$ chosen by $C(a_0)=C_\ast$. Then $k_0=b^2/r^2$. Choose nonempty intervals $U_i$ with closures strictly inside the respective outer thirds. Use relative perturbations $a=a_0(1+\epsilon f)$ for real $f\in C_c^\infty(U_1\cup U_2)$.

Set $q=b''/b=p'+p^2$ and $y_I=bu_I$ at the base. Then $y_I''=(q+\tau s)y_I$. Differentiating the loaded form and using reciprocity gives $\dot R(s)=\int_A^B f F(s,r)\,dr$, where the bilinear kernel extends meromorphically in $s$ and satisfies
$$
 I^\top F(s,r)K=-4\pi\big[(y_I'-py_I)(y_K'-py_K)+\tau s\,y_Iy_K\big].
$$
On $U_i$ write $x=r-r_i$ with $r_i\in U_i$, and $\mu_i=\sqrt{p_i^2+\tau s}$. Write $y_I=\sum_{\sigma=\pm1}\alpha_{i,\sigma}^\top I\,e^{\sigma\mu_i x}$. The mixed multiplier is $(\mu_i-p_i)(-\mu_i-p_i)+\tau s=0$, so
$$
 F(s,x)=\sum_{\sigma=\pm1} F_{i,\sigma}(s)e^{\sigma 2\mu_i x},\qquad
 F_{i,\sigma}(s)=-4\pi\,2\mu_i(\mu_i-\sigma p_i)\alpha_{i,\sigma}\alpha_{i,\sigma}^\top. \tag{12}
$$

*Positive shifts and confluent jets.* At each $s>0$ the two loads identify the solution space by coercivity and its dimension two. Thus the matrices $T_i$ with rows $\alpha_{i,\pm}^\top$ are invertible and analytic near $s$. The first column of $X=T_2T_1^{-1}$ has two nonzero entries. To see this, propagate the positive exponential mode from $U_1$. Its $u=y/b$ and $u'$ start positive and stay positive by $(a_0u')'=\tau s a_0u$. With $v=u'/u$, $g(p)=\sqrt{p^2+\tau s}-p$ and $w=v-g(p)$, one has
$$
w'=-(2p+v+g(p))w-g'(p)p'.
$$
It starts at zero. Since $g'<0$ and $p'>0$ in the transition, the integrating factor gives $w>0$ beyond it. Hence $y'/y>\mu_2$ on $U_2$ and both right amplitudes are nonzero.

In a linear relation of kernels, pair the jet at $(l,h)$ with a real symmetric matrix under the trace pairing. The rates $\pm2\mu_i(s_l)$ are distinct on each interval and have magnitudes greater than $2p_i$. Differentiating (12) $h$ times gives polynomials of degree at most $h$ at these rates, with top coefficient $F_{i,\sigma}(s_l)(\sigma2\mu_i'(s_l))^h$. Here $\mu_i'=\tau/(2\mu_i)$ and the multipliers in (12) are nonzero. Assuming the other rates are $\pm2p_i$, independence of real exponential polynomials separates the rates. Indeed a relation extends to the real line, where division by the largest remaining exponential and the limit at $+\infty$ force its polynomial to vanish. For the greatest remaining order at a shift, the dual matrix $P$ satisfies $\operatorname{diag}(T_iPT_i^\top)=0$ for both $i$. If $T_1PT_1^\top$ has off-diagonal entry $c_0$, the right diagonal entries are $2c_0X_{k1}X_{k2}$ for $k=1,2$. The first column is nonzero entry by entry, and invertibility gives a nonzero entry in the second column. Hence $c_0=0$. Descend in $h$ at each shift to eliminate the entire positive-shift contribution.

*Analytic dependence and heat residues.* Fix $\pi/2<\vartheta<\pi$ and $r_0>0$. Let $\Gamma$ run inward at angle $-\vartheta$, along the arc of radius $r_0$ through the positive real axis, then outward at angle $+\vartheta$. Rotating the base form $E+sM$ by $e^{-i\arg(s)/2}$ gives real-part control of $E+|s|M$ by $\cos(\vartheta/2)$. Small complex relative coefficient variations in any finite-dimensional affine chart preserve this control and the bounded inverse by the inverse series in the perturbation. Endpoint traces are uniformly bounded in this norm on $\Gamma$ and on compact positive-shift neighborhoods in the sector, since $|s|$ is bounded away from zero. This proves joint holomorphy near the shifts and gives an analytic heat map via
$$
 H(t)=\frac{1}{2\pi i}\int_\Gamma e^{st}R(s)\,ds,\qquad
 G_t(r)=\frac{1}{2\pi i}\int_\Gamma e^{st}F(s,r)\,ds,\qquad
 \dot H(t)=\int_A^B f(r)G_t(r)\,dr.
$$
For the first integral apply $|s+\nu|\ge\cos(\vartheta/2)(|s|+\nu)$ and the weighted trace sum to invert the scalar fractions by residues. The uniform form bounds and the exponential decay justify differentiation and the spatial interchange by Cauchy–Schwarz. The shooting estimates below give pointwise convergence on the test intervals.

For $s=-\kappa^2/\tau$, let $Y_L,Y_R$ solve $Y''=(q-\kappa^2)Y$ with endpoint value one and Robin derivative $Y'=pY$ at $A,B$, respectively. Set $D(\kappa)=Y_L'(B)-p(B)Y_L(B)$. The Wronskian gives $Y_R'(A)-p(A)Y_R(A)=-D(\kappa)$. The Liouville solutions for the two unit loads are $Y_R/(4\pi b(A)D)$ and $Y_L/(4\pi b(B)D)$. The eigenvalues $\kappa_n^2=\tau\nu_n$ of the separated Robin problem are simple by endpoint uniqueness and selfadjointness. The loaded solutions have simple poles in $s$, with residue $bu_n(v_n^\top I)$ for $y_I$, obtained by projecting the loaded equation onto $u_n$.

For the left solution the Volterra formula is
$$
Y_L(r)=\cos(\kappa(r-A))+\frac{p(A)}{\kappa}\sin(\kappa(r-A))
 +\frac{1}{\kappa}\int_A^r\sin(\kappa(r-z))q(z)Y_L(z)\,dz .
$$
With $v=|\operatorname{Im}\kappa|$, Gronwall applied after multiplying by $e^{-v(r-A)}$ gives $Y_L=O(e^{v(r-A)})$. Substitution in the integral and differentiation give $Y_L=\cos(\kappa(r-A))+O(e^{v(r-A)}/|\kappa|)$ and $Y_L'=-\kappa\sin(\kappa(r-A))+O(e^{v(r-A)})$. The backward estimates for $Y_R$ follow from the reversed interval. In particular
$$
D(\kappa)=-\kappa\sin(\kappa L)+O(e^{vL}).
$$
On $|\kappa|=(m+\tfrac12)\pi/L$ for large $m$, $|\sin(\kappa L)|\ge c e^{vL}$ for a fixed $c>0$. For $vL\ge1$ use the hyperbolic sine bound. Otherwise $|\operatorname{Re}\kappa|L$ differs from $(m+\tfrac12)\pi$ by $O(1/m)$. The same lower bound holds on the large-$|s|$ rays of $\Gamma$, where $v$ grows proportionally to $|\kappa|$. On small fixed-radius circles about $m\pi/L$, the sine is bounded away from zero and $v$ is bounded. Rouché's theorem gives one root per circle for large positive integers $m$. The bound at real roots shows all large positive roots are included, and $\kappa_n L=m\pi+O(1/\kappa_n)$.

On $U_1$, the initial-value formula using $\cosh(\mu_1 x)$ and $\sinh(\mu_1 x)/\mu_1$ continues $F(s,x)$ to entire $x$, including at $\mu_1=0$. The shooting bounds on the rays and the large circles give polynomial bounds for local initial values and their spatial derivatives. Consequently $F(s,x)$ there is bounded on compact complex $x$ sets $K$ by $C_K(1+|s|)^C e^{C_K\sqrt{|s|}}$. This gives entire continuation in $x$ for $G_t$. Close the contour by left arcs at radii $((m+\tfrac12)\pi/L)^2/\tau$. The exponential $e^{st}$ makes their integrals vanish locally uniformly in $x$ at every $t>0$, giving a residue sum that includes the pole at zero.

At a sufficiently high pole put $\beta_n=\sqrt{\kappa_n^2-p_1^2}>0$ and take the local branch $\mu_1(-\nu_n)=i\beta_n$. For the double and simple Laurent coefficients $D_{n,\sigma},C_{n,\sigma}$ of $F_{1,\sigma}$, the residue of $e^{st}F$ is
$$
 e^{-\nu_n t}\sum_{\sigma=\pm1}e^{\sigma2i\beta_n x}
 \big[C_{n,\sigma}+(t+\sigma2\mu_1'(-\nu_n)x)D_{n,\sigma}\big]. \tag{13}
$$
Both double coefficients are nonzero scalar multiples of $v_n v_n^\top$. Indeed each is $-4\pi\,2i\beta_n(i\beta_n-\sigma p_1)c_{n,\sigma}^2v_n v_n^\top$, where $c_{n,\sigma}$ is the corresponding amplitude of $bu_n$. The two amplitudes are conjugate and nonzero for a real nonzero solution with $\beta_n>0$. On the fixed small $\kappa$ circles the shooting formulas give $y_I=O(1/\kappa_n)$ and $y_I'=O(1)$. Thus (12) gives $F_{1,\sigma}=O(1)$ there. The images in the $s$ plane have length and distance to the enclosed pole comparable to $\kappa_n$. Laurent coefficient integrals bound $C_{n,\sigma}=O(\kappa_n)$ and $D_{n,\sigma}=O(\kappa_n^2)$. The high residues therefore sum absolutely locally uniformly in complex $x$ and are $O(1+|x|)$ for real $x$. The finitely many low residues are exponential polynomials with real, imaginary or zero rates. At $\mu_1=0$ the entire initial-value formula and its first $s$ derivative for the double pole give a polynomial.

In a pointwise kernel relation on $U_1$ containing a finite sum of real exponential polynomials and heat kernels paired with symmetric $N_b$, analytic continuation gives the identity on the whole real line. Divide successively by the fastest real exponentials as $x$ tends to the appropriate infinity to eliminate the nonzero real rates, using the polynomial growth of the oscillatory terms. Take the Fourier transform of the remaining tempered identity. At $+2\beta_n$ the point-mass derivative comes solely from the $x$ coefficient of (13). Indeed $\mathcal F[x e^{i\omega x}]=2\pi i\,\delta'(\xi-\omega)$ with kernel $e^{-i\xi x}$, and a smooth test supported near the isolated frequency, zero there with derivative nonzero, isolates that coefficient. The absolute polynomially weighted convergence permits taking the transform term by term. Distinct high frequencies are disjoint from the finitely many low frequencies. Since $\mu_1'(-\nu_n)$ and the scalar in $D_{n,+}$ are nonzero, we get
$$
 \sum_b e^{-\nu_n t_b} v_n^\top N_b v_n=0 \qquad\text{for all sufficiently large }n. \tag{14}
$$

Put $R_n=Y_L(B,\kappa_n)$ so that $v_n=Z_n(1/b(A),R_n/b(B))^\top$ for a nonzero normalization $Z_n$. The real Volterra estimate gives $R_n=(-1)^m+O(1/\kappa_n)$ with both parities recurring. For $Y=Y_L(\cdot,\kappa_n)$,
$$
 [Y'^2+(\kappa_n^2-q)Y^2]'=-q'Y^2.
$$
Insert the uniform cosine approximation and integrate the oscillatory part of $q'\cos^2(\kappa_n(r-A))$ by parts. This gives $\int_A^B q'Y^2\,dr=(q(B)-q(A))/2+O(1/\kappa_n)$. The Robin conditions and $q=p_i^2$ at the endpoints give
$$
 R_n^2=1-\frac{p_2^2-p_1^2}{2\kappa_n^2}+O(\kappa_n^{-3}).
$$
In (14) divide by $Z_n^2$ times the exponential at the earliest remaining age. The corresponding quadratic $\alpha+2\beta R_n+\gamma R_n^2$ is exponentially small in $\nu_n$ because the later-age quadratic factors stay bounded. When only one age remains it is zero. The two parity limits give $\beta=0$ and $\alpha+\gamma=0$. Multiplication by $\kappa_n^2$ and the nonzero second-order correction give $\gamma=0$ and therefore $\alpha=0$. The three coefficients are $N_{11}/b(A)^2$, $N_{12}/(b(A)b(B))$ and $N_{22}/b(B)^2$, respectively. Induction by age eliminates all heat dual matrices.

*The full regular DC derivative.* For varying coefficients let $L_a(u)=M(u,1)$. The form obtained by adding $L_a(u)L_a(\bar v)/C(a)$ to $E$ is coercive at the real base by the weighted Poincaré inequality. Its sum with $sM$ has a holomorphic inverse for small complex chart changes and small $s$. For the right-hand side $I^\top\overline{Cv}-(e^\top I)L_a(\bar v)/C(a)$, testing with $1$ shows the solution has zero mass mean. Adding $(e^\top I)/(sC(a))$ gives the original loaded solution for $s\ne0$. Hence $B_{\rm reg}$ is analytic in the chart and its derivative is the finite Laurent coefficient of $\dot R(s)$ at zero. Extracting that coefficient by a small circle about zero commutes with integrating the smooth kernel on the test intervals.

On $U_i$ put $b_i=b(r_i)$ and $e_1=(1,0)^\top$. The pole of $y_I$ is $b(r)(e^\top I)/(sC_\ast)$, so $\alpha_{i,+}=b_ie/(sC_\ast)+O(1)$ and $\alpha_{i,-}=w_i+O(s)$. Integrate the radial equation from $A$ to $r_i$ and take its finite term to obtain
$$
 b_i u_I'(r_i)=
 \frac{-I_1/(4\pi)+(\tau/C_\ast)(e^\top I)\int_A^{r_i}a_0}{b_i}+O(s).
$$
Equate this with $(\mu_i-p_i)\alpha_{i,+}^\top I+(-\mu_i-p_i)\alpha_{i,-}^\top I$ and use $\mu_i-p_i=\tau s/(2p_i)+O(s^2)$. Then
$$
 w_i=\frac{e_1+\theta_i e}{8\pi p_i b_i},\qquad
 \theta_i=\frac{4\pi\tau}{C_\ast}\left(\frac{b_i^2}{2p_i}-\int_A^{r_i}a_0\right).
$$
Between $r_1$ and $r_2$, the derivative of $b^2/(2p)-\int_A^r a_0$ equals $-b^2p'/(2p^2)$. Thus $\theta_1>\theta_2$.

Equation (12) has $2\mu_i(\mu_i-p_i)=\tau s+O(s^2)$. The residue of $F_{i,+}$ is $A_i=-4\pi\tau b_i^2 ee^\top/C_\ast^2$. The finite coefficient of (12) on $U_i$ is
$$
 e^{2p_i x}\big[Q_i+(\tau/p_i)x A_i\big]-16\pi p_i^2 e^{-2p_i x}w_iw_i^\top, \tag{15}
$$
where $Q_i$ is a constant symmetric matrix. The term linear in $x$ is the product of the simple pole and the first $s$ derivative of the spatial exponential. The negative mode is regular at zero. The capacity derivative has kernel $4\pi\tau b^2=4\pi\tau b_i^2 e^{2p_ix}$.

Take any real dual relation among all the observation derivatives, $\dot B_{\rm reg}$ and $\dot C$. Smooth bumps give pointwise identities on both $U_i$. The heat argument eliminates its age terms using (15) and (12) as the real exponential polynomials on $U_1$. The confluent-jet argument then eliminates the shift terms. Pair (15) with the remaining symmetric DC matrix $N$. The coefficient of $x e^{2p_i x}$ forces $e^\top Ne=0$. The two negative-rate coefficients give $(e_1+\theta_i e)^\top N(e_1+\theta_i e)=0$. Subtracting and using $\theta_1\ne\theta_2$ gives $e_1^\top Ne=0$ and then $e_1^\top Ne_1=0$. As $e,e_1$ span $\mathbb R^2$, $N=0$. The remaining capacity coefficient vanishes since its kernel is positive.

*Exact matching.* The augmented derivative is onto by finite-dimensional duality. Choose preimages $f_z$ of a basis of the $d+3$ data coordinates with capacity coordinate zero. In $a=a_0(1+\sum_z x_z f_z)$, capacity is exactly $C_\ast$ since it is affine and each $f_z$ has zero capacity derivative. Small parameters give smooth positive coefficients. The perturbation support stays compactly inside $U_1\cup U_2$. The real-analytic inverse function theorem gives local exact matching at every sufficiently small symmetric target increment of $B_{\rm reg}$. Projecting the augmented derivative onto observations, capacity and $j^\top B_{\rm reg}j$ likewise gives preimages for the smaller chart, since $N\mapsto j^\top Nj$ is surjective. For instance, in the full chart the increment $\delta jj^\top/\|j\|^4$ gives the signed dissipation gap $\delta$. Positivity of $R(s)$ for $s>0$ follows from the positive loaded form and independence of the two endpoint evaluations. The identity $R_1^{-1}-R_0^{-1}=R_1^{-1}(R_0-R_1)R_0^{-1}$ preserves the order of vanishing of the measured jets.

The construction also allows constant conductivity within each collar. Interpolate $\log b$ to $\log(c_A r)$ near $A$ and $\log(c_B r)$ near $B$ for positive $c_A,c_B$, outside the test intervals and the transition, then rescale $b$ to fix capacity. The transfer and the difference of the two $\theta_i$ use only the region between the test intervals. At the endpoints $p(A)=1/A$, $p(B)=1/B$ and $q(A)=q(B)=0$. The energy identity for $Y$ then gives $R_n^2=1+(A^{-2}-B^{-2})/\kappa_n^2+O(\kappa_n^{-3})$, again with a nonzero second-order term. The heat-rank proof and the inverse argument apply to this fixture as well.

## 11. Observation scope and provenance of the annulus result

Theorem 10.1 supplies the fixed-domain and fixed-window instance posed in §8 for every spherical annulus with the specified profiles. Those profiles act on degree zero alone. A full-boundary Calderón map permits arbitrary spatial input patterns. The generic-current question cited in §8 concerns one generic current and its entire boundary voltage. Even the full spatial voltage for either constant input in Theorem 10.1 is constant on each sphere. The annulus result concerns finite positive heat ages and positive-shift jets. A balanced DC voltage difference directly gives $D_j$, and an exact balanced heat waveform on an open positive-time interval gives $D_j$ by analyticity and the integral in §8. [Alberti–Poletti–Sanna–Santacesaria, arXiv:2608.14324v2, §1.5](https://arxiv.org/pdf/2608.14324v2)

The 1 December 2026 annulus proof established exact matching with a prescribed balanced dissipation gap. An independent audit verified the high radial residue analysis and derived the full regular DC rank in (15). The original SymPy replay checked the Liouville kernels, transfer congruence, confluent leading coefficients, heat residues and endpoint-energy identity. A separate exact calculation checked the zero-shift multiplier, the finite flux determining $w_i$ and the determinant $2(\theta_2-\theta_1)$ of the three DC pairings. The contour bounds, spectral asymptotics and functional independence are proved in §10.

## 追加锚（本行以下为增补区）

## 12. One physical current and finite angular aliases on the same annulus

This supplement addresses the one-current and stability questions in Alberti–Poletti–Sanna–Santacesaria (APSS), [arXiv:2608.14324v2, §1.5](https://arxiv.org/html/2608.14324v2#S1.SS5), in the classes stated below. It appends to Theory `d340c9075fd104beb6d5715450a3c86f501b9bb0`; earlier statements retain their original scope. Theorem 10.1 is a manuscript dependency, not a kernel-verified premise. The original proofs, three separate audits, primary-source excerpts and exact lineage are in the [evidence manifest](../../../replay/single-current-calderon-12-15/manifest.json). The incidence criterion is credited to Harrach; no priority guarantee is made.

Throughout, $H=L^2_0(\partial\Omega,dS;\mathbb R)$ uses physical surface measure. The actual conductivity NtD operator $N_\sigma:H\to H$ sends a compatible current $f$ to the whole boundary voltage of $\operatorname{div}(\sigma\nabla u)=0$, $\sigma\partial_\nu u=f$, with $\int_{\partial\Omega}u\,dS=0$. There is one global compatibility condition and one global additive gauge, also when the boundary is disconnected. APSS §3.1, equation (10), uses this observable. Its Theorem 3.2 instead samples at least $2d+1$ independent scalar current/test pairs; those are a different experiment.

**Theorem 12.1 (Uniform radial identification by one current).** Fix $0<A<B$ and the physical annulus $\Omega=\{x\in\mathbb R^3:A<|x|<B\}$. Both boundary spheres are accessible. There is an explicit Borel set $E\subset H$ such that every nondegenerate Borel Gaussian probability $\gamma$ on $H$ satisfies $\gamma(E)=1$, and every $f\in E$ separates every pair of positive radial Lipschitz conductivities on this annulus:

$$
N_{k_1}f=N_{k_2}f\quad\Longleftrightarrow\quad N_{k_1}=N_{k_2}\quad\Longleftrightarrow\quad k_1=k_2.
$$

Proof. Choose real spherical harmonics $Y_{\ell m}$ orthonormal in $d\omega$. The physical boundary basis is $Y_{\ell m}/A$ on the inner sphere and $Y_{\ell m}/B$ on the outer sphere. For $\ell\ge1$, a coefficient vector $(a,b)$ produces $v(r)Y_{\ell m}$, with

$$
(r^2kv')'-\ell(\ell+1)kv=0,\qquad -k(A)v'(A)=a/A,\qquad k(B)v'(B)=b/B.
$$

The coercive radial form $\int_A^B k[r^2v'w'+\ell(\ell+1)vw]$ gives a symmetric positive matrix $T_\ell(k):(a,b)\mapsto(Av(A),Bv(B))$, independent of $m$. In degree zero, compatibility and the voltage gauge both select the line through $q=(B,-A)/\sqrt{A^2+B^2}$. Thus, by harmonic completeness and boundedness,

$$
N_k=t_0(k)\oplus\bigoplus_{\ell\ge1}(T_\ell(k)\otimes I_{2\ell+1}).
$$

Write the current as $c_0q$ in degree zero and a $2\times(2\ell+1)$ coefficient matrix $F_\ell$ in degree $\ell$. Its observed voltage gives $u_0=t_0c_0$ and $U_\ell=T_\ell F_\ell$. Define $E$ by $c_0\ne0$ and $\operatorname{rank}F_\ell=2$ for every $\ell\ge1$. Then

$$
t_0=u_0/c_0,\qquad T_\ell=U_\ell F_\ell^\top(F_\ell F_\ell^\top)^{-1}.
$$

Every finite surjective coordinate projection of a nondegenerate Gaussian has a density. The scalar zero condition and each $2\times2$ determinant zero condition are null; a countable union over degrees is null. No independence between physical harmonic coordinates is required. This fixes $E$ before any conductivity is chosen. Equality of all recovered blocks gives full NtD equality, which extends from dense $L^2_0$ currents to $H^{-1/2}_0\to H^{1/2}/\mathbb R$. Inverting on these Sobolev spaces gives full DtN equality. Caro–Rogers, [arXiv:1411.8001v2, Theorem 1, p.2](https://arxiv.org/pdf/1411.8001v2), then identifies the positive Lipschitz conductivities on this bounded Lipschitz domain in dimension three. No collar assumption is needed. This is exact identification; the inverses of $F_\ell$ need not have uniform bounds. An explicit smooth admissible current has $c_0=1$, entries $(F_\ell)_{11}=(F_\ell)_{22}=2^{-\ell^2}$ and all other entries zero.

**Theorem 12.2 (Exact finite-angular aliases on that annulus).** For each integer $L\ge0$, arbitrarily small neighborhoods of the smooth base chart supplied by Theorem 10.1 contain a smooth embedded family of dimension at least three of distinct positive radial conductivities with the same fixed collars, $\rho=\tau k$, total capacity $C_\ast$, and identical restrictions $N_k|_{H_{\le L}}$. Here $H_{\le L}$ consists of all compatible currents of harmonic degrees at most $L$ and has dimension $2(L+1)^2-1$. Every such current, even with its whole boundary voltage, fails to distinguish this family. An open three-dimensional analytic slice is already an analytic model with this failure.

Proof, using Theorem 10.1. Choose one auxiliary shift $s_\ast>0$ with derivatives through order $L$ and no heat ages. The chart dimension is $D=3L+6$, and $\Xi=(R(s_\ast),\ldots,R^{(L)}(s_\ast),B_{\rm reg})$ is a local analytic diffeomorphism. On a smaller chart, $G=(B_{\rm reg},T_1,\ldots,T_L)$ is analytic and has at most $M=3L+3$ coordinates. At a point of maximal derivative rank $r$, that rank is locally constant. The constant-rank theorem gives a fiber of dimension $D-r\ge3$. This point need not be the base $k_0$. The chart and its collars/capacity are unchanged. With $D_R=\operatorname{diag}(A,B)$ and $P_q=qq^\top$, the physical degree-zero map on $\mathbb Rq$ is

$$
T_0x=4\pi P_qD_RB_{\rm reg}D_Rx,\qquad x\in\mathbb Rq.
$$

Indeed the integrated sphere currents are $\sqrt{4\pi}D_Rx$, their sum is zero, and subtracting the common constant voltage is precisely $P_q$. Hence fixed $G$ fixes all blocks through degree $L$; radial symmetry prevents higher output degrees. Distinct fiber points have different auxiliary jet tuples by injectivity of $\Xi$, and different full static maps by Theorem 12.1. The ambiguity is a finite-angular limitation on the same physical domain. This statement does not assert aliases for a full-support Gaussian current. Provenance: scout §§2–4 and its audit §§2–4; the only project existence input is the jet-only part of Theorem 10.1.

## 13. Nonradial infinite rank and the credited incidence criterion

**Theorem 13.1 (Matching boundary traces; smooth collar-free extension).** Let $\Omega\subset\mathbb R^n$ be bounded, connected, with $C^\infty$ boundary, $n\ge3$, and use the full boundary. Distinct real scalar uniformly positive conductivities have infinite-rank physical NtD difference in each of these separately justified classes:

- $\sigma,\tau\in W^{2,\infty}(\Omega)$, with $W^{2,\infty}$ extensions to a neighborhood of $\overline\Omega$, and matching boundary values and outward normal derivatives. Positive $C^2(\overline\Omega)$ conductivities agreeing on a full boundary collar are included.
- $\sigma,\tau\in C^\infty(\overline\Omega)$, with no boundary agreement assumed.

The same conclusion holds on the compatible Sobolev current space with the global constant voltage quotient. The second assertion uses an additional boundary-symbol argument and is not a removal of trace conditions at $W^{2,\infty}$ regularity.

Proof. Write $D_\sigma:H^{1/2}/\mathbb R\to H^{-1/2}_0$ for the conductivity DtN isomorphism and $\mathcal N_\sigma=D_\sigma^{-1}$. The identity $\mathcal N_\sigma-\mathcal N_\tau=\mathcal N_\sigma(D_\tau-D_\sigma)\mathcal N_\tau$ preserves rank. If the physical $L^2_0$ restriction has finite-dimensional image, the identical span of its mean-zero $H^{1/2}$ representatives is closed in $H^{1/2}$. Density of $L^2_0$ in $H^{-1/2}_0$ extends that range bound to the Sobolev map. This proves finite-rank equivalence, without treating the compact physical NtD as invertible on $L^2_0$. Real complexification preserves finite rank.

Put $a_\sigma=\sqrt\sigma$ and $q_\sigma=\Delta a_\sigma/a_\sigma\in L^\infty$. Conductivity conjugation makes the zero-energy Schrödinger Dirichlet problem invertible, and its exact flux identity is

$$
D_\sigma=M_{a_\sigma}L_{q_\sigma}M_{a_\sigma}-M_{a_\sigma\partial_\nu a_\sigma}.
$$

Here $L_q$ is Schrödinger DtN on the full trace spaces; the multipliers are used there before passing to conductivity quotients. Matching the two traces cancels the flux term and makes the outside multipliers the same isomorphisms.

Suppose $L_{q_1}-L_{q_2}$ has finite rank $r$. For a real unit $c$, choose real orthonormal $\alpha,\beta\perp c$, put $z=\alpha+i\beta$, and use the bilinear dot product. For any finite real lists $S_i,T_j$ choose

$$
\zeta_i=Rz+iS_ic+\frac{S_i^2}{4R}\bar z,\qquad
\eta_j=-Rz+iT_jc-\frac{T_j^2}{4R}\bar z.
$$

These vectors are exactly null, tend to infinity, and their sums tend to $i(S_i+T_j)c$. Salo, *Calderón problem* (Spring 2008), Theorem 3.9, printed p.25/PDF p.29, gives CGO solutions for **every** sufficiently large null vector, with $L^2$ remainder $O(R^{-1})$ for bounded potentials. Apply it with phase $-i\zeta$ in that source's convention $e^{i\xi\cdot x}$. Both finite lists therefore admit simultaneous solutions $u_i=e^{\zeta_i\cdot x}(1+r_i)$ and $v_j=e^{\eta_j\cdot x}(1+s_j)$ for $q_1,q_2$. Their product exponentials are uniformly bounded on $\Omega$.

Alessandrini's complex bilinear identity gives matrices $[\int_\Omega Q u_iv_j]$ of rank at most $r$, where $Q=q_1-q_2$. The remainder error is bounded by a constant times $\|Q\|_\infty[|\Omega|^{1/2}(\|r_i\|_2+\|s_j\|_2)+\|r_i\|_2\|s_j\|_2]$, hence tends to zero. Closedness of the vanishing $(r+1)$-minors gives

$$
\operatorname{rank}[F_c(S_i+T_j)]\le r,\qquad F_c(t)=\int_\Omega Q(x)e^{itc\cdot x}\,dx.
$$

Thus the translates of $F_c$ span at most $r$ dimensions: independent translates could be separated by point evaluations to make an invertible larger matrix. But $F_c\in C_0(\mathbb R)$ by Fubini and Riemann–Lebesgue. A nonzero $C_0$ function has bounded translates separated in sup norm by a fixed positive amount, contradicting compactness of bounded sets in a finite-dimensional space. Therefore $F_c=0$ for every $c$, and Fourier injectivity gives $Q=0$. Equal boundary values of the square roots and Dirichlet uniqueness then imply $\sigma=\tau$. This proves the first assertion by contraposition and also the bounded-potential finite-rank intermediate assertion just used.

For the second assertion, finite rank of $P=D_\sigma-D_\tau$ makes it smoothing. Indeed its range is spanned by smooth images of smooth data (density and finite dimension); with a smooth range basis and smooth dual test functions, its coefficient distributions are images under $P^t$ and hence smooth. Its complete boundary symbol vanishes. The principal symbol $(\sigma-\tau)|\xi|_h$ first gives equal boundary values. The Schrödinger DtN difference for smooth potentials has order $-1$; the flux identity then makes the order-zero symbol of $P$ equal to $-\tfrac12(\partial_\nu\sigma-\partial_\nu\tau)$. This vanishes too. Equivalently use the boundary-jet recovery modulo smoothing in Salo 2019, §5, Theorem 5.1 and following symbol facts, or [arXiv:2312.08123v1, §4.1, Theorem 4.3](https://arxiv.org/abs/2312.08123v1). The first assertion's interior argument now applies. Equal boundary jets have not been replaced by a common collar. Provenance: paired-CGO author proof §§1–2; rank audit §§1–5 establishes matching-trace $W^{2,\infty}$; its §7 independently supplies this smooth collar-free proof. The author's separate compactness supplement is preserved as lineage, not substituted for the audited proof.

**Proposition 13.2 (Harrach incidence criterion and model-uniform consequence).** Harrach, *Identifying piecewise polynomial conductivities with a single boundary measurement*, [arXiv:2612.09272v1, Lemma 1](https://arxiv.org/pdf/2612.09272v1), proves: if $Z\subset\mathbb R^m$ is compact, $A:Z\to\mathcal L(H)$ is operator-norm Hölder with exponent $\alpha>0$, and $\operatorname{rank}A(z)>m/\alpha$ everywhere, then $\{f:\min_Z\|A(z)f\|>0\}$ is open dense and has measure one for every nondegenerate Gaussian on separable real $H$.

Consequently, for each fixed conductivity model $\mathcal M$ with countably many $C^1$ operator charts of dimension at most $d$, if every distinct secant has rank at least $2d+1$, there is a Borel set $E_{\mathcal M}\subset H$ with measure one for every nondegenerate Gaussian such that each $f\in E_{\mathcal M}$ separates all members of $\mathcal M$ by $N_\sigma f$. Theorem 13.1 supplies this for all models lying in either stated rank class. This includes the APSS Definition 2.2 analytic models by countable analytic stratification of their subanalytic parameter sets and the operator-norm analytic extensions of their bilinear measurements.

Proof of the consequence. Exhaust off-diagonal chart pairs by compact subsets in at most $2d$ coordinates. On compact chart neighborhoods $C^1$ implies Lipschitz, so apply Harrach with $\alpha=1$, then intersect the countably many good sets. The bad event on a compact parameter set is closed by compactness of its witnesses, giving the claimed Borel set independent of the Gaussian law. In the Gaussian proof, condition on a covariance-eigenbasis tail; a finite head maps surjectively onto $2d+1$ chosen output coordinates locally. The zero incidence manifold has dimension at most $N-1$, so its projection is Lebesgue-null in the $N$ head coordinates. This is the uniform-pair step; pointwise separation and an uncountable union would not suffice. The Gaussian may have arbitrary mean. This is a finite-dimensional **parameter** assumption; a Gaussian supported on a fixed finite-dimensional current subspace requires its own uniform restricted-secant-rank hypothesis.

## 14. Fixed-collar inverse Lipschitz stability and probability quantiles

**Theorem 14.1 (One-current compact inverse Lipschitz bound).** Let $\Omega$ be as in Theorem 13.1. Let $O\subset\mathbb R^d$ be open and $p\mapsto\sigma_p\in C^2(O;C^2(\overline\Omega))$ be positive, injective, with injective differential at every parameter. All coefficients agree with one fixed smooth positive coefficient on one fixed collar of the entire boundary. There is a Borel good set $E\subset H$, conull for every nondegenerate Gaussian, such that $F_f(p)=N_{\sigma_p}f$ is injective and an immersion on $O$ for every $f\in E$. For every compact $K\subset O$ and every such $f$, some $c(f,K)>0$ satisfies

$$
\|(N_{\sigma_p}-N_{\sigma_q})f\|_H\ge c(f,K)|p-q|\qquad(p,q\in K).
$$

For each fixed nondegenerate Gaussian $\gamma$, model, $K$, and $0<\xi<1$, there is a deterministic $c_\xi>0$ for which this bound holds simultaneously for all pairs in $K$ with probability at least $1-\xi$. This is qualitative quantile existence, with no formula for its confidence dependence.

Proof. For a nonzero allowed tangent $h$, set $a=\sqrt\sigma$, $b=h/(2a)$ and $r=a^{-1}(\Delta-q)b$, $q=\Delta a/a$. The collar makes $b$ and its boundary flux zero there. If $r=0$, conductivity-conjugated Dirichlet uniqueness gives $b=0$, a contradiction. The derivative of Schrödinger DtN has bilinear form $\int ruv$ for two solutions at the same background $q$. The paired-CGO matrix argument in Theorem 13.1, now with $Q=r$, proves infinite rank. Boundary conjugation and

$$
D\mathcal N_\sigma[h]=-\mathcal N_\sigma(DD_\sigma[h])\mathcal N_\sigma
$$

on $H^{-1/2}_0\to H^{1/2}/\mathbb R$, followed by density and mean-zero trace realization, preserve this rank. The physical operator map is analytic in the positive $L^\infty$ cone (APSS Proposition 5.1), so $(p,v)\mapsto DN_{\sigma_p}[v]$ is $C^1$. The injective parameter differential makes every unit tangent nonzero. Apply the credited incidence criterion on the $(2d-1)$-dimensional tangent manifold $O\times S^{d-1}$ using rank at least $2d$, and separately on the $2d$-dimensional off-diagonal secants using rank at least $2d+1$. Countable compact exhaustions give one good set before $K$ is chosen.

For a fixed good $f$, compactness gives $m_f=\min_{K\times S^{d-1}}\|DF_f(p)v\|>0$. A compact neighborhood of $K$ in $O$ and uniform continuity of $DF_f$ control short segments, giving a near-pair ratio at least $m_f/2$. On pairs a fixed distance from the diagonal, compactness and injectivity give another positive minimum. This also works for nonconvex $K$: only sufficiently short segments need lie in the neighborhood. This is the standard compact inverse argument of Bourgeois, Theorem 2.1, and Alberti–Arroyo–Santacesaria, Theorem 2.2, cited below.

For $K$ containing two points, define $c(f)$ as the infimum of the displayed ratios over distinct pairs. A countable dense subset of the off-diagonal pair space gives the same infimum of continuous functions of $f$, so $c$ is Borel and is positive almost surely. The events $c(f)\ge1/m$ increase to full probability. Choose $m$ with probability at least $1-\xi$ and put $c_\xi=1/m$. Empty or singleton $K$ is vacuous. A conductivity $L^\infty$ inverse estimate follows with the additional finite model Lipschitz factor $L_K$ from $\|\sigma_p-\sigma_q\|_\infty\le L_K|p-q|$. No sample-independent positive constant is asserted almost surely: a nondegenerate Gaussian has positive mass arbitrarily near the zero current. Provenance: authored stability §§1–3; stability audit §§1–6. The smooth collar-free rank result alone does not widen this stability theorem to varying collars.

## 15. Exact source lineage, closest precedents and limits

The annulus dependency is this volume's Theorem 10.1, original pinned lines 284–292 and proof through §10, with observation scope in §11. Its full blob SHA-256 is `a420150bc6a2a0fa9e4682904e16eda61e9ba8a49d1f141e08a53e0fb8460cc1` at the immutable common Theory revision above, identical to the scout/audit citation at `6d31b66ebf679de0fd73befed7cbe80d45ced0eb`. [Original Theory PR #181 delivery](https://github.com/the-omega-institute/trureturing-source-theories/blob/ef895b2484440458427dd7413ebbd164464b3925/docs/develop/theory/SCALAR_EUCLIDEAN_NEUMANN_FINITE_DATA_ALIAS.md#10-exact-mixed-observation-aliases-on-a-prescribed-spherical-annulus) and [Requests #1146](https://github.com/the-omega-institute/trureturing-requests/issues/1146) identify its earlier source and formalization target. Theorem 12.2 reuses that result; it does not rebrand its proof. Finite Moore–Penrose algebra also has the project antecedent `FiniteMoorePenroseInverse.comp_moorePenroseInverse_comp` in `D5/S3/Observer/Hilbert/FiniteMoorePenroseInverse.lean` at main revision `89de652f6dc2fc182f4bcfdb8fae42124f14f89a`; this is an algebraic antecedent, not a formalization of the PDE results here.

The original sibling scout proof has SHA-256 `ae1a4316b695b546f151c5998dcee58b73441b3ff818622af2d7dbe56d9d08a8`; its audit retains A/B/C with a material attribution correction. The paired-CGO proof has SHA-256 `8490303c0d9c75bec13392c9e20b72722151c1a50da7374e75c92a59be1163e5`; its separate rank audit approves it and independently proves the matching-trace regularity and smooth collar-free extension. The stability proof has SHA-256 `ca7ec35e02ab76345d72103dee9b6e93d89f171bacc32a4253ae63ff9c212c6c`; its separate audit approves the precise fixed-collar theorem and quantile. Original filenames, exact section/line locators, audit hashes and source retrieval references are preserved in the evidence manifest. Preparation adds no new independent-review seat.

The inspected closest precedents have the following distinct roles:

- **Harrach, arXiv:2612.09272v1**, Lemma 1 is the incidence criterion; Lemma 3 already proves both secant and linearized infinite rank for positive piecewise polynomial conductivities, and Theorem 1/Corollary 1 give one common generic current for that entire class. That paper permits local Neumann access in dimension at least two and allows unknown finite polyhedral subdivisions and degrees. Those results are prior work, not contributions of this supplement. Its accessible-sign/localized-potential argument is not substituted for the present smooth arbitrary-sign CGO proof.
- **Caro–Rogers, arXiv:1411.8001v2**, Theorem 1, p.2 supplies radial full-data uniqueness. **Daudé–Macià–Meroño–Nicoleau, arXiv:2510.22585v2**, Theorems 1–2 and (1.6) give radial Born-moment recovery/local uniqueness on a ball for $W^{2,p}$, $p>n/2$. Their high moments imply an infinite-rank distinction in that ball class; this is an implication of those theorems, not a quoted annulus one-current statement. **Harrach–Pohjola–Salo, arXiv:1709.08756v3**, Theorem 1.1 and §4, and **Harrach–Ullrich, arXiv:1812.05300**, Lemma 3.1, Theorem A.1/Corollary A.2 and §4.3, are accessible-sign and finite-codimension localized-potential antecedents. The former concerns nonresonant Helmholtz NtD with an ordered contrast on a region reaching the measured boundary; it is not an arbitrary-sign conductivity theorem. The latter supplies the conductivity monotonicity/local-boundary ingredients.
- **Salo 2008**, [Lemma 3.5, pp.18–19, and Theorem 3.9, p.25](https://users.jyu.fi/~salomi/lecturenotes/calderon_lectures.pdf), supplies the flux transform and all-null-vector bounded-potential CGO. The interior framework is Sylvester–Uhlmann, *Ann. Math.* 125 (1987), 153–169, DOI [10.2307/1971291](https://doi.org/10.2307/1971291). The smooth boundary-symbol input was inspected in [Salo 2019, §5, Theorem 5.1, PDF pp.23–24](https://users.jyu.fi/~salomi/lecturenotes/MA_IP_lectures_v3.pdf) and Salo arXiv:2312.08123v1, Theorem 4.3; its classical antecedents include Kohn–Vogelius and Sylvester–Uhlmann (1988). No uninspected original-paper proof is asserted to have been replayed.
- **Alexandrov–Rozenblum, arXiv:0805.2693**, harmonic finite-rank rigidity; **Rozenblum, arXiv:0904.0171, §6.2, Theorem 6.4**, and **Rozenblum–Vasilevski, arXiv:1605.06681, Theorem 6.3/Remark 6.4**, give related constant-coefficient Helmholtz Toeplitz rigidity with compactly supported symbols. These are substantial finite-matrix precedents, with different solution spaces from two variable-potential DtN maps. The translation-space theory also has Anselone–Korevaar (1964), DOI [10.1090/S0002-9939-1964-0169048-7](https://doi.org/10.1090/S0002-9939-1964-0169048-7); the elementary $C_0$ argument above suffices.
- **Bourgeois (2013)**, Theorem 2.1, DOI [10.1016/j.crma.2013.04.004](https://doi.org/10.1016/j.crma.2013.04.004), and **Alberti–Arroyo–Santacesaria, arXiv:2009.00574v2**, Theorems 2.2/2.5, supply abstract compact inverse stability (Bourgeois's theorem uses a convex compact parameter set; the manifold result and the near/far proof here accommodate general compact subsets). **Cârstea, arXiv:2605.06354v1**, Theorem 3.1, Remark 3.2 and Theorem 4.3, supplies analytic finite-dimensional Hölder/finite-scalar antecedents, without the present sampled immersion conclusion. **Hanke, arXiv:2402.04651v2**, Theorems 4.2 and 5.1–5.2, already proves Lipschitz stability for planar polygons of known positive inclusion conductivity using two currents satisfying Seo’s condition, and for insulating polygons using one nontrivial current. Thus no first single-current stability claim is made. **Boullé–Halikias–Otto–Townsend, arXiv:2607.15832v2**, Theorem 1, is the fixed-system dictionary zero-one antecedent cited by APSS, not the general nonlinear extension.

These are mathematical manuscript results with separate prose audits and auxiliary algebra evidence. There is no Lean/kernel verification, frozen coverage or official acceptance claim. The bounded source searches establish no priority guarantee. The present results concern exact whole-boundary voltage and the specified Gaussian current design. They do not settle arbitrary rough nonradial coefficients, dimension two for the CGO route, partial boundary recovery by this route, inverse scattering, a general nonlinear zero-one dichotomy, finite-bandwidth generic recovery, effective stability constants, noise/minimax risk, or reconstruction algorithms. Theorem 14.1 retains its fixed-collar spatial/parameter regularity and compact-model hypotheses.

## 追加锚（本行以下为增补区）

## 16. Smooth collar-free tangent rank and one-current stability

This separately audited supplement extends the fixed-collar conclusion of Theorem 14.1 under the precise smooth-up-to-the-boundary hypotheses below. Sections 12–15 and all earlier source bytes are preserved. Its [author input and independent audit receipt](../../../replay/single-current-calderon-12-15/smooth-stability-manifest.json) are distinct from the three audits recorded in §15.

**Theorem 16.1 (Smooth collar-free tangent rank and compact one-current stability).** Let $\Omega\subset\mathbb R^n$ be bounded, connected and $C^\infty$, with $n\ge3$ and access to its entire boundary $\Gamma$. For every strictly positive real $\sigma\in C^\infty(\overline\Omega)$ and every nonzero real $h\in C^\infty(\overline\Omega)$, the actual directional derivative $DN_\sigma[h]$ has infinite rank on $H=L^2_0(\Gamma,dS;\mathbb R)$, with one total-zero-current condition and one global boundary-mean voltage gauge.

Let $O\subset\mathbb R^d$ be open and $p\mapsto\sigma_p$ be a strictly positive injective immersion in $C^2(O;C^2(\overline\Omega))$. Assume explicitly that both $\sigma_p$ and $D\sigma_p[v]$ belong to $C^\infty(\overline\Omega)$ for every $p\in O$ and $v\in\mathbb R^d$. No common boundary values, jets or collar are required. There is one Borel set $E\subset H$, conull for every nondegenerate Borel Gaussian on $H$ (arbitrary mean), such that every $f\in E$ makes $p\mapsto N_{\sigma_p}f$ injective and immersive on all of $O$. For every compact $K\subset O$ and every such $f$, there is $c(f,K)>0$ with

$$
\|(N_{\sigma_p}-N_{\sigma_q})f\|_H\ge c(f,K)|p-q|\qquad(p,q\in K).
$$

For each fixed model, $K$, nondegenerate Gaussian law $\gamma$ and $0<\xi<1$, a deterministic $c_\xi>0$ gives this simultaneous all-pair bound with probability at least $1-\xi$. The good set is chosen before $K$. These are qualitative design quantiles. No smoothness of second parameter tangents in space or uniform bounds on all spatial $C^\infty$ seminorms are assumed; a $C^2$ map into $C^\infty(\overline\Omega)$ is a sufficient stronger hypothesis. Smooth values alone do not imply the separate tangent-smoothness hypothesis.

Proof. Write $X=H^{1/2}(\Gamma)/\mathbb R$ and $Y=H^{-1/2}_0(\Gamma)$. The conductivity maps $D_\sigma:X\to Y$ and $\mathcal N_\sigma:Y\to X$ are inverse isomorphisms. If $P=DD_\sigma[h]$, inverse differentiation gives $D\mathcal N_\sigma[h]=-\mathcal N_\sigma P\mathcal N_\sigma$, so their Sobolev ranks agree. Finite rank of the physical restriction $DN_\sigma[h]:H\to H$ implies finite Sobolev rank: its range is spanned by finitely many mean-zero $H^{1/2}$ representatives, a span closed in $H^{1/2}$; density of $L^2_0$ in $Y$ and continuity into $X$ put the full range in this span. Conversely restriction and the injective output inclusion preserve finite rank. The full-trace $P:H^{1/2}\to H^{-1/2}$ kills constants and has total-mean-zero range; passage through the conductivity quotient changes no rank. Liouville multipliers below act on full trace spaces, where they are invertible; they need not preserve ordinary mean-zero functions.

Suppose this rank is finite. Put $a=\sqrt\sigma$, $b=h/(2a)$, $q=\Delta a/a$ and $r=a^{-1}(\Delta-q)b$. Conductivity conjugation makes the actual Dirichlet realization $L_D=-\Delta+q$ invertible, since $(-\Delta+q)(aw)=-a^{-1}\operatorname{div}(a^2\nabla w)$. The exact flux formula and its full derivative along the positive smooth path $\sigma+th$ are

$$
\begin{aligned}
D_\sigma&=M_a\Lambda_qM_a-M_{a\partial_\nu a},\\
P&=M_b\Lambda_qM_a+M_a\Lambda_qM_b+M_a A M_a-M_{b\partial_\nu a+a\partial_\nu b},\qquad A=D\Lambda_q[r].
\end{aligned}
$$

The order-one principal symbol of $P$ is $2ab|\eta|_g=h|\eta|_g$. Indeed $\Lambda_q$ has principal symbol $|\eta|_g$, its potential derivative has order at most $-1$, and the last term is order zero. Equivalently differentiate the classical boundary symbol $(\sigma+th)|\eta|_g$. These are the smooth boundary-calculus inputs inspected in Salo 2019 §5 and arXiv:2312.08123v1 Theorem 4.3, with the classical Kohn–Vogelius/Sylvester–Uhlmann antecedents specified in §15. For $J=(I-\Delta_\Gamma)^{-1/4}$, $JPJ$ is a finite-rank classical order-zero operator on $L^2(\Gamma)$ with principal symbol $h|_\Gamma$. A compact order-zero operator has zero principal symbol: localized oscillatory weakly null packets would otherwise have images bounded away from zero in norm. Hence $h|_\Gamma=b|_\Gamma=0$.

For completeness the potential derivative is compact on $L^2(\Gamma)$ without an endpoint trace assumption. Elliptic regularity gives $R_D=L_D^{-1}:L^2(\Omega)\to H^2(\Omega)\cap H^1_0(\Omega)$ bounded. For the Poisson operator $K_q$, Green's identity gives $K_q^*=-\partial_\nu R_D$. Its range is bounded in $H^{1/2}(\Gamma)$, compactly embedded in $L^2(\Gamma)$; by adjunction $K_q:L^2(\Gamma)\to L^2(\Omega)$ is compact as well. Differentiating the fixed-boundary solution gives $L_D\dot u=-ru$, $\dot u|_\Gamma=0$, and therefore

$$
A=-\partial_\nu R_D M_rK_q=K_q^*M_rK_q.
$$

Thus $A$ is compact. The real adjoint identity has complex-bilinear version $\langle A\phi,\psi\rangle=\int_\Omega r u_\phi u_\psi$. No sign condition on $q$ or $r$ is needed; invertibility is at the actual conductivity-derived background.

Since $b|_\Gamma=0$, the full derivative now reduces exactly to $P=M_aAM_a-M_{a\partial_\nu b}$, with $a\partial_\nu b=\tfrac12\partial_\nu h$ on $\Gamma$. Both terms extend boundedly to $L^2(\Gamma)$. This extension of $P$ remains finite rank: its finite-dimensional Sobolev range is spanned by smooth images of smooth data, by density and finite-dimensional closure; approximate an $L^2$ datum by smooth data and close the same span in $L^2$. It follows that $M_{a\partial_\nu b}$ is compact. A continuous nonzero multiplier on the positive-dimensional nonatomic boundary is not compact (use orthonormal functions supported where its modulus is bounded below). Thus $\partial_\nu b=0$ and $A$ has finite rank, say $k$. No normal derivative or flux term has been discarded before it is shown to vanish.

Here is the paired-CGO contradiction in this derivative setting. For a real unit vector $c$, choose orthonormal real $\alpha,\beta\perp c$, put $z=\alpha+i\beta$, and for arbitrary finite real lists $S_i,T_j$ take

$$
\zeta_i=Rz+iS_ic+\frac{S_i^2}{4R}\bar z,\qquad \eta_j=-Rz+iT_jc-\frac{T_j^2}{4R}\bar z.
$$

Their bilinear squares vanish exactly and their norms tend to infinity. Salo 2008 Theorem 3.9 (printed p.25/PDF p.29) supplies solutions at every sufficiently large null phase, hence simultaneous solutions $u_i=e^{\zeta_i\cdot x}(1+u_i^{\rm rem})$, $v_j=e^{\eta_j\cdot x}(1+v_j^{\rm rem})$ at this same background $q$, with $L^2$ remainders $O(R^{-1})$. Their summed exponentials are bounded and converge uniformly on $\Omega$ to $e^{i(S_i+T_j)c\cdot x}$. The derivative identity factors $[\int r u_i v_j]$ through the complexified rank-$k$ range. Cauchy–Schwarz controls remainder products and $L^2\to L^1$ controls the linear errors. Passing to the limit preserves vanishing $(k+1)$-minors, so every matrix $[F_c(S_i+T_j)]$ has rank at most $k$, where $F_c(t)=\int_\Omega r(x)e^{itc\cdot x}\,dx$. Independent $k+1$ translates could be separated by $k+1$ point evaluations to make an invertible matrix; thus their span is finite dimensional. Extending $r$ by zero gives an $L^1$ function and $F_c\in C_0(\mathbb R)$. Any nonzero $C_0$ function has translates at widely separated shifts with equal bounded sup norm and pairwise distances bounded below (evaluate at a fixed nonzero value and use decay). This contradicts compactness of bounded sets in a finite-dimensional span. Hence $F_c=0$ for every $c$ and Fourier injectivity gives $r=0$. Finally $b$ solves the homogeneous actual Dirichlet problem with zero trace. Equivalently test the conductivity equation for $b/a$ to get $\int\sigma|\nabla(b/a)|^2=0$. Thus $b=h=0$, a contradiction. This proves the infinite tangent rank.

All distinct smooth secants have infinite rank by Theorem 13.1's separately audited smooth collar-free assertion. The variational Neumann inverse is analytic on the positive $L^\infty$ cone (APSS Proposition 5.1). Consequently the stated $C^2(O;C^2)$ regularity makes $p\mapsto N_{\sigma_p}$ $C^2$ in operator norm and its unit-tangent map $C^1$. Nonzero parameter tangents are nonzero smooth directions. Apply Harrach [arXiv:2612.09272v1, Lemma 1](https://arxiv.org/pdf/2612.09272v1), as in Proposition 13.2, on countably many compact coordinate patches: off-diagonal pairs have dimension $2d$ and rank at least $2d+1$; unit tangents have dimension $2d-1$ and rank at least $2d$. Intersect the resulting Borel good sets. This gives one set conull for every nondegenerate Gaussian, separating all secants and tangents before any $K$ is chosen. Arbitrary means are allowed in that criterion. This is not an uncountable union of pointwise null exceptions.

Fix such an $f$ and nonempty compact $K$, and set $F(p)=N_{\sigma_p}f$. Then $m=\min_{K\times S^{d-1}}\|DF(p)v\|>0$. Choose a compact closed neighborhood of $K$ inside $O$. Uniform continuity of $DF$ there makes the first-order error along sufficiently short segments at most $m|p-q|/2$. Thus close pairs have quotient at least $m/2$; far pairs have a positive minimum by compactness and injectivity. Short segments lie in the neighborhood, so $K$ need not be convex or connected. This proves the compact inverse Lipschitz inequality, the standard Bourgeois/AAS compact stability step credited in §15. For $K$ with at least two points, its optimal lower modulus is the infimum of continuous functions of $f$ over a countable dense subset of the off-diagonal pair space. It is Borel and positive almost surely. Choose $m_0$ with $\gamma\{c(f,K)\ge1/m_0\}\ge1-\xi$ and set $c_\xi=1/m_0$. Empty/singleton $K$ and zero-dimensional models are vacuous. Conductivity $L^\infty$ loss has the additional finite model Lipschitz factor described in Theorem 14.1. This completes the proof.

Provenance and scope. The original 51-line supplement has SHA-256 `7d887ca8edc4269648ad8a35a31a8432e270bb656ecf2f1e678d643f72fb6220`; its separate independent review recommends **APPROVE**, explicitly for values and first parameter tangents in $C^\infty(\overline\Omega)$ with $C^2(O;C^2)$ parameter regularity. The exact audit, structured verdict, input/source manifests, primary retrieval checks and auxiliary symbolic verification are preserved in the linked receipt. The publication expands the audited full flux derivative and Poisson factorization; it does not claim a new independent review or formal acceptance.

Harrach's arXiv:2612.09272v1 Lemma 3 already proves both secant and tangent infinite rank for positive piecewise polynomial conductivities; Theorem 1/Corollary 1 give one common current, with local access in dimension at least two. Together with the existing compact inverse principle, those inputs already transfer stability to applicable compact smooth immersed polynomial models. The present arbitrary-smooth-direction, full-boundary $n\ge3$ CGO input has a different scope and does not supersede that prior. Bourgeois (2013) Theorem 2.1 and Alberti–Arroyo–Santacesaria arXiv:2009.00574v2 Theorem 2.2 supply the compact inverse principle; Hanke arXiv:2402.04651v2 already has one-current insulating-polygon stability and two-current finite-positive-contrast stability. No first-one-current-stability claim is made. This result addresses APSS arXiv:2608.14324v2 §1.5 only for the specified immersed smooth models and exact whole-boundary voltage, with qualitative current-design quantiles. It asserts no lower-regularity collar-free result, dimension-two or partial-boundary extension, finite bandwidth/current-support dimension, effective confidence rate, reconstruction algorithm, noisy minimax performance, priority, Lean verification or frozen coverage. The earlier finite-data aliases and fixed-input statistical experiment retain their original quantifiers.

## 追加锚（本行以下为增补区）

## 17. One finite-band current and a common finite voltage recorder

This continuation uses the actual full-boundary NtD operator and the two physical rank regimes proved in §§13–16. It concerns a **fixed compact parameter family**, with the spatial cutoff selected after that family. The earlier finite-data aliases retain their quantifiers.

**Theorem 17.1 (Model-dependent finite-band one-current design).** Let $\Omega\subset\mathbb R^n$ be bounded, connected and $C^\infty$, $n\ge3$, with access to its entire boundary $\Gamma$. Let $O\subset\mathbb R^d$ be open, $d\ge1$, and $K\subset O$ nonempty and compact. Let $p\mapsto\sigma_p$ be a strictly positive injective immersion in $C^2(O;C^2(\overline\Omega))$. Assume either:

- all $\sigma_p$ agree with one fixed smooth positive coefficient on one fixed collar of the entire boundary, as in Theorem 14.1; or
- both $\sigma_p$ and every first parameter tangent $D\sigma_p[v]$ belong to $C^\infty(\overline\Omega)$, as in Theorem 16.1, without common boundary jets or collars.

The second regime does not assume spatial smoothness of second parameter tangents or uniform bounds on all spatial seminorms. Arbitrary collar-free spatial $C^2$ coefficients are outside this statement. Put $H=L^2_0(\Gamma,dS;\mathbb R)$, with one total-zero-current constraint and one global mean-zero voltage gauge, and $N(p)=N_{\sigma_p}$. Let $H_L$ be nested finite-dimensional spaces of smooth boundary functions with dense union in $H$, and $P_L$ their orthogonal projections. Set $r=2d+1$.

There is a deterministic finite $L_0$, depending on the model, $K$ and the exhaustion, such that for every fixed $L\ge L_0$ almost every joint design $(f,g_1,\ldots,g_r)\in H_L^{r+1}$ makes

$$
T_{f,G}(p)=\big(\langle g_i,N(p)f\rangle_H\big)_{i=1}^r
          =G P_L N(p)f
$$

injective on $K$, with injective parameter differential at each $p\in K$, and some $b(f,G)>0$ satisfying

$$
\|T_{f,G}(p)-T_{f,G}(q)\|_2\ge b(f,G)|p-q|,\qquad
\|DT_{f,G}(p)[v]\|_2\ge b(f,G)|v|
$$

for all $p,q\in K$ and $v\in\mathbb R^d$. Here $G:H_L\to\mathbb R^r$ has rows $g_i$. These are $r$ actual scalar linear functionals of the **same whole physical voltage from one applied current** $f$. The voltage need not itself lie in $H_L$. The good joint designs are open, dense and conull for finite-dimensional Lebesgue measure, hence conull under every joint absolutely continuous design law. The whole projected voltage $p\mapsto P_LN(p)f$ has the same properties for almost every $f$, with its own lower constant.

For literal finite spatial bandwidth take $H_L$ to be the full-boundary Laplace–Beltrami spectral exhaustion, removing only the one global constant. If $\Gamma$ is disconnected, retain the other componentwise-constant zero modes allowed by total mean zero. General smooth finite spans give finite-dimensional profiles; spectral spans give band-limited $f$ and $g_i$.

Proof. APSS [arXiv:2608.14324v2, Proposition 5.1](https://arxiv.org/html/2608.14324v2#S5.Thmtheorem1) gives analytic coefficient dependence of the physical NtD into the compact operators on $H$. Thus $N$ is $C^2$ in operator norm, with compact first derivatives. Define the parameter-normalized secant/tangent set

$$
\mathcal C=\overline{\{(N(p)-N(q))/|p-q|:p,q\in K,\ p\ne q\}}
 \ \cup\ \{DN(p)[v]:p\in K,\ |v|=1\}.
$$

This set is norm compact. A convergent subsequence of parameter pairs either has distinct limiting endpoints, or its normalized difference tends, by the fundamental theorem of calculus on short segments in $O$, to $DN(p)[v]$ for a limiting unit direction. The tangent set is compact too. Every element is an actual normalized secant or a tangent; §§13–14 and 16 give infinite rank in the respective regimes. Infinite rank is not being asserted to be closed under norm limits.

For every finite integer $k$, compactness and singular-value continuity give

$$
\kappa_k=\min_{A\in\mathcal C}s_k(A)>0.
$$

Since each $A$ is compact and $P_L\to I$ strongly,
$\|A-P_LAP_L\|\to0$. This convergence is uniform over the compact set $\mathcal C$: the compression maps are contractions, so a finite operator-norm net reduces it to finitely many compact operators. Consequently, for every sufficiently large $L$,

$$
\min_{A\in\mathcal C}s_k(B_A)\ge\kappa_k/2>0,
\qquad B_A=P_LA|_{H_L}.
$$

This is a simultaneous finite **input and output** rank witness. We choose $k=r+1=2d+2$ to support the quantitative theorem below; rank $r$ already suffices for qualitative genericity. The compact-set and compression devices have explicit antecedents in APSS Lemma 5.2, Proposition 5.3 and the proof of Theorem 3.4.

We also need the covering bound
$\mathcal N(\mathcal C,\|\cdot\|,\delta)\le M\delta^{-\nu}$ for $0<\delta\le1$, where $\nu=2d$ and centers lie in $\mathcal C$. Choose $\rho>0$ with the closed $\rho$-neighborhood of $K$ compact in $O$. Near secants and tangents are exactly the image of the compact set

$$
\{(p,v,t):p\in K,\ v\in S^{d-1},\ 0\le t\le\rho/4,\ p-tv\in K\}
$$

under $(p,v,t)\mapsto\int_0^1DN(p-utv)[v]\,du$. Bounded $DN,D^2N$ on that neighborhood make this map uniformly locally Lipschitz. Its parameter covering exponent is $d+(d-1)+1=2d$; for $d=1$ the sphere has two points. Far secants, $|p-q|\ge\rho/4$, are a locally Lipschitz image of a compact subset of $K^2$, with the same exponent. Representatives of occupied parameter cells give centers in the true operator set. This proves the covering bound for arbitrary compact $K$, without convexity, analyticity or a manifold assumption on $K$.

Define the continuous joint-design modulus

$$
b(f,G)=\min_{A\in\mathcal C}\|GB_Af\|_2.
$$

Theorem 18.1 proves $b>0$ almost surely for one Gaussian joint law having an everywhere positive density, hence outside a Lebesgue-null set. Continuity makes $\{b>0\}$ open, and conullness makes it dense. Every absolutely continuous joint law therefore has the same qualitative conclusion; positive marginal densities alone would not suffice for a singular joint law. Normalized secants and tangents give the displayed bounds. Finally $b\le\|G\|_{\mathrm{op}}\min_A\|B_Af\|$, so Fubini gives the whole-projected-voltage assertion for almost every $f$. A singleton $K$ retains the tangent assertion; empty $K$ or a zero-dimensional parameter model has only the corresponding vacuous assertions. No numerical $L_0$ or conditioning estimate follows from infinite rank alone.

## 18. Linear Gaussian confidence tail without a logarithmic loss

**Theorem 18.1 (Quantitative common-current confidence).** Use Theorem 17.1's compact operator family, covering constant $M$, $\nu=2d$, $r=\nu+1$, and a fixed adequate band $H_L$ of dimension $m$. Write

$$
k=r+1,\quad s=\min_{A\in\mathcal C}s_k(B_A)>0,\quad
f=Qx,\quad x\sim N(0,I_m),
$$

where $Q$ is a fixed positive-definite covariance square root on $H_L$. Let $G$ have independent $N(0,1)$ matrix entries, independently of $x$, in an $H$-orthonormal basis of $H_L$. Thus its $r$ rows are independent standard Gaussian physical test functions, all applied to the single response to $f$. Set

$$
\begin{aligned}
q_-&=s_{\min}(Q)>0,&\beta&=\max(1,\|Q\|_{\mathrm{op}}),&D&=(r+1)m,\\
v_r&=\frac1{2^{r/2}\Gamma(r/2+1)},&
\mu_{k,r}&=2^{-r/2}\frac{\Gamma((k-r)/2)}{\Gamma(k/2)},&
C_*&=v_r(sq_-)^{-r}\mu_{k,r},\\
S_\nu&=\sum_{j=1}^{\infty}4^{j\nu}e^{-4^{j-2}},&&
C_{\rm lin}&=M\beta^\nu C_*\big[2^r+2^{D/2}S_\nu\big].
\end{aligned}
$$

Then, for $0<\varepsilon\le1/2$,

$$
\mathbb P\{b(f,G)\le\varepsilon\}\le C_{\rm lin}\varepsilon.
$$

In particular, for any prescribed failure probability $0<\xi<1$, the deterministic choice

$$
c_\xi=\min\{1/2,\ \xi/\max(1,C_{\rm lin})\}
$$

gives, with probability at least $1-\xi$, simultaneously for all $p,q\in K$ and $v\in\mathbb R^d$,

$$
|p-q|\le c_\xi^{-1}\|T_{f,G}(p)-T_{f,G}(q)\|_2,\qquad
\|DT_{f,G}(p)[v]\|_2\ge c_\xi|v|.
$$

For conductivity $L^\infty$ loss multiply the inverse constant by the finite model factor $L_K$ satisfying $\|\sigma_p-\sigma_q\|_\infty\le L_K|p-q|$. All constants are fixed before sampling. They depend on the compact model, band, exhaustion and Gaussian covariance; their functional dependence on $\xi$ is explicit, while numerical values require separate geometry and spectral estimates.

Proof. The first $k$ singular values of $B_AQ$ are at least $sq_-$, so $\|B_AQx\|$ stochastically dominates $sq_-\chi_k$. Direct integration of the chi density gives
$\mathbb E\chi_k^{-r}=\mu_{k,r}<\infty$ because $k>r$. For deterministic nonzero $u$, $Gu$ has law $\|u\|Z_r$. Integrating the maximum Gaussian density over the radius-$t$ ball gives $\mathbb P\{\|Gu\|\le t\}\le v_rt^r\|u\|^{-r}$. Conditioning on the **one common** $x$ therefore proves, uniformly in $A$,

$$
\mathbb P(E_A(t))\le C_*t^r,\qquad E_A(t)=\{\|GB_AQx\|\le t\}.
$$

The extra rank $k=r+1$ is essential to this inverse-moment argument: at $k=r$ that moment diverges. No independence between operators or parameter pairs is used.

Stack $z=(x,\operatorname{vec}G)\sim N(0,I_D)$ and put $W=\|z\|$. The exact Gaussian density identity

$$
e^{W^2/4}\,d\gamma_{I_D}(z)=2^{D/2}\,d\gamma_{2I_D}(z)
$$

doubles the covariance of both independent factors. Their bilinear product is multiplied by two in law. Hence the joint weighted small-ball estimate is

$$
\mathbb E\big[e^{W^2/4}{\bf1}_{E_A(t)}\big]
 \le2^{D/2}C_*(t/2)^r.
$$

Partition into $S_0=\{W\le1\}$ and $S_j=\{2^{j-1}<W\le2^j\}$, $j\ge1$. On $S_j$, including $j=0$,

$$
\|G(B_A-B_{A'})Qx\|
 \le\tfrac12\|Q\|_{\mathrm{op}}W^2\|A-A'\|
 \le\beta4^j\|A-A'\|.
$$

Choose, before sampling, a deterministic net of mesh $\delta_j=\varepsilon/(\beta4^j)$ in $\mathcal C$, of size at most $M\beta^\nu4^{j\nu}\varepsilon^{-\nu}$. A minimizer with value at most $\varepsilon$ has a net representative of value at most $2\varepsilon$. On $S_0$ the ordinary small-ball bound and union bound give $M\beta^\nu C_*2^r\varepsilon^{r-\nu}$. On $S_j$, $j\ge1$, the weighted estimate gives for each net center

$$
\mathbb P(E_A(2\varepsilon)\cap S_j)
 \le e^{-4^{j-2}}\mathbb E[e^{W^2/4}{\bf1}_{E_A(2\varepsilon)}]
 \le e^{-4^{j-2}}2^{D/2}C_*\varepsilon^r.
$$

Summing the deterministic nets and shells proves the stated constant, since $r-\nu=1$. The series converges: its successive-term ratio is $4^\nu e^{-3\cdot4^{j-2}}\to0$. Once that ratio is at most $1/2$ at $j=J$, the tail from $J$ is at most twice its first term. Thus the displayed constant is evaluable from the fixed model constants without any hidden $\varepsilon$ dependence. The shell and small-ball event are dependent; their joint bound comes from the density identity, not a product of marginal probabilities. The tilt is an integration device and does not change the physical sampling law. Letting $\varepsilon\downarrow0$ proves the almost-sure positivity used in Theorem 17.1. Substitution of $c_\xi$ proves the confidence claim.

**Corollary 18.2 (Optional whole-band powers).** For any integer $k>\nu$, choose an adequate finite $L$ with $s_k=\min_A s_k(B_A)>0$, and retain the complete projected voltage from the same one current $f=Qx$. Put

$$
a_L(f)=\min_{A\in\mathcal C}\|B_Af\|,\qquad
D_k=\frac{(s_kq_-)^{-k}}{2^{k/2}\Gamma(k/2+1)}.
$$

Then

$$
\begin{aligned}
\mathbb P\{a_L(f)\le\varepsilon\}&\le C_{{\rm whole},k}\varepsilon^{k-\nu},\\
C_{{\rm whole},k}&=M\beta^\nu D_k\left[2^k+
2^{(m+k)/2}\sum_{j=1}^\infty2^{j\nu}e^{-4^{j-2}}\right],
\qquad 0<\varepsilon\le1/2.
\end{aligned}
$$

Indeed chi domination gives $\mathbb P\{\|B_AQx\|\le t\}\le D_kt^k$. Tilting only $x$ gives weighted bound $2^{m/2}D_k(t/\sqrt2)^k$. On its dyadic norm shells the Lipschitz constant is at most $\beta2^j$; nets of mesh $\varepsilon/(\beta2^j)$ give the displayed sum exactly as above. Thus any fixed desired power $a>0$ follows by choosing an integer $k\ge\nu+a$, with $L$ and constants allowed to depend on $k$. This does not give arbitrary powers for the fixed $r=2d+1$ scalar recorder, whose established bound is linear. Nor does one fixed finite band have arbitrarily large rank. The full physical voltage dominates its projection and inherits any such fixed-band lower bound.

## 19. Attribution, scope and audit provenance for §§17–18

Bastian Harrach, *Identifying piecewise polynomial conductivities with a single boundary measurement*, [arXiv:2612.09272v1](https://arxiv.org/pdf/2612.09272v1), **Lemma 1** supplies the Hölder operator-family rank-versus-dimension mechanism, with the Sauer–Yorke–Casdagli antecedents it cites. **Lemma 3** already proves both secant and directional-derivative infinite rank for its piecewise polynomial class. **Theorem 1 and Corollary 1** already give one generic current identifying that entire class with local boundary access in dimension at least two, without a prescribed bound on subdivisions or polynomial degree. Its nondegenerate infinite-dimensional Gaussian statement does not directly apply to a Gaussian supported in $H_L$; the compact-family restricted-rank witness above supplies that separate step. The present result is a quantitative, model-dependent full-boundary theorem, not a first generic single-current theorem or a replacement for Harrach's stronger universal/local scope.

Giovanni S. Alberti, Damiano Poletti, Simone Sanna and Matteo Santacesaria, *Analytic inverse problems with finitely many random measurements*, [arXiv:2608.14324v2](https://arxiv.org/html/2608.14324v2), **§1.5** asks about one generic input with whole response and confidence-dependent stability. **Theorems 3.2 and 3.4** already use $2d+1$ independent current/test pairs, including a deterministic finite-band existence result on compact analytic models in Theorem 3.4. The present recorder shares one current across all rows and uses the stronger physical infinite-rank inputs in the specified $C^2$ immersed regimes. Their **Lemma 5.2, Proposition 5.3 and proof of Theorem 3.4** are antecedents for compact normalized secants/tangents and simultaneous input/output compression, and **Proposition 5.1** supplies the analytic physical operator map. The free row count has the classical Whitney/general-position antecedents discussed in APSS §1.4; compact inverse stability also has the Bourgeois/AAS antecedents credited in §16. These mechanisms are not claimed new here, and no exhaustive priority claim is made.

The order of quantifiers is essential: fix the compact model and $K$, then select a sufficiently rich finite spatial band and sample its current and voltage rows. No cutoff or confidence constant uniform over all models, all bands or all nondegenerate covariances is asserted. In particular this does not contradict Theorem 12.2, which fixes a cutoff first and then constructs an aliased family. This theorem uses the **whole boundary** with actual surface measure; it establishes no partial-access, finite-electrode or point-voltage equivalence. The randomness describes the experimental design, not a prior on the unknown, a posterior guarantee, a minimax theorem or a reconstruction algorithm. The explicit confidence rate does not numerically determine the bandwidth or singular margin.

The author inputs are `finite-boundary-bandwidth.txt`, `single-current-quantitative-probability.txt` and `gaussian-confidence-no-log.txt`. The finite-band audit approves the bridge and supplies the compact-operator singular-value witness. The quantitative audit approves the earlier logarithmic estimate and independently proves the sharper dyadic Gaussian-tilt estimate in `validated-bound.txt`; Theorem 18.1 and Corollary 18.2 use that audited strengthening. Both audits' Theory comparisons used `d340c9075fd104beb6d5715450a3c86f501b9bb0`; this continuation is prepared after accepted #1271 at `8b33d16d96088953a18f8bce39f53decf03b475a`, using the accepted §§13–16 as its PDE inputs. Exact input bytes, audit conclusions, algebra-only verification and the accepted source/Requests identities are retained in the accompanying continuation packet. No new PDE audit, Lean/kernel proof, ingestion, claim atom, frozen coverage or official acceptance of this continuation is asserted.

## 追加锚（本行以下为增补区）

## 20. Exact local realization of radial Neumann eigenvalues

This addition is prepared after the proposed §§17–19. References to their theorem numbers are conditional on their merge with the stated content; the fixed accepted source for this preparation is `8b33d16d96088953a18f8bce39f53decf03b475a`. The lower construction below does not depend on that merge.

**Theorem 20.1 (Prescribed finite radial spectrum).** Fix $n\ge3$, $m\ge1$, $0<a<b<1$, and distinct positive integers $\ell_1,\ldots,\ell_m$. On the unit ball there is a real-analytic map $s\mapsto\sigma_s$, for $s$ in a neighborhood of $0\in\mathbb R^m$, into positive smooth radial scalar conductivities, equal to $1$ outside $a<|x|<b$, whose physical Neumann-to-Dirichlet eigenvalues satisfy exactly

$$
N_{\sigma_s}Y=\big(\ell_i^{-1}+s_i\big)Y
\quad\text{for every degree-}\ell_i\text{ spherical harmonic }Y.
$$

The realization is an embedding, and may be restricted so that $1/2<\sigma_s<3/2$. The boundary inner product is the actual $L^2(S^{n-1},dS)$ inner product, with total-zero current and boundary-mean-zero voltage.

Proof. For a real degree-$\ell$ harmonic of boundary norm one, the background solution is $u=\rho^\ell Y/\ell$. Rotation symmetry makes $N_\sigma$ scalar on each harmonic degree for radial $\sigma$. The variational derivative gives

$$
D\lambda_\ell(1)[h]
=-\int_{B^n}h|\nabla u|^2\,dx
=-c_\ell\int_a^b h(\rho)\rho^{2\ell+n-3}\,d\rho,
\qquad c_\ell=\frac{2\ell+n-2}{\ell}>0.
$$

Indeed the radial and angular terms contribute $\ell^2$ and $\ell(\ell+n-2)$ before division by $\ell^2$. Choose $\chi\in C_c^\infty((a,b))$, nonnegative and positive on an interval, and put

$$
q_i(\rho)=\rho^{2\ell_i+n-3},\qquad
M_{ij}=\int_a^b\chi q_iq_j\,d\rho,\qquad
h_j=-\frac{\chi}{c_{\ell_j}}\sum_{v=1}^m(M^{-1})_{vj}q_v.
$$

The Gram matrix $M$ is positive definite: a nonzero linear combination of these distinct monomials cannot vanish on an interval. Thus $D\lambda_{\ell_i}(1)[h_j]=\delta_{ij}$, including the sign and Neumann normalization. On the finite affine family $\widetilde\sigma_A=1+\sum_j A_jh_j$, the analytic map
$\Psi(A)=(\lambda_{\ell_i}(\widetilde\sigma_A)-\ell_i^{-1})_i$ has $D\Psi(0)=I_m$. Its analytic local inverse gives $\sigma_s=\widetilde\sigma_{\Psi^{-1}(s)}$ and the exact identities. Positivity follows by shrinking the domain. The eigenvalue coordinates supply a continuous inverse and injective differential. Analytic dependence and the derivative used here are also APSS [arXiv:2608.14324v2, Proposition 5.1](https://arxiv.org/html/2608.14324v2#S5.Thmtheorem1).

## 21. Sharp Gaussian recorder tails on one fixed physical model

**Theorem 21.1 (Sharpness for a common-current Gaussian recorder).** For each $n\ge3$ and $d\ge1$, there exist one real-analytic embedded $d$-parameter family of positive smooth radial conductivities on $B^n$, equal to $1$ on a fixed boundary collar, and one compact parameter cube $K$, fixed before any design is sampled, with the following properties. Put $k=2d$, $m=2d+1$, and let $H_L$ be the span of **all** real spherical harmonics of degrees $1,\ldots,L$, including their full multiplicities. For $L\ge m$, write $N=\dim H_L$, and define

$$
T_{f,G}(p)=\big(\langle g_i,N_{\sigma_p}f\rangle\big)_{i=1}^r,
\qquad
\kappa(f,G)=\inf_{p\ne q\in K}
\frac{\|T_{f,G}(p)-T_{f,G}(q)\|_2}{|p-q|}.
$$

There is one fixed current $f_0$ in the selected degrees such that, for every $L\ge m$ and every integer $r>k$, independent standard Gaussian rows $g_i\in H_L$ satisfy

$$
c\varepsilon^{r-k}\le
\mathbb P_G\{\kappa(f,G)\le\varepsilon\}
\le C\varepsilon^{r-k},\qquad 0<\varepsilon\le\varepsilon_0,
$$

uniformly for $f$ in a sufficiently small closed neighborhood of $f_0$ in $H_L$. If $f$ is itself standard Gaussian in **all** $N$ coordinates, independently of the rows, the lower bound holds for every $L\ge m$. For each fixed $r>k$ there is a deterministic finite $L_r\ge m$ for which the joint probability also has the matching upper bound, hence is comparable to $\varepsilon^{r-k}$. The family, $K$ and $f_0$ are unchanged when $r$ or $L$ changes. Constants $c,C,\varepsilon_0>0$ may depend on $n,d,L,r$ and the fixed model choices, but not on $\varepsilon$ or on $f$ within the stated neighborhood; $L_r$ is chosen before sampling.

For every $1\le r\le k$, there is instead a positive probability of an **exact alias between separated interior parameters**, both for $f=f_0$ (uniformly nearby) and for the joint Gaussian design. This asserts positive probability, not almost-sure aliasing. The lower bounds and positive-alias conclusions extend to fixed independent nonsingular Gaussian laws with arbitrary means, with constants allowed to depend on those laws; the two-sided statements above use standard laws.

Proof. Use Theorem 20.1 with $\ell_i=i$, and choose one real normalized harmonic $Y_i$ of each selected degree. On $O=(-2,2)^d$, with $p=(t,z)$ and $z\in\mathbb R^{d-1}$, set

$$
F(t,z)=(t,z,t^2,t^3,tz)\in\mathbb R^m,\quad
\sigma_p=\sigma_{\eta F(p)},\quad
K=[-3/2,3/2]^d,\quad f_0=\sum_{i=1}^mY_i.
$$

For $d=1$ omit $z,tz$. Fix $\eta>0$ sufficiently small on $[-2,2]^d$. The first $d$ coordinates of $F$ give the parameter itself, proving the embedded-model assertions. In the selected harmonic coordinates the **whole** voltage is exactly

$$
N_{\sigma_p}f_0=(1/i)_{i=1}^m+\eta F(p).
$$

Its other coordinates vanish. For arbitrary $f\in H_L$, radial symmetry still gives $N_{\sigma_p}f\in H_L$, so every row acts on the same complete physical voltage without a truncation error.

Put $p_+=(1,0)$, $p_-=(-1,0)$ and $v(f,p,q)=(N_{\sigma_p}-N_{\sigma_q})f/|p-q|$. Order the pair variables as $x=(p_t,q_t,p_{z_1},q_{z_1},\ldots)$ at $x_0=(p_+,p_-)$. In the voltage coordinate order $(t,t^2,t^3,z_1,tz_1,\ldots)$, the matrix $[v,D_xv]$ at $(f_0,x_0)$ is block diagonal, with blocks

$$
\eta\begin{pmatrix}1&0&0\\0&1&1\\1&1&-1\end{pmatrix},
\qquad
\frac\eta2\begin{pmatrix}1&-1\\1&1\end{pmatrix}
\quad(d-1\text{ blocks}).
$$

Its signed determinant in precisely these row/column orders is
$-2^{2-d}\eta^{2d+1}\ne0$. In particular this includes differentiation of the denominator. The unnormalized three-column check, in $(t,t^2,t^3)$ coordinates, is $\det[(2,0,2),(1,-2,3),(1,2,3)]=-16$.

There are therefore $k$ physical rows $X_0$ annihilating $v_0=v(f_0,x_0)$ and dual to the $k$ columns $D_xv$. Extend them by zero on the remaining coordinates only to specify this deterministic center. The parameter-dependent IFT gives, for **all full-dimensional** $(f,X)$ in fixed small boxes about $(f_0,X_0)$,

$$
x=\phi(f,X),\qquad Xv(f,\phi(f,X))=0.
$$

Shrink to closed boxes of positive volume so the endpoints stay in disjoint interior neighborhoods, their separation lies in $[3/2,5/2]$, and $b\le\|\bar v(f,X)\|\le B$ for fixed $0<b\le B<\infty$, where $\bar v=v(f,\phi(f,X))$. These boxes are independent of $\varepsilon$. For fixed $f$ in the first box the event that the first $k$ Gaussian rows $X$ lie in the second has fixed positive probability. Conditional on $(f,X)$, the remaining $s=r-k$ standard rows satisfy

$$
Y\bar v\ \stackrel{\rm law}{=}\ \|\bar v\|Z_s,\qquad Z_s\sim N(0,I_s).
$$

Uniformly on the boxes, $\mathbb P\{\|Y\bar v\|\le\varepsilon\mid f,X\}\ge c_s\varepsilon^s$ for small $\varepsilon$, by integrating its density on a ball. This proves the fixed-current lower bound. Integrating also over the full-dimensional current box proves the joint lower bound. No sampled coordinate is removed, and no row is conditioned to annihilate a prescribed vector on a null event. For arbitrary fixed means and nonsingular covariances the conditional outputs need not be centered; positive density on compact sets gives the same lower power.

For $r=k$ the IFT itself gives an exact alias on an open row event. For $1\le r<k$, retain the first $r$ dual rows, freeze the last $k-r$ pair variables at $x_0$, and solve the first $r$ equations: their derivative is $I_r$. This again holds on open sets of all $rN$ row coordinates and of the current, proving the positive-probability exact aliases with the same separation. The $r=0$ assertion is immediate.

For the fixed-current upper bound, projection onto the selected harmonics gives $\|v(f,p,q)\|\ge\eta/2$ for every pair when the selected coefficients of $f$ remain in $[1/2,3/2]$. The voltage secants and limiting tangents have covering number $O(\delta^{-k})$, uniformly on the compact current box: write a near secant as $(p,u,t)\mapsto\int_0^1D(N_{\sigma_\cdot}f)(p-atu)[u]\,da$, of dimension $d+(d-1)+1=k$, and use bounded second derivatives. Fixed-vector Gaussian row small balls are $O(\varepsilon^r)$. On dyadic shells of $\|G\|_F$, nets of mesh $\varepsilon/2^j$ and the Gaussian density tilt give the convergent factor $\sum_{j\ge1}2^{jk}e^{-4^{j-2}}$. This proves the upper power $r-k$ without a logarithmic loss.

For the joint upper comparison, let $\mathcal C$ be the compact normalized operator secant/tangent set of this fixed model. Accepted Theorems 13.1 and 14.1 give infinite rank for every member. The finite compression argument of proposed Theorem 17.1 gives, for each fixed $r>k$, an $L_r\ge m$ with

$$
s_*:=\min_{A\in\mathcal C}s_{r+1}(P_{L_r}A|_{H_{L_r}})>0.
$$

The proof of proposed Theorem 18.1 applies with this $r$, not just $r=k+1$. Explicitly, put $B_A=P_{L_r}A|_{H_{L_r}}$. Then $\mathcal N(\mathcal C,\delta)\le M\delta^{-k}$, and conditioning on the one current gives $\mathbb P\{\|GB_Af\|\le t\}\le C_*t^r$, where

$$
C_*=\frac{s_*^{-r}}{2^{r/2}\Gamma(r/2+1)}
\,2^{-r/2}\frac{\Gamma(1/2)}{\Gamma((r+1)/2)}.
$$

Here the inverse chi moment is finite because $r+1>r$. Stacking $z=(f,\operatorname{vec}G)$, of dimension $D=(r+1)N$, the exact identity $e^{\|z\|^2/4}d\gamma_I=2^{D/2}d\gamma_{2I}$ and bilinear scaling give the weighted bound $2^{D/2}C_*(t/2)^r$. Nets of mesh $\varepsilon/4^j$ on the dyadic $\|z\|$ shells consequently give

$$
\mathbb P\{\kappa(f,G)\le\varepsilon\}
\le M C_*\left[2^r+2^{D/2}\sum_{j\ge1}4^{jk}e^{-4^{j-2}}\right]
\varepsilon^{r-k}.
$$

This also bounds the stronger failure event including all unit tangents. The displayed argument states the upper extension explicitly; Theorem 18.1 itself is only the $r=2d+1$ case. It does not assert one fixed band works for all $r$. In a fixed $N$-dimensional band, a small-current event already precludes joint upper powers greater than $N$.

There is a direct deterministic noise consequence on the event constructed for the lower bound, whose probability is at least $c\varepsilon^{r-k}$: the witnessing pair is at distance at least $3/2$, while its data distance is at most $(5/2)\varepsilon$. Its midpoint datum lies within noise radius $(5/4)\varepsilon$ of both readings. For every reconstruction map $R:\mathbb R^r\to\mathbb R^d$, therefore,

$$
\sup_{p\in K,\ \|e\|\le(5/4)\varepsilon}
\|R(T_{f,G}(p)+e)-p\|\ge3/4.
$$

For exact aliases the same ambiguity holds at zero noise. This is a deterministic statement for each such design, not a prior or an average risk over unknown parameters. On $K$, parameter distance and conductivity $L^\infty$ distance are comparable: bounded derivatives give one direction; the first $d$ spectral coordinates equal $\eta p$, and the finite coefficient chart and its inverse are Lipschitz on a small compact neighborhood, giving the other.

Thus at an adequate band the confidence margin has order $\xi^{1/(r-2d)}$; in particular proposed Theorem 18.1's linear rate at $r=2d+1$ is attained. The example rules out a better exponent, or almost-sure recovery with $r\le2d$, for guarantees over all such models based only on dimension under this Gaussian design. It is not an impossibility for optimized deterministic rows: for $f_0$, the first $d$ selected voltage coordinates already recover $p$ linearly. No constants or cutoffs uniform over all models are asserted.

APSS (Alberti–Poletti–Sanna–Santacesaria), [arXiv:2608.14324v2, §1.5](https://arxiv.org/html/2608.14324v2#S1.SS5), asks about one physical input and confidence-dependent stability; its Theorems 3.2/3.4 use independent current/test pairs. This addition concerns one finite-band current with several scalar rows of its same voltage and preserves §19's Harrach and classical transversality credits. It is based on the agreeing author derivations `single-current-finite-band-sharpness/proof.txt` and `finite-current-radial-spectral-realization.txt`; no new independent audit, formal proof or official acceptance is asserted here. Earlier finite-data alias quantifiers are unchanged.

## 追加锚（本行以下为增补区）

## Source attribution and scope for §§17–21

Alberti–Sanna–Santacesaria, *Inverse Problems with a Single Random Experiment*, [arXiv:2612.13517v1](https://arxiv.org/abs/2612.13517v1), already establishes the qualitative one-current finite-band result in [Theorem A.4, pp.36–37](https://arxiv.org/pdf/2612.13517v1#page=36). For $n\ge3$ on a bounded $C^{1,1}$ domain, its model is an embedded second-countable $C^2$ manifold of positive $W^{2,\infty}$ conductivities, with compact $K$. At sufficiently large cutoff, one current and $2d+1$ scalar rows give almost-sure simultaneous recovery and inverse Lipschitz stability on $K$. A.4 allows separate strongly converging finite-rank input and output operators and arbitrary absolutely continuous joint laws of the finite-dimensional current and recorder rows; independence is unnecessary, and there is no norm-ball restriction on the current. Its preceding Theorems 3.1/3.2 (p.10) give one-current uniqueness and compact stability before finite-dimensional sampling; Proposition 6.7 (pp.23–24) gives both conductivity-secant and nonzero-tangent infinite rank in that regularity class.

This updates the literature attribution of §§17–19 as well as §§20–21, while retaining their exact text. The qualitative finite-band conclusion in the overlapping $W^{2,\infty}$ setting is credited to A.4, with no novelty claim here. The earlier APSS v2 §1.5 question is historical context, not the latest status of that qualitative question. The conditional references to §§17–19 in the prepared append are discharged by accepted Theory [#1272](https://github.com/the-omega-institute/trureturing-source-theories/pull/1272), revision `59becf5ca66dc6364ed0b70ea2398349f15722b8`. The APSS, Harrach and classical dimension/transversality credits in the preserved text remain applicable.

The quantitative result has the scope stated in Theorem 21.1: exact radial spectral realization, one smooth physical family fixed before sampling, matching standard-Gaussian small-modulus power $\varepsilon^{r-2d}$ for fixed current near $f_0$ at every $L\ge2d+1$, joint lower bounds at every such band, and joint matching upper bounds at an adequate band $L_r$ chosen separately for each fixed $r>2d$. It does not assert one band for all $r$. For $r\le2d$, separated exact aliases have positive probability; the midpoint-noise consequence concerns those same designs and every reconstruction. Lower and exact-alias assertions extend to the fixed nonsingular Gaussian laws stated there. Sharpness is for these Gaussian random designs, with all harmonic coordinates retained, and makes no impossibility claim for optimized deterministic rows. ASS v1 §1.4 (p.4) explicitly calls its stability results qualitative and gives no bound on the law of the random Lipschitz constants. The quantitative upper/lower comparison here is separate from its qualitative A.4 result. The [first author derivation](../../../replay/single-current-finite-band-sharpness-20-21/proofs/single-current-finite-band-sharpness/proof.txt) and [radial realization derivation](../../../replay/single-current-finite-band-sharpness-20-21/proofs/finite-current-radial-spectral-realization.txt) are preserved with the [preparation manifest](../../../replay/single-current-finite-band-sharpness-20-21/manifest.json). No new independent audit or Lean/kernel proof is claimed.

## 追加锚（本行以下为增补区）

## 22. Lipschitz conductivity rank on Lipschitz domains

This addition addresses the regularity frontier stated explicitly by Giovanni S. Alberti, Simone Sanna and Matteo Santacesaria (ASS), *Inverse Problems with a Single Random Experiment*, [arXiv:2612.13517v1, §1.4, p.4](https://arxiv.org/pdf/2612.13517v1): “Our proof of infinite rank for the Calderón problem requires $n\ge3$ and $\sigma\in W^{2,\infty}(\Omega)$,” leaving out, among other classes, Lipschitz conductivities. Their **Proposition 6.7**, pp.23–24, proves both physical ranks in that $W^{2,\infty}$ class on $C^{1,1}$ domains. We supply the $W^{1,\infty}$ rank extension below on bounded connected Lipschitz domains, thus explicitly including $C^{1,1}$ domains. The subsequent one-current conclusions extend their **Theorems 3.1/3.2 and A.4**, rather than introducing the one-current principle or its $2d+1$ recorder count. Section numbers 22 onward are provisional after the separately prepared §§20–21; the owner may renumber this suffix together with its internal references.

Throughout this addition $n\ge3$, $\Omega\subset\mathbb R^n$ is a bounded connected Lipschitz domain, $\Gamma=\partial\Omega$ is entirely accessible, and $dS$ is actual surface measure. Write

$$
H=L^2_0(\Gamma,dS;\mathbb R),\qquad
X=H^{1/2}(\Gamma)/\mathbb R,\qquad Y=H^{-1/2}_0(\Gamma).
$$

The subscript $0$ denotes one total-zero-current constraint; voltages have one global mean-zero gauge, including when $\Gamma$ is disconnected. For real $\sigma\in W^{1,\infty}(\Omega)$ with $\operatorname*{ess\,inf}\sigma>0$, let $\mathcal D_\sigma:X\to Y$ be the weak conductivity DtN isomorphism, $\mathcal N_\sigma=\mathcal D_\sigma^{-1}:Y\to X$, and $N_\sigma:H\to H$ its physical realization, obtained by taking the global mean-zero boundary trace of the weak Neumann solution. Complexification is used only in the proof.

**Lemma 22.1 (Compactness forces boundary matching).** For the conductivities above, compactness of the full-trace operator $\mathcal D_{\sigma_1}-\mathcal D_{\sigma_2}:H^{1/2}(\Gamma)\to H^{-1/2}(\Gamma)$ forces $\sigma_1|_\Gamma=\sigma_2|_\Gamma$. For real $h\in W^{1,\infty}(\Omega)$, compactness of $D\mathcal D_\sigma[h]$ forces $h|_\Gamma=0$.

Proof. The repository PDF of Andoni García and Guo Zhang, *Reconstruction from boundary measurements for less regular conductivities*, [DOI 10.1088/0266-5611/32/11/115015](https://doi.org/10.1088/0266-5611/32/11/115015), **Theorem 5.1, PDF p.19**, in the appendix with R. M. Brown, reformulates Brown's boundary energy concentration. For surface-almost every $x\in\Gamma$ there are conductivity-independent Lipschitz traces $f_N$, supported within $N^{-1/2}$ of $x$, with

$$
\|f_N\|_{H^s(\Gamma)}\le C N^{s-1/2}\quad(0\le s\le1),\qquad
\int_\Omega b|\nabla u_N^\alpha|^2\longrightarrow b(x).
$$

Here $\alpha$ is any continuous uniformly positive conductivity on $\overline\Omega$, $u_N^\alpha$ solves its Dirichlet problem with trace $f_N$, and $b\in C(\overline\Omega)$, with either sign. The same result has journal numbering **Theorem A.1**, as cited in ASS Proposition 6.5 and its equations (32)–(35). Its statement uses Lipschitz domains, not a smooth collar.

A Lipschitz-domain $W^{1,\infty}$ extension gives continuous representatives of all coefficients and directions on $\overline\Omega$. The traces $f_N$ are bounded in $H^{1/2}$ and converge to zero in $L^2$, hence converge weakly to zero in $H^{1/2}$: every weak cluster point has zero image under the injective continuous inclusion into $L^2$. Compactness therefore makes the paired boundary form tend to zero. But

$$
\langle\mathcal D_{\sigma_j}f_N,\overline f_N\rangle
=\int_\Omega\sigma_j|\nabla u_N^{\sigma_j}|^2\longrightarrow\sigma_j(x).
$$

The common sequence gives boundary equality almost everywhere. For the derivative use the fixed-Dirichlet-trace identity

$$
\langle D\mathcal D_\sigma[h]f_N,\overline f_N\rangle
=\int_\Omega h|\nabla u_N^\sigma|^2\longrightarrow h(x).
$$

Continuity upgrades almost-everywhere vanishing to equality on $\Gamma$: each nonempty relatively open boundary patch has positive surface measure. This proves both assertions. $\square$

**Theorem 22.2 (Full physical Lipschitz secant and tangent rank).** On the domain above:

1. For any distinct real uniformly positive $\sigma_1,\sigma_2\in W^{1,\infty}(\Omega)$, the actual physical operator $N_{\sigma_1}-N_{\sigma_2}:H\to H$ has infinite rank.
2. For any such $\sigma$ and any nonzero real $h\in W^{1,\infty}(\Omega)$, the actual directional derivative $DN_\sigma[h]:H\to H$ has infinite rank.

No collar, boundary matching, boundary normal derivative or sign condition is imposed. Both conclusions also hold in the natural Sobolev realization $Y\to X$.

Proof. We give the common finite-rank contradiction in five steps.

**(i) Physical rank, inverse identities and boundary values.** The bounded onto Lipschitz trace map $H^1(\Omega)\to H^{1/2}(\Gamma)$ and coercivity on $H^1(\Omega)/\mathbb R$ give the stated Sobolev inverse isomorphisms. They satisfy

$$
\mathcal N_1-\mathcal N_2
=\mathcal N_1(\mathcal D_2-\mathcal D_1)\mathcal N_2,
\qquad D\mathcal N_\sigma[h]
=-\mathcal N_\sigma(D\mathcal D_\sigma[h])\mathcal N_\sigma.
$$

Thus the corresponding Sobolev ranks agree. Physical and Sobolev NtD maps have exactly the same finite rank: if the physical range is finite dimensional, choose its basis among mean-zero $H^{1/2}$ outputs. This span is closed in $X$. Density of $H$ in $Y$ and continuity into $X$ put every Sobolev output in that same span. Conversely, restriction and the injective output inclusion preserve independence of those basis vectors. Lifting the DtN form from $X$ to the full trace space does not change rank, since constants are annihilated. Finite physical rank consequently gives finite DtN rank and, by Lemma 22.1, matching boundary conductivities or zero boundary trace of $h$.

For clarity, the actual physical identities, for real currents $f,g$, are

$$
\begin{aligned}
\langle g,(N_1-N_2)f\rangle_H
 &=\int_\Omega(\sigma_2-\sigma_1)\nabla u_f^{\sigma_1}\cdot\nabla u_g^{\sigma_2},\\
\langle g,DN_\sigma[h]f\rangle_H
 &=-\int_\Omega h\nabla u_f^\sigma\cdot\nabla u_g^\sigma.
\end{aligned}
$$

These also fix the negative Neumann derivative sign; the differentiated Dirichlet energy in Lemma 22.1 has the positive sign.

**(ii) Global extensions and the boundary-supported potential.** Extend $\sigma_1$ to a bounded positive $W^{1,\infty}(\mathbb R^n)$ function equal to $1$ off a ball: take a Lipschitz extension, clamp it between positive constants, and join it to $1$ with a smooth cutoff equal to $1$ near $\overline\Omega$. Since the boundary traces agree, the zero extension $E_0(\sigma_2-\sigma_1)$ belongs to $W^{1,\infty}(\mathbb R^n)$. Indeed the Lipschitz-domain trace formula gives its distributional derivatives as the zero extensions of its interior derivatives; these and the function are bounded. Set the second extension to $\sigma_1+E_0(\sigma_2-\sigma_1)$. It is positive separately inside and outside, agrees with the first outside $\Omega$, and equals $1$ far away. For a tangent extend $\sigma$ similarly and extend $h$ by zero. This argument needs no extension theorem for second derivatives.

For the global extensions put

$$
\phi=\log\sqrt\sigma,\quad b=\nabla\phi,\quad
q(\phi)=\operatorname{div}b+|b|^2.
$$

The symmetric bilinear form on $H^1(\Omega)$ is exactly

$$
\mathfrak B_b(v,w)=\int_\Omega\nabla v\cdot\nabla w-b\cdot\nabla(vw)+|b|^2vw
=\int_\Omega\sigma\nabla(v/\sqrt\sigma)\cdot\nabla(w/\sqrt\sigma).
$$

Its zero-trace equation is $(-\Delta+q)v=0$. The corresponding full-trace boundary form is $\mathcal T_b=M^*\mathcal D_\sigma M$, where $M$ multiplies by $(\sqrt\sigma|_\Gamma)^{-1}$. These multipliers are bounded and invertible on $H^{1/2}(\Gamma)$: bounded Lipschitz multiplication acts on $L^2$ and $H^1$ in boundary charts and hence on $H^{1/2}$ by interpolation. The conjugation is on the full trace space; $M$ need not preserve constants. Unique solvability follows from the conductivity Dirichlet problem and the positive Lipschitz multiplier.

For a secant take

$$
Q=q(\phi_1)-q(\phi_2)=\operatorname{div}A+B,\quad
A=b_1-b_2,\quad B=|b_1|^2-|b_2|^2.
$$

The bounded coefficients $A,B$ are supported in $\overline\Omega$. The whole-space distribution $Q$ retains any boundary-supported part of $\operatorname{div}A$. For a tangent put $\psi=h/(2\sigma)$ globally and take

$$
Q=\Delta\psi+2\nabla\phi\cdot\nabla\psi
=\tfrac12\{q(\phi+\psi)-q(\phi-\psi)\}.
$$

This again has the same bounded-coefficient form and support. The two auxiliary conductivities $e^{2(\phi\pm\psi)}$ are positive, Lipschitz and equal to $1$ far away.

Choose a smooth ball $D$ strictly containing $\overline\Omega$ and all extension supports, and $\eta\in C_c^\infty(D)$ equal to $1$ near $\overline\Omega$. For $v,w\in H^1(D)$ define

$$
\langle Q,vw\rangle=-\int A\cdot\nabla(\eta vw)+\int B\eta vw.
$$

This is well defined by $H^1H^1\subset W^{1,1}$ locally and is independent of this cutoff. It equals $(\mathfrak B_{b_1}-\mathfrak B_{b_2})(v,w)$ in the secant case. For solutions of the two equations it equals the difference of their boundary forms on the two traces, by the weak equations and symmetry. The multipliers $M$ agree by (i). For a tangent, the path $\sigma+th$ has fixed boundary trace; its boundary-form derivative on two background solutions equals $\langle Q,vw\rangle$. Derivatives of solutions with fixed traces have zero trace, so their energy terms vanish. Differentiability follows from the coercive conductivity inverse and differentiable $W^{1,\infty}$ multipliers.

Therefore, if the original operator had finite rank $r$, every $(r+1)$-square matrix $[\langle Q,v_iw_j\rangle]$ of the appropriate solutions would have zero determinant. This uses exact algebraic rank, irrespective of the sizes of their traces. An arbitrary $H^{-1}$ distribution is not asserted to act on all such products; the displayed bounded-coefficient representation supplies the action.

**(iii) A simultaneous distributional CGO limit.** We use Pedro Caro and Keith M. Rogers, *Global uniqueness for the Calderón problem with Lipschitz conductivities*, [arXiv:1411.8001v2](https://arxiv.org/pdf/1411.8001v2), **Proposition 2.5, pp.8–9**, and **equation (19), p.10**, with its Haberman–Tataru averaging input. For each of the finitely many global conductivity potentials just specified, Proposition 2.5 on $D$ supplies

$$
v_\zeta=e^{\zeta\cdot x}(1+w_\zeta),\qquad
\|w_\zeta\|_{X_\zeta^{1/2}(D)}\le C\|q\|_{X_\zeta^{-1/2}}
$$

at every sufficiently large null phase $\zeta\cdot\zeta=0$. Here $p_\zeta(\xi)=|\xi|^2+2i\zeta\cdot\xi$, $\rho_\zeta=|\zeta|+|p_\zeta|$, and $\|u\|_{X_\zeta^s}^2=\int\rho_\zeta^{2s}|\widehat u|^2$. There is no small Lipschitz-norm assumption. Use extensions with at most twice the restriction norm; they need not solve the equation outside $D$.

Let $(a,b,c)$ be a Haar orthonormal triple, set $z=a+ib$, and for fixed finite real lists $S_i,T_j$ put

$$
Z_i=Rz+iS_ic+\frac{S_i^2}{4R}\overline z,
\qquad W_j=-Rz+iT_jc-\frac{T_j^2}{4R}\overline z.
$$

Both phases are exactly null, their real and imaginary lengths are $\tau_s(R)=R+s^2/(4R)$, and

$$
Z_i+W_j=i(S_i+T_j)c+\frac{S_i^2-T_j^2}{4R}\overline z.
$$

For each fixed $s,R$, the normalized real/imaginary pair is Haar on ordered orthonormal pairs: for example the imaginary direction of $Z_s$ is $((R-s^2/(4R))b+sc)/\tau_s$, a fixed rotation in the $(b,c)$ plane. This assertion is made before conditioning on $c$.

At Fourier parameter $k=0$, equation (19) gives a vanishing normalized mean of $\|q\|_{X_\zeta^{-1/2}}^2$ over radii $[L,2L]$ and the circle in any fixed two-plane. Its bound is uniform in that plane, and tends to zero because $\nabla\log\gamma\in L^2$ is compactly supported and its small translations converge uniformly in $L^2$. Integrate over two-planes. For each shift change $R$ to $\tau_s(R)$; for large $L$, $1/2\le\tau_s'\le1$ and $\tau_s([L,2L])\subset[L,4L]$. Two adjacent dyadic averages thus give the same vanishing mean at every shifted phase.

Sum these nonnegative squared norms over all phases, their negatives, and all constituent potentials: $q_1,q_2$ for secants; $q(\phi),q(\phi+\psi),q(\phi-\psi)$ for tangents. Each potential is included at every required phase, so $Q$ itself is small at both kinds of phase. For each finite rational list choose dyadic $L_k\to\infty$ whose total frame/radius mean is at most $2^{-k}$. Tonelli gives, for almost every frame, conditional radius means tending to zero. Select one radius in each interval where the sum tends to zero. Countably intersect the full-measure sets for all finite rational lists. Thus each such list has one simultaneous sequence for all its matrix entries; its radii may depend on the list. There is no uncountable intersection and no measurable choice of CGO solutions is needed.

Along these sequences choose CGOs for $q_1$ at $Z_i$ and $q_2$ at $W_j$, or for the single background $q(\phi)$ at both lists. All their extended remainder norms tend to zero. The low/high-frequency split at $|\xi|=4\tau$ gives

$$
\|w\|_2\le C R^{-1/2}\|w\|_{X^{1/2}},\qquad
\|\nabla w\|_2\le C R^{1/2}\|w\|_{X^{1/2}}.
$$

For fixed $i,j$, multiplication by $m_R=\eta e^{(Z_i+W_j)\cdot x}$ is bounded on either relevant $X^{1/2}$ with a uniform constant. Indeed

$$
\rho_\zeta(\xi+k)\le C(1+|k|)^2\rho_\zeta(\xi)
$$

follows by expanding $p_\zeta$ and using $|\xi|\le C(|\zeta|+|p_\zeta(\xi)|^{1/2})$. Weighted convolution bounds the multiplier norm by $C\|(1+|k|)\widehat m_R(k)\|_1$, uniformly bounded since its support is fixed and $Z_i+W_j$ stays bounded. Consequently the linear errors vanish by $X^{-1/2}$–$X^{1/2}$ duality. Negative phases in the finite list cover the reflected Fourier weight for complex bilinear pairings. The quadratic error is bounded by

$$
C\big(\|\nabla w_i\|_2\|w_j\|_2+
\|w_i\|_2\|\nabla w_j\|_2+\|w_i\|_2\|w_j\|_2\big)\longrightarrow0.
$$

The derivative costs $R^{1/2}$ and $R^{-1/2}$ cancel. Finally the main exponential converges smoothly near $\operatorname{supp}Q$. We obtain, simultaneously for the whole finite matrix,

$$
\langle Q,v_{Z_i}v_{W_j}\rangle\longrightarrow
F_c(S_i+T_j),\qquad F_c(t)=\langle Q,e^{itc\cdot x}\rangle.
$$

This proves the correlated finite-family distributional limit, rather than inferring it from separate two-solution uniqueness limits.

**(iv) Fourier slices and finite-translate rigidity.** Since $A,B$ are bounded and compactly supported, $Q\in H^{-1}(\mathbb R^n)$ and its Fourier transform is smooth. Polar coordinates give

$$
\int_{S^{n-1}}\int_0^\infty
|F_c(t)|^2\frac{t^{n-1}}{1+t^2}\,dt\,dc<\infty.
$$

For $n\ge3$ the radial weight is bounded below on $t\ge1$; including both directions and the harmless bounded interval shows $F_c\in L^2(\mathbb R)$ for almost every $c$. Almost every Haar frame has this property and the preceding simultaneous limits. Vanishing finite minors pass to the limit; continuity extends rational lists to real lists. Disintegrating frame measure over $c$ yields rank at most $r$ for every matrix $[F_c(S_i+T_j)]$ for almost every direction.

This means the translates of $F_c$ span dimension at most $r$. Otherwise $r+1$ independent continuous translates admit $r+1$ point evaluations with invertible matrix, contradicting a minor identity. A nonzero $L^2$ function has no finite-dimensional translate span: its autocorrelation tends to zero at infinity by compactly supported $L^2$ approximation and Cauchy–Schwarz, so a sequence of sufficiently separated translates has fixed norm and pairwise distances bounded below. This contradicts finite-dimensional compactness. Thus $F_c=0$ almost everywhere in direction, and Fourier continuity and injectivity give $Q=0$. This uses no Riemann–Lebesgue assertion for a distribution.

**(v) Return to conductivity.** In the secant case $\delta=\phi_1-\phi_2$ has zero trace and

$$
\operatorname{div}(e^{\phi_1+\phi_2}\nabla\delta)
=e^{\phi_1+\phi_2}Q=0.
$$

In the tangent case $\psi=h/(2\sigma)$ has zero trace and $\operatorname{div}(\sigma\nabla\psi)=\sigma Q=0$. The product rules hold weakly for these Lipschitz multipliers. Testing by the respective zero-trace function and using positivity gives $\delta=0$ or $\psi=0$, contrary to distinctness or $h\ne0$. The physical and Sobolev conclusions follow from (i). $\square$

## 23. One actual current and finitely many voltage functionals

**Theorem 23.1 (Compact Lipschitz models and a finite recorder).** Retain the domain and physical space $H$ of §22. Let $O\subset\mathbb R^d$ be open, $d\ge1$, let $K\subset O$ be nonempty and compact, and let

$$
\sigma\in C^2(O;W^{1,\infty}(\Omega))
$$

be injective with injective parameter differential everywhere and positive essential infimum at every parameter. Let $H_m\subset H$ be any nested finite-dimensional real subspaces with dense union and orthogonal projections $P_m$. There exists $m_0$, depending on this fixed model, $K$ and exhaustion, such that for every $m\ge m_0$, with $r=2d+1$, Lebesgue-almost every joint design $(f,g_1,\ldots,g_r)\in H_m^{r+1}$ gives

$$
T_{f,G}(p)=\big(\langle g_i,N_{\sigma_p}f\rangle_H\big)_{i=1}^r
=GP_mN_{\sigma_p}f
$$

and a constant $b(f,G)>0$ with

$$
\|T_{f,G}(p)-T_{f,G}(q)\|_2\ge b(f,G)|p-q|,\qquad
\|DT_{f,G}(p)[v]\|_2\ge b(f,G)|v|
$$

for all $p,q\in K$ and $v\in\mathbb R^d$. The good joint designs form an open dense conull set, so every joint law absolutely continuous with respect to Lebesgue measure has the same conclusion. For almost every $f\in H_m$, the complete projected voltage $p\mapsto P_mN_{\sigma_p}f$ also has these bounds with its own positive constant. There is a finite deterministic $L_K$ with $\|\sigma_p-\sigma_q\|_{W^{1,\infty}}\le L_K|p-q|$ on $K$, so the coefficient-loss inverse bound follows with constant $L_K/b$.

All $r$ rows are bounded linear functionals of the same whole physical voltage from the one applied current $f$. The voltage itself need not lie in $H_m$. These are finite-dimensional profiles in physical $L^2_0$; no smooth boundary or smooth Laplace–Beltrami spectral cutoff is assumed on a Lipschitz boundary. For $C^{1,1}$ domains the same assertion applies with exactly these spaces.

Proof. On $V=H^1(\Omega)/\mathbb R$, let $A_\sigma:V\to V^*$ be its coercive variational energy operator, $L:H\to V^*$ the load map and $T:V\to H$ the globally mean-zero trace. Then

$$
N_\sigma=TA_\sigma^{-1}L.
$$

The inverse is analytic on the positive open cone of $L^\infty$ coefficients, and $T$ is compact through $H^{1/2}(\Gamma)\hookrightarrow L^2(\Gamma)$. Thus $p\mapsto N(p)=N_{\sigma_p}$ is $C^2$ into compact operators, as are its first derivatives. A compact neighborhood of $K$ in $O$ supplies uniform coercivity and derivative bounds. The image of $K$ is compact in $W^{1,\infty}$ by continuity; no compactness of an entire bounded $W^{1,\infty}$ ball is asserted. Bounded chart derivatives control near pairs along short segments in that neighborhood; compactness and positive separation control far pairs, proving the stated $L_K$.

The operator-norm compact normalized family is

$$
\mathcal C=\overline{\{(N(p)-N(q))/|p-q|:p,q\in K,\ p\ne q\}}
\ \cup\ \{DN(p)[v]:p\in K,\ |v|=1\}.
$$

Converging endpoints either stay distinct, yielding an actual normalized secant, or coalesce and, after a subsequence of unit directions, yield a unit tangent by the fundamental theorem of calculus along short segments in $O$. Thus every member is a secant or tangent of infinite rank by Theorem 22.2 and injectivity of the coefficient map and differential. Infinite rank is not assumed closed under arbitrary norm limits. For each finite $k$,

$$
\kappa_k=\min_{A\in\mathcal C}s_k(A)>0,\qquad
\sup_{A\in\mathcal C}\|A-P_mAP_m\|\longrightarrow0.
$$

The second limit holds first for a compact operator under strongly convergent orthogonal projections, then uniformly by a finite operator-norm net. Choose $k=r+1$ and $m_0$ so that the compressed matrices $B_A=P_mA|_{H_m}$ satisfy $s_k(B_A)\ge\kappa_k/2$ for every $A\in\mathcal C$ and $m\ge m_0$.

We also have $\mathcal N(\mathcal C,\delta)\le M\delta^{-2d}$ for $0<\delta\le1$, in operator norm, with centers in $\mathcal C$. Far secants are a Lipschitz image of compact subsets of $K^2$. Near secants and tangents are the image

$$
(p,v,t)\longmapsto\int_0^1DN(p-utv)[v]\,du,
\quad p\in K,\ v\in S^{d-1},\ 0\le t\le\rho,\ p-tv\in K,
$$

with $\rho>0$ small enough to stay in the compact neighborhood. Bounded second derivatives make this map Lipschitz on finitely many parameter patches. Its covering exponent is $d+(d-1)+1=2d$, also for arbitrary compact $K$ and $d=1$. One may choose a representative in each occupied parameter cell so all centers are genuine family members.

Put $b(f,G)=\min_{A\in\mathcal C}\|GB_Af\|_2$. Corollary 23.2 below proves its positivity for one full-density Gaussian joint law, hence outside a Lebesgue-null set. Its continuity makes the good set open and dense. Its definition gives both displayed lower bounds. Moreover $b(f,G)\le\|G\|\min_A\|B_Af\|$; Fubini gives the projected-whole-voltage assertion. This is the compact-family restricted-rank step needed before passing to a finite-dimensional input law. It is also the mechanism of ASS Theorem A.4, now with the new rank input and $W^{1,\infty}$ parameter topology. $\square$

**Corollary 23.2 (Transferred Gaussian confidence law).** Fix an adequate $m$, set $\nu=2d$, $r=\nu+1$, $k=r+1$, and $s=\min_A s_k(B_A)>0$. In an orthonormal basis of $H_m$, draw $f=Qx$ with $x\sim N(0,I_m)$ and a fixed positive-definite covariance square root $Q$, and independently draw all entries of $G\in\mathbb R^{r\times m}$ as independent standard Gaussians. There is a finite model-dependent constant $C$ such that

$$
\mathbb P\{b(f,G)\le\varepsilon\}\le C\varepsilon\quad(0<\varepsilon\le1/2).
$$

Consequently $c_\xi=\min\{1/2,\xi/\max(1,C)\}$ gives both bounds of Theorem 23.1 with $b=c_\xi$, simultaneously, with probability at least $1-\xi$.

Proof. This is the same finite-dimensional probability argument as §18; we include the dependence needed here. Write $q_-=s_{\min}(Q)$, $\beta=\max(1,\|Q\|)$, $D=(r+1)m$, and

$$
C_* = \frac{(sq_-)^{-r}}{2^{r/2}\Gamma(r/2+1)}
\,2^{-r/2}\frac{\Gamma((k-r)/2)}{\Gamma(k/2)}.
$$

For fixed $A$, $\|B_AQx\|$ dominates $sq_-\chi_k$, and $\mathbb E\chi_k^{-r}=2^{-r/2}\Gamma((k-r)/2)/\Gamma(k/2)<\infty$. Conditional on this one current, $GB_AQx$ has law $\|B_AQx\|Z_r$. The maximum Gaussian density times ball volume gives

$$
\mathbb P\{\|GB_AQx\|\le t\}\le C_*t^r.
$$

Stack $z=(x,\operatorname{vec}G)$, $W=\|z\|$. The exact density identity $e^{W^2/4}d\gamma_{I_D}=2^{D/2}d\gamma_{2I_D}$ inflates both independent Gaussian factors, multiplying their product by two in law. Thus the weighted small-ball bound is $2^{D/2}C_*(t/2)^r$. On $W\le1$ and on $2^{j-1}<W\le2^j$ the operator Lipschitz constant of $A\mapsto GB_AQx$ is at most $\beta4^j$. Deterministic family nets of mesh $\varepsilon/(\beta4^j)$ have at most $M\beta^\nu4^{j\nu}\varepsilon^{-\nu}$ members, and a failing family member has a net representative of value at most $2\varepsilon$. The weighted bound on shell $j\ge1$ contributes the extra factor $e^{-4^{j-2}}$. Hence one may take

$$
C=M\beta^\nu C_*\left[2^r+2^{D/2}
\sum_{j\ge1}4^{j\nu}e^{-4^{j-2}}\right]<\infty.
$$

The union bound gives exponent $r-\nu=1$. No independence between parameter-pair events, or between a shell and its small-ball event, is used. Letting $\varepsilon\downarrow0$ also proves the almost-sure positivity used above. The bandwidth, entropy bound, singular margin and constants depend on the fixed compact model and are chosen before sampling. Rank alone does not evaluate them numerically. $\square$

**Corollary 23.3 (Qualitative $C^1$ whole-input version).** Let $\sigma\in C^1(O;W^{1,\infty}(\Omega))$ be positive and injective, with $O\subset\mathbb R^d$ open. For any fixed nondegenerate Borel Gaussian law on $H$, almost every one current $f$ makes $p\mapsto N_{\sigma_p}f$ injective on all of $O$. If $r=2d+1$ rows are drawn independently of one another and of $f$ from fixed nondegenerate Borel Gaussian laws on $H$, the same holds for their scalar recorder. No immersion or inverse Lipschitz conclusion is asserted in this $C^1$ statement, and these are full-space Gaussian laws, not laws in a prescribed finite span.

Proof. Exhaust $O^2\setminus\{p=q\}$ by countably many compact parameter sets. The $C^1$ operator family $N(p)-N(q)$ is Lipschitz on each set, with infinite rank by Theorem 22.2. Harrach's Lemma 1 gives a common-current separation on each compact set and hence on their union. Conditional on a good $f$, its nonzero voltage differences on each such set form a compact Lipschitz family of vectors with covering exponent $2d$. Each row's Gaussian scalar variance has a positive lower bound on that family by nondegeneracy and compactness. Independence of the rows gives a uniform small-ball bound of order $t^r$. On events where their norms are bounded, deterministic nets and $r>2d$ rule out a zero scalar recorder; take a countable union over norm bounds and compact parameter sets. The good sets are Borel via these compact minima. This is the qualitative mechanism of ASS Theorem 3.1; Theorem 23.1 supplies the additional compact normalized-family argument for a finite recorder and stability. $\square$

## 24. Attribution and exact scope of the extension

Caro–Rogers **Theorem 1**, p.2, already proves full-data uniqueness for arbitrary positive Lipschitz conductivities on Lipschitz domains in $n\ge3$. Their Proposition 2.5 and equation (19), with the Haberman–Tataru input, supply the distributional CGO machinery here. Brown's energy concentration, in the Brown–García–Zhang appendix identified above, supplies boundary determination. ASS **Proposition 6.5** already uses its compactness argument; their **Proposition 6.7** and **Theorems 3.1/3.2/A.4** supply the closest rank and random-design comparison. The new mathematical step is the simultaneous finite-family distributional limit and its $H^{-1}$ Fourier-slice rigidity, providing the missing arbitrary-$W^{1,\infty}$ rank input. The Lipschitz-domain reduction above checks the trace, zero-extension, boundary-distribution and larger-ball steps explicitly.

Bastian Harrach, *Identifying piecewise polynomial conductivities with a single boundary measurement*, [arXiv:2612.09272v1](https://arxiv.org/pdf/2612.09272v1), **Lemma 1**, supplies the rank-versus-parameter-dimension mechanism; **Lemma 3** already proves both ranks in its piecewise polynomial class, and **Theorem 1/Corollary 1** already give one common generic current with local access in dimensions at least two. Those stronger local/universal quantifiers are Harrach's. An arbitrary Lipschitz contrast need not have the boundary-accessible sign region required by that localized-potential route. The one-current principle, recorder count, compact inverse argument, qualitative finite-dimensional compression and §18's Gaussian confidence mechanism retain their existing credits. Related finite-rank and translation precedents remain credited in §§15/19.

Authorship and evidence are separate. The rank proof is assembled from the original sibling author derivations `lipschitz-cgo-finite-rank-proof.txt`, `lipschitz-boundary-rank-extension.txt` and `lipschitz-domain-rank-extension.txt`. The first has an independent fixed-collar audit; the first two have an independent full smooth-domain audit. Those approvals do not certify a Lipschitz-domain statement. This preparation independently checks that final reduction from the preserved García–Zhang repository PDF Theorem 5.1; it is not a new independent-review seat. The preserved Pro response identified the common-subsequence and distributional-product gap in a naive extension of the bounded-potential proof. It did not supply the rank proof used here; that proof is the separately verified author construction above. Preserve existing manuscript authorship and these source attributions when incorporating the suffix.

The defensible advance is this precise full-boundary rank regularity extension and its fixed-compact-model transfer. There is no assertion of a new full-data uniqueness theorem, a first generic one-current theorem, or a priority guarantee. The results do not assert unrestricted one-current recovery of the infinite-dimensional Lipschitz class, dimension two, partial-boundary recovery by this CGO route, finite-electrode or point-reading equivalence, a universal cutoff, effective conditioning, or a reconstruction algorithm. A compact model is fixed before selecting the recorder spaces; this preserves the earlier alias results, which select a cutoff before constructing an aliased family. These are complete prose mathematical proofs with stated primary inputs, not Lean/kernel proofs or claims of official acceptance.

## 追加锚（本行以下为增补区）
## 25. Bounded tangents at a constant background and small-contrast models

Let $\Omega\subset\mathbb R^n$ be bounded, connected and Lipschitz, $n\ge2$, with access to its entire boundary $\Gamma$. Put $H=L^2_0(\Gamma,dS;\mathbb R)$, with actual surface measure, one total-zero-current constraint and one global boundary-mean voltage gauge, including when $\Gamma$ is disconnected. For real $\sigma\in L^\infty(\Omega)$ with positive essential infimum, $N_\sigma:H\to H$ denotes the actual physical Neumann-to-Dirichlet operator. Its derivative is taken in the $L^\infty$ coefficient norm. No spatial regularity of a direction beyond boundedness is assumed in this section.

**Theorem 25.1 (Infinite physical tangent rank at every positive constant).** For every constant $c>0$ and every nonzero real $h\in L^\infty(\Omega)$,

$$
\operatorname{rank}DN_c[h]=\infty.
$$

Proof. Scaling gives $DN_c[h]=c^{-2}DN_1[h]$, so write $T_h=DN_1[h]$. The variational Neumann equation gives

$$
\langle g,T_hf\rangle_H=-\int_\Omega h\nabla u_f\cdot\nabla u_g,
$$

where $u_f,u_g$ are the harmonic Neumann solutions modulo constants. Complexify this identity bilinearly. For every entire harmonic polynomial $u$, the almost-everywhere normal flux $j_u=\nu\cdot\nabla u$ belongs to $L^\infty(\Gamma)$, has total integral zero by the Lipschitz-domain divergence theorem, and its Neumann solution is $u$ modulo a constant. Extend $h$ by zero to $\widetilde h$ on $\mathbb R^n$, and set $F=\Delta\widetilde h/2\in\mathcal E'(\mathbb R^n)$. For harmonic polynomials $u,v$,

$$
\langle F,uv\rangle
=\frac12\int_{\mathbb R^n}\widetilde h\,\Delta(uv)
=\int_\Omega h\nabla u\cdot\nabla v
=-\langle j_v,T_hj_u\rangle_{\rm bil}.
$$

All distributional pairings with polynomials use a smooth compact cutoff equal to one near $\operatorname{supp}\widetilde h$. In particular the zero extension retains every boundary contribution to $\Delta\widetilde h$. If $T_h$ had finite rank $R$, every matrix of these pairings would have rank at most $R$.

We use exactly the following adapted statement of Alexandrov–Rozenblum, *Finite rank Toeplitz operators: some extensions of D. Luecking's theorem*, [arXiv:0805.2693v1, Theorem 4.1, PDF p.8](https://arxiv.org/pdf/0805.2693v1#page=8): for any compactly supported distribution $F\in\mathcal E'(\mathbb C^m)$, if

$$
\operatorname{rank}[\langle F,z^\alpha\overline z^{\,\beta}\rangle]_{\alpha,\beta\in\mathbb N_0^m}\le R<\infty,
$$

then $\#\operatorname{supp}F\le R$ and $F$ is a finite sum of differential operators applied to point masses. This statement permits distributions of arbitrary finite order and complex sign.

If $n=2m$, identify $\mathbb R^n=\mathbb C^m$. Both $z^\alpha$ and $\overline z^{\,\beta}$ are harmonic, so the preceding flux identity supplies this full moment-matrix rank bound. Thus $\operatorname{supp}\Delta\widetilde h$ lies in a finite set $S$. Weyl's lemma makes $\widetilde h$ harmonic on the connected open set $\mathbb R^n\setminus S$. It vanishes on an exterior open set by compact support, hence everywhere off $S$ by harmonic unique continuation. Since $S$ is null and $\widetilde h$ is bounded, $h=0$ almost everywhere.

For odd $n\ge3$, let $P$ be any orthogonal projection onto a hyperplane $E$, whose dimension $n-1$ is even, and write

$$
h_E(y)=\int_{\mathbb R}\widetilde h(y+te)\,dt,\qquad e\perp E,\quad |e|=1.
$$

A ball containing $\operatorname{supp}\widetilde h$ bounds the fiber lengths, so $h_E\in L^\infty_c(E)$. Testing with pullbacks and a cutoff equal to one near that support gives $P_*F=\Delta_Eh_E/2$. Harmonic polynomials on $E$ pull back to harmonic polynomials on $\mathbb R^n$, so their moment matrices still have rank at most $R$. The even-dimensional argument just proved yields $h_E=0$. Fubini gives $\widehat h_E(\xi)=\widehat{\widetilde h}(\xi)$ for $\xi\in E$. Every real frequency lies in some such hyperplane; Fourier injectivity on $L^1$ yields $h=0$, the desired contradiction. This uses the special structure $F=\Delta\widetilde h/2$. The unrestricted odd-dimensional distributional harmonic-rank theorem is not being invoked: Alexandrov–Rozenblum §5, pp.10–11, restricts its odd-dimensional result to measures. $\square$

**Corollary 25.2 (One actual current for a fixed bounded small-contrast family).** Fix a real subspace $V\subset L^\infty(\Omega)$ of dimension $d\ge1$ and any nested finite-dimensional real subspaces $H_m\subset H$ with dense union, with orthogonal projections $P_m$. Put $r=2d+1$ and $k=r+1$. There exist a finite $m$ and $s>0$ such that

$$
\min_{h\in V,\ \|h\|_\infty=1}s_k(P_mDN_1[h]|_{H_m})\ge s.
$$

Here $s_k$ is the $k$th singular value. To specify an allowed contrast radius, equip $X=H^1(\Omega)/\mathbb R$ with its gradient norm, let $\gamma:X\to H$ be the globally mean-zero trace, and put $C_\Omega=\|\gamma\|^2$. Choose any

$$
0<\delta<\min\{1/2,\ s/(16C_\Omega)\},\qquad
K_\delta=\{v\in V:\|v\|_\infty\le\delta\}.
$$

Fix a positive-definite covariance square root $Q$ on $H_m$, sample one current $f=Qx$ with $x\sim N(0,I_{H_m})$, and independently sample $r$ independent standard Gaussian rows $g_i\in H_m$. All rows record the same physical voltage:

$$
\mathcal T_{f,G}(v)=\big(\langle g_i,N_{1+v}f\rangle_H\big)_{i=1}^r,\qquad v\in K_\delta.
$$

Almost surely there is $b=b(f,G)>0$ such that, simultaneously for every $v,w\in K_\delta$ and $h\in V$,

$$
\|\mathcal T_{f,G}(v)-\mathcal T_{f,G}(w)\|_2\ge b\|v-w\|_\infty,
\qquad
\|D\mathcal T_{f,G}(v)[h]\|_2\ge b\|h\|_\infty.
$$

Moreover $b$ may be chosen with the log-free design-confidence bound

$$
\mathbb P\{b\le\varepsilon\}\le C\varepsilon\quad(0<\varepsilon\le1/2),\qquad
c_\xi=\min\{1/2,\ \xi/\max(1,C)\}\quad(0<\xi<1).
$$

Thus both inequalities hold with the deterministic $b=c_\xi$, uniformly over the family, with probability at least $1-\xi$. The finite $m$, margin $s$, allowed radius and finite $C$ depend on the fixed model and recorder; $C$ also depends on $\delta$ and $Q$. The conductivity loss here is exactly $\|(1+v)-(1+w)\|_\infty$.

Proof. Identify $X$ with its dual by the unit-conductivity energy. For $v\in L^\infty$ let $B_v:X\to X$ represent $\int_\Omega v\nabla u\cdot\nabla w$, so $\|B_v\|\le\|v\|_\infty$. The actual physical map and its derivative are

$$
N_{1+v}=\gamma(I+B_v)^{-1}\gamma^*,\qquad
DN_{1+v}[h]=-\gamma(I+B_v)^{-1}B_h(I+B_v)^{-1}\gamma^*.
$$

The inverse series gives analyticity in the $L^\infty$ unit ball; the compact trace $X\to H$ makes these physical operators compact. The $L^\infty$ unit sphere of $V$ is compact. Theorem 25.1 and singular-value continuity therefore give a positive uniform $k$th singular value on its derivative family. Strong convergence $P_m\to I$ gives norm convergence of $P_mT_hP_m$ to $T_h$, uniformly on that compact family, by compactness of each $T_h$ and a finite operator-norm net. This supplies $m,s$.

The inverse formulas also give, for $\|v\|_\infty\le\delta<1$,

$$
\|DN_{1+v}-DN_1\|_{\mathcal L(L^\infty,\mathcal L(H))}
\le\frac{2C_\Omega\delta}{(1-\delta)^2}<s/2
$$

at the stated radius. Each normalized secant equals

$$
\frac{N_{1+v}-N_{1+w}}{\|v-w\|_\infty}
=\int_0^1DN_{1+w+t(v-w)}
\left[\frac{v-w}{\|v-w\|_\infty}\right]dt.
$$

Convexity of $K_\delta$ makes it, and each unit $V$-tangent, less than $s/2$ from the corresponding $T_h$. Weyl's singular-value inequality thus gives a compressed $k$th singular value at least $s/2$ throughout. This norm comparison controls cancellation along chords.

Let $\mathcal C$ be the operator-norm closure of these normalized secants together with all unit $V$-tangents. It is compact and has covering number $\mathcal N(\mathcal C,\eta)\le M\eta^{-2d}$ for $0<\eta\le1$. Indeed secants and tangents are parametrized by

$$
(v,h,t)\longmapsto\int_0^1DN_{1+v-uth}[h]\,du,
\quad v\in K_\delta,\quad \|h\|_\infty=1,\quad
0\le t\le2\delta,\quad v-th\in K_\delta.
$$

This is a compact parameter set. Bounded first and second coefficient derivatives on a larger positive neighborhood make the map Lipschitz. The unit sphere of a finite-dimensional normed space has covering exponent $d-1$ (use its Lipschitz radial parametrization from a Euclidean sphere), giving $d+(d-1)+1=2d$. This also includes every tangent at $t=0$.

Use the compact matrix-family probability argument of §18, whose hypotheses have now been checked without imposing the spatial assumptions of Theorem 17.1. Explicitly, put $A_m=P_mA|_{H_m}$ and

$$
b=\min_{A\in\mathcal C}\|GA_mQx\|_2.
$$

Uniformly in $A$, $\|A_mQx\|$ dominates $(s/2)s_{\min}(Q)\chi_k$. Conditioning on the one common $x$ gives $\mathbb P\{\|GA_mQx\|\le t\}\le C_0t^r$, since

$$
\mathbb E\chi_k^{-r}=2^{-r/2}\frac{\Gamma((k-r)/2)}{\Gamma(k/2)}<\infty.
$$

For completeness, stack $z=(x,\operatorname{vec}G)$ in dimension $D=(r+1)\dim H_m$. The identity $e^{\|z\|^2/4}d\gamma_{I_D}=2^{D/2}d\gamma_{2I_D}$ yields the weighted small-ball bound $2^{D/2}C_0(t/2)^r$, because inflating both Gaussian factors doubles their product. On the shell $2^{j-1}<\|z\|\le2^j$ the map $A\mapsto GA_mQx$ has Lipschitz constant at most $\beta4^j$, where $\beta=\max(1,\|Q\|)$. A deterministic $\varepsilon/(\beta4^j)$-net has at most $M\beta^{2d}4^{2dj}\varepsilon^{-2d}$ centers. The weighted bound makes each shell's contribution at most a constant times

$$
\varepsilon^{r-2d}4^{2dj}e^{-4^{j-2}}.
$$

The series converges; the ball $\|z\|\le1$ contributes $O(\varepsilon^{r-2d})$ by the ordinary small-ball bound. Since $r-2d=1$, this proves the linear tail, almost-sure positivity and the stated confidence modulus. These nets are deterministic; no independence of shell and small-ball events is assumed. Finally $g_i\in H_m$ implies $\langle g_i,P_mN_{1+v}f\rangle=\langle g_i,N_{1+v}f\rangle$: these are measurements of the original PDE. $\square$

The rank input is a direct application of Alexandrov–Rozenblum 4.1; its even-dimensional harmonic reduction and projection ideas are antecedents in their §5. The author derivation `rough-tangent-constant-conductivity.txt` and the independent `single-current-rough-tangent-audit/audit.txt` supply the present bounded-direction application and its checked physical formulation. Brown's energy concentration, as reformulated in the Brown–García–Zhang appendix ([DOI 10.1088/0266-5611/32/11/115015](https://doi.org/10.1088/0266-5611/32/11/115015), repository PDF Theorem 5.1, p.19; journal Theorem A.1), concerns continuous coefficients and continuous test weights. Its boundary-trace argument in §22 does not furnish traces for arbitrary $L^\infty$ directions; the polynomial-flux proof above needs none.

Alberti–Sanna–Santacesaria [arXiv:2612.13517v1, §1.4, Proposition 6.7(ii), Theorems 3.1/3.2 and A.4](https://arxiv.org/pdf/2612.13517v1) already supplies derivative rank for $W^{2,\infty}$ backgrounds and directions in $n\ge3$ on $C^{1,1}$ domains, and the one-current/$2d+1$-row compact inverse principle. APSS Proposition 5.1, Lemma 5.2 and Proposition 5.3 and ASS Lemma A.2 supply analytic, compact-family and truncation antecedents; the log-free confidence proof is the existing §18 argument. Harrach's piecewise-polynomial/local-access scope remains credited in §19. The extension here is arbitrary bounded tangents at constants in every $n\ge2$ and their fixed-model small-contrast consequence. Only the selected finite rank margin persists in that neighborhood: infinite rank at nonconstant rough backgrounds, a radius or cutoff uniform over all $V$, recovery of an infinite-dimensional bounded class, and partial-boundary or finite-electrode equivalence are not asserted. Retain the existing manuscript authorship; §§22–24 belong to the separate publication.

## 追加锚（本行以下为增补区）
## 26. Actual partial-boundary Neumann rank through a common exterior

Retain the bounded connected Lipschitz domain $\Omega\subset\mathbb R^n$, $n\ge3$, and the full physical Neumann operator $N_\alpha$ of §22. Let $\Gamma_0\subset\Gamma=\partial\Omega$ be nonempty and relatively open, and let $K\Subset\Omega$ be compact with $\Omega\setminus K$ connected. No regularity of $K$ or its boundary is required. With actual surface measure, set

$$
H=L^2_0(\Gamma;\mathbb R),\qquad H_0=L^2_0(\Gamma_0;\mathbb R),\qquad
E:H_0\longrightarrow H,\quad Eg=\begin{cases}g&\text{on }\Gamma_0,\\0&\text{elsewhere.}\end{cases}
$$

Here $0$ means one total integral constraint. The isometry $E$ has adjoint

$$
E^*z=z|_{\Gamma_0}-\frac1{|\Gamma_0|}\int_{\Gamma_0}z\,dS.
$$

For real uniformly positive $\alpha\in W^{1,\infty}(\Omega)$, let $u_\alpha^f\in V=H^1(\Omega)/\mathbb R$ solve

$$
\int_\Omega\alpha\nabla u_\alpha^f\cdot\nabla w
=\int_\Gamma f\,\operatorname{Tr}w\,dS\quad(w\in V).
$$

The actual patch experiment applies $Eg$, has zero current off $\Gamma_0$, and records its trace on $\Gamma_0$ with the single patch average removed. Thus its physical operator is exactly

$$
N_\alpha^0=E^*N_\alpha E:H_0\longrightarrow H_0. \tag{26.1}
$$

This definition uses the Neumann energy solution, rather than an inverse of a restricted Dirichlet map. Even for disconnected $\Gamma$ or $\Gamma_0$, there is one current constraint and one voltage gauge.

**Lemma 26.1 (Gradient closure on an arbitrary compact set).** For each such $\alpha$,

$$
\overline{\{\nabla u_\alpha^{Eg}|_K:g\in H_0\}}^{\,L^2(K;\mathbb R^n)}
=\overline{\{\nabla u_\alpha^f|_K:f\in H\}}^{\,L^2(K;\mathbb R^n)}. \tag{26.2}
$$

Proof. If $a\in L^2(K;\mathbb R^n)$ annihilates the left-hand set, coercivity on $V$ gives $v\in V$ with the adjoint load

$$
\int_\Omega\alpha\nabla v\cdot\nabla w=\int_K a\cdot\nabla w\quad(w\in V). \tag{26.3}
$$

The load is bounded by $\|a\|_{L^2(K)}\|\nabla w\|_{L^2(\Omega)}$, so no Poincaré inequality on $K$ is needed. Testing with $u_\alpha^f$ gives $\int_K a\cdot\nabla u_\alpha^f=\int_\Gamma f\operatorname{Tr}v\,dS$. For $f=Eg$, annihilation therefore says that $\operatorname{Tr}v$ is a single constant on all of $\Gamma_0$. Subtract that constant. Choose a boundary ball disjoint from $K$ whose boundary patch lies in $\Gamma_0$. Extend $\alpha$ positively and Lipschitz continuously across that patch, and extend $v$ by zero outside $\Omega$ in the ball. The zero trace makes this extension $H^1$; (26.3), tested with restrictions of compactly supported smooth functions in the ball, gives the homogeneous divergence equation across the patch because its right-hand side is zero. This also supplies the weak zero conormal condition without a pointwise normal derivative. Interior weak unique continuation for uniformly elliptic Lipschitz leading coefficients [Garofalo–Lin, *CPAM* 40 (1987), 347–366, DOI 10.1002/cpa.3160400305] makes the extension vanish in the ball. The same principle and connectedness propagate zero throughout $\Omega\setminus K$. Since $K\Subset\Omega$, $\operatorname{Tr}v=0$ on the whole boundary. The identity above now shows that $a$ annihilates every global gradient restriction. Equality of annihilators proves (26.2). $\square$

Only the closures of these globally defined solution gradients are equated; no density among arbitrary functions or arbitrary solutions on $K$ is asserted, and approximating current norms need not be bounded. Integrals remain over $K$ itself. In particular, for irregular open $U$, support in $\overline U$ does not justify replacing $\int_{\overline U}$ by $\int_U$: $\overline U\setminus U$ can have positive volume. The adjoint load (26.3) avoids that error without imposing a Lipschitz interior set or shrinking the support class.

**Theorem 26.2 (Exact physical rank transfer).** Suppose real uniformly positive $\sigma,\tau\in W^{1,\infty}(\Omega)$ agree a.e. on $\Omega\setminus K$. Then

$$
\operatorname{rank}(N_\sigma^0-N_\tau^0)=\operatorname{rank}(N_\sigma-N_\tau). \tag{26.4}
$$

For every real $h\in W^{1,\infty}(\Omega)$ vanishing a.e. on $\Omega\setminus K$,

$$
\operatorname{rank}DN_\sigma^0[h]=\operatorname{rank}DN_\sigma[h]. \tag{26.5}
$$

Equality means the same finite integer whenever either rank is finite, and otherwise both ranks are infinite.

Proof. Symmetry of the Neumann equations gives, for $f,g\in H$,

$$
\langle g,(N_\sigma-N_\tau)f\rangle_H
=\int_K(\tau-\sigma)\nabla u_\sigma^f\cdot\nabla u_\tau^g,\qquad
\langle g,DN_\sigma[h]f\rangle_H
=-\int_K h\nabla u_\sigma^f\cdot\nabla u_\sigma^g. \tag{26.6}
$$

For patch currents the same formulas with $Ef,Eg$ represent (26.1) and its derivative; voltage constants pair to zero. Compression by $E,E^*$ bounds each local rank by its full rank. Conversely, assume a local rank is at most a finite $r$. Given arbitrary finite lists of full currents, use (26.2) to approximate their gradients on $K$ separately at each required background by patch-current gradients. If $a_j\to a$, $b_j\to b$ in $L^2(K)$, then

$$
\|a_j\cdot b_j-a\cdot b\|_1
\le\|a_j-a\|_2\|b_j\|_2+\|a\|_2\|b_j-b\|_2\longrightarrow0.
$$

The bounded contrast or direction in (26.6) preserves convergence. Hence every full bilinear matrix is an entrywise limit of local matrices of rank at most $r$, so all its $(r+1)$-minors vanish. This implies full operator rank at most $r$: $r+1$ independent image vectors would admit $r+1$ bounded separating evaluations and a nonsingular such matrix. Together with compression this proves the exact finite-rank equalities and excludes one finite rank and one infinite rank. $\square$

**Corollary 26.3 (Local Lipschitz secants and tangents).** Under these same support and exterior hypotheses, $N_\sigma^0-N_\tau^0$ has infinite rank whenever $\sigma\ne\tau$, and $DN_\sigma^0[h]$ has infinite rank whenever $h\ne0$. This is Theorem 22.2 combined with Theorem 26.2. The full-domain theorem is used as already established; the transfer itself uses unique continuation and finite minors, with no additional CGO argument. Connectedness of $\Omega$ alone does not replace connectedness of its accessible exterior $\Omega\setminus K$.

## 27. One patch-supported current and a finite common recorder

**Theorem 27.1 (Fixed compact models with a common exterior).** Let $O\subset\mathbb R^d$ be open, $d\ge1$, and let $\mathsf P\subset O$ be nonempty and compact. Suppose

$$
\sigma\in C^2(O;W^{1,\infty}(\Omega)),\qquad p\longmapsto\sigma_p,
$$

is injective, has injective differential everywhere, and satisfies $\operatorname*{ess\,inf}_\Omega\sigma_p>0$ at every parameter. Require a single background $\sigma_{\rm ext}$ with $\sigma_p=\sigma_{\rm ext}$ a.e. on $\Omega\setminus K$ for every $p\in O$, with the same spatial $K$ and $\Gamma_0$ as in §26. Let $H_{0,m}\subset H_0$ be any nested finite-dimensional real subspaces with dense union, and $P_m$ their orthogonal projections. There is an adequate $m_0$, depending on this fixed model, $\mathsf P$ and exhaustion, such that for every $m\ge m_0$, with $r=2d+1$, Lebesgue-almost every joint design $(f,g_1,\ldots,g_r)\in H_{0,m}^{r+1}$ has a constant $b>0$ for which

$$
T_{f,G}(p)=\big(\langle g_i,N_{\sigma_p}^0f\rangle_{H_0}\big)_{i=1}^r,
$$

$$
\|T_{f,G}(p)-T_{f,G}(q)\|_2\ge b|p-q|,\qquad
\|DT_{f,G}(p)[v]\|_2\ge b|v| \tag{27.1}
$$

for all $p,q\in\mathsf P$ and $v\in\mathbb R^d$. The good designs form an open dense conull set. All rows act on the same physical voltage produced by the one actual applied current $Ef$, which is zero a.e. off $\Gamma_0$. In fact

$$
\langle g_i,N_{\sigma_p}^0f\rangle_{H_0}
=\int_{\Gamma_0}g_i\operatorname{Tr}u_{\sigma_p}^{Ef}\,dS.
$$

For the independent Gaussian design of Corollary 23.2 in an orthonormal basis of this adequate $H_{0,m}$—$f=Qx$ with $Q$ positive definite, $x$ standard Gaussian, and all row coordinates independent standard Gaussians, independent of $x$—one may choose $b=b(f,G)$ with

$$
\mathbb P\{b(f,G)\le\varepsilon\}\le C\varepsilon\quad(0<\varepsilon\le1/2), \tag{27.2}
$$

where $C<\infty$ depends on the fixed model, compact set, span and covariance. There is also a deterministic $L_{\mathsf P}<\infty$ with $\|\sigma_p-\sigma_q\|_{W^{1,\infty}}\le L_{\mathsf P}|p-q|$ on $\mathsf P$, giving the coefficient inverse bound $\|\sigma_p-\sigma_q\|_{W^{1,\infty}}\le(L_{\mathsf P}/b)\|T(p)-T(q)\|_2$.

Proof. The variational inverse from Theorem 23.1 and bounded $E,E^*$ show that $N^0(p)=E^*N_{\sigma_p}E$ is $C^2$ into compact operators on $H_0$. The common-exterior condition on the open parameter set also makes every $D\sigma_p[v]$ vanish a.e. off $K$. Injectivity and immersion therefore give infinite rank for every nontrivial local secant and parameter tangent by Corollary 26.3.

As in Theorem 23.1, form the operator-norm compact family

$$
\mathcal C_0=\overline{\{(N^0(p)-N^0(q))/|p-q|:p,q\in\mathsf P,\ p\ne q\}}
\ \cup\ \{DN^0(p)[v]:p\in\mathsf P,\ |v|=1\}.
$$

A limit of normalized secants is an actual secant or a unit parameter tangent, so every member has infinite rank. Consequently $\min_{A\in\mathcal C_0}s_k(A)>0$ for every fixed finite $k$, and $P_mAP_m\to A$ uniformly on $\mathcal C_0$. Choose $k=2d+2$ and an adequate $m_0$ preserving this singular margin. The near-pair parameterization by $(p,v,t)$ and the $C^2$ bounds give the same covering exponent $2d$ as in Theorem 23.1. Its finite-dimensional recorder proof and Corollary 23.2 now apply on $H_0$, with

$$
b(f,G)=\min_{A\in\mathcal C_0}\|G P_m A f\|_2,
\qquad Gz=(\langle g_i,z\rangle)_{i=1}^r.
$$

They give (27.1), (27.2) and the open dense conull good set. The compact-neighborhood argument of Theorem 23.1 supplies $L_{\mathsf P}$. The adequate span and deterministic confidence constants depend on the fixed compact model and are selected before sampling; $b(f,G)$ depends on the sampled design. $\square$

The antecedents and quantifiers matter. The adjoint/Hahn–Banach/unique-continuation method is classical; Rüland–Salo, *Quantitative Runge Approximation and Inverse Problems*, [arXiv:1708.06307v1](https://arxiv.org/pdf/1708.06307v1), Theorem 1 and §2, present the partial Dirichlet version, rather than the compact-$K$ Neumann gradient statement proved here. Alessandrini–Kim, *Single-logarithmic stability for the Calderón problem with local data*, [arXiv:1202.5485v1](https://arxiv.org/pdf/1202.5485v1), Theorems 2.5/3.1, give known-exterior local DtN stability/transfer for $W^{2,\infty}$ coefficients. Harrach–Ullrich, *SIAM J. Math. Anal.* 45 (2013), 3382–3403, [§4.3](https://arxiv.org/pdf/1812.05300v1), already use the actual patch Neumann experiment. Harrach, *Inverse Problems* 35 (2019), 024005, [Theorems 2.3/2.4](https://arxiv.org/pdf/1808.04737v3), gives local stability and finite Galerkin compression for fixed piecewise analytic classes using multiple currents.

Alberti–Sanna–Santacesaria, [arXiv:2612.13517v1](https://arxiv.org/pdf/2612.13517v1), Proposition 6.7 and Theorems 3.1/3.2/A.4, retain credit for their rank and random single-experiment framework and the $2d+1$ recorder count. Harrach, [arXiv:2612.09272v1](https://arxiv.org/pdf/2612.09272v1), Lemmas 1/3 and Theorem 1/Corollary 1, already proves local secant and tangent infinite rank and one generic local current for the entire piecewise polynomial class in $n\ge2$, with stronger universal quantifiers in that different class. Here the input is the arbitrary-$W^{1,\infty}$ full-domain Theorem 22.2, and the conclusion is its common-exterior local rank transfer and fixed-compact-model recorder. The local author derivation is `local-current-rank-transfer.txt`; the compact-$K$ adjoint-load repair was independently supplied in `local-current-rank-audit/audit.txt` and adopted in the corrected derivation. The present incorporation does not add an independent review of the full-domain proof.

These are finite-dimensional local profiles, not a prescribed full-boundary spectral cutoff, point readings or a finite-electrode model. Rank transfer supplies no quantitative Runge bound, computable adequate span or numerical conditioning constant. No universal current for the infinite-dimensional Lipschitz class, varying-exterior partial-boundary theorem, dimension-two extension or priority guarantee is asserted. Fixed-exterior local uniqueness is included in Corollary 26.3; general unknown-exterior local uniqueness is outside this proof. The result uses no bounded-tangent extension from §25 and asserts prose mathematics rather than Lean/kernel verification or official acceptance.

## 追加锚（本行以下为增补区）
