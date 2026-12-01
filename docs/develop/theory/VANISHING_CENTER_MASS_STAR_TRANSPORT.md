# Logarithmic-mean transport on a star with vanishing center mass

An independently reviewed proof for a fixed finite star. As the center's physical mass $\varepsilon$ decreases to zero, its unrestricted transport distance has the sharp scale $\sqrt{\varepsilon\log(1/\varepsilon)}$. The rescaled distance converges uniformly on the closed probability simplex. The electrical Kron graph with matched endpoint densities and the star with harmonicity imposed throughout both have positive distance limits between distinct positive leaf profiles.

## 1. Physical normalization and static Kron reduction

Consider a star with $n\ge1$ leaves of masses $m_i>0$ and edge conductances $c_i>0$. The center has mass $\varepsilon>0$. Write $C=\sum_i c_i$, $r_i=c_i/C$, and $H(u)=\sum_i r_i u_i$. Eliminating the center from the electrical law sets its potential to $H(u)$. Substitution in the leaf currents gives the Kron conductances $\bar c_{ij}=c_i c_j/C$ for $i\ne j$. This is the Schur complement of the center block $C$ in the electrical Laplacian. [Dörfler and Bullo, §2.1](https://arxiv.org/abs/1102.2950)

For physical vertex masses $m_v$, a probability $P$ has density $u_v=P_v/m_v$. On an edge $ij$ the mobility is $c_{ij}\Lambda(u_i,u_j)$, with $\Lambda(a,b)=(a-b)/(\log a-\log b)$ for distinct positive arguments and $\Lambda(a,a)=a$. The extension to nonnegative arguments is zero when either argument is zero. The formula $\Lambda(a,b)=\int_0^1 a^{1-s}b^s\,ds$ gives monotonicity and positive homogeneity, including at the boundary. In all actions a squared velocity or current divided by zero costs zero when its numerator is zero and $+\infty$ otherwise.

Orient each edge once and use the sign convention $\operatorname{div}j=\dot P$. The action minimizes the sum of squared edge currents divided by mobilities at the prescribed divergence and integrates over a unit-time absolutely continuous probability path. The squared distance is the infimum of these integrated actions. In the reversible Markov-chain normalization, put $S=\sum_v m_v$, $\pi_v=m_v/S$ and take rates $c_{ij}/m_i$ with reversible measure $\pi$. The relative density is $Su_i$ and the reversible edge weight is $c_{ij}/S$. Their logarithmic-mean mobility is exactly $c_{ij}\Lambda(u_i,u_j)$. A sufficiently small time step realizes the rates as a discrete kernel with the corresponding overall time normalization. On each edge the current formulation is obtained by multiplying the antisymmetric edge field by its mobility. The two orientations in the reversible-chain action cancel its factor $1/2$. [Maas, §1 and Lemma 3.6](https://arxiv.org/abs/1102.5238v2) · [Erbar and Maas, Definition 2.3 and Lemma 2.9](https://arxiv.org/abs/1111.2687v2)

**Proposition 1.1 (Same-density static action order).** At any positive leaf density $u$ with center density $H(u)$, fix a balanced mass velocity $v$ on the leaves and prescribe center velocity zero. The star instantaneous action is at most the Kron instantaneous action at the same leaf densities. The corresponding equality of entropy currents is
$\operatorname{div}j_{\log u}=K_c u$ on the leaves, where $K_c$ is the electrical Kron Laplacian and the full star uses $\log H(u)$ at the center.

To prove the order, for $s\ge0$ use shifted star conductances $d_i^s=c_i(u_i+s)(H(u)+s)$. Their sum is $C(H(u)+s)^2$, so their Schur complement has off-diagonal conductances $\bar c_{ij}(u_i+s)(u_j+s)$. For any positive conductances the minimum of $\sum j_e^2/d_e$ at balanced divergence is the inverse Laplacian form on the balanced space. Indeed, the potential current is feasible and orthogonal in that quadratic form to each divergence-free variation, by summation by parts. On the star the potential has zero divergence at the center and the form equals that of the shifted Schur complement. The star current is uniquely given by $v$, independently of $s$. Thus its shifted cost is at most the shifted cost of any fixed reduced current of divergence $v$. Integrate the comparison using
$\Lambda(a,b)^{-1}=\int_0^\infty ((a+s)(b+s))^{-1}\,ds$, which follows by partial fractions and the diagonal integral. Taking the infimum over reduced currents proves the claim. For the entropy current use $\Lambda(a,b)(\log a-\log b)=a-b$ on each edge, and electrical harmonicity at the center.

In leaf probability coordinates write $p_i=P_i$ and $z=P_H=1-\sum_i p_i$. The closed simplex is $\Delta=\{p_i\ge0,\ \sum_i p_i\le1\}$. Put $|v|_c^2=\sum_i v_i^2/c_i$ and denote its inner product by $\langle\,\cdot,\cdot\,\rangle_c$. With edges oriented from leaves to center, the star current is $\dot p_i$ on edge $iH$ and has center divergence $-\sum_i\dot p_i$. Thus the physical squared speed is $\sum_i\dot p_i^2/[c_i\Lambda(p_i/m_i,z/\varepsilon)]$. Write $d_\varepsilon^{\rm star}$ for the resulting distance.

## 2. Sharp limit on the closed simplex

**Theorem 2.1 (Uniform convergence and exact-endpoint recovery).** For any $x_\varepsilon,y_\varepsilon\in\Delta$ with $x_\varepsilon\to x$ and $y_\varepsilon\to y$,

$$
\lim_{\varepsilon\downarrow0}
 \frac{d_\varepsilon^{\rm star}(x_\varepsilon,y_\varepsilon)}
      {\sqrt{\varepsilon\log(1/\varepsilon)}}=D(x,y),\qquad
D(x,y)^2=\min_{\substack{p\in AC([0,1];\Delta)\\p(0)=x,\ p(1)=y}}
 E_0(p),\qquad E_0(p)=\int_0^1\frac{|\dot p|_c^2}{z(p)}\,dt .
$$

Here $D$ is a finite continuous metric with $D(x,y)\ge |x-y|_c$. The quotient uses the stated zero-denominator convention. The convergence of $d_\varepsilon^{\rm star}/\sqrt{\varepsilon\log(1/\varepsilon)}$ to $D$ is uniform on $\Delta\times\Delta$. Each finite-action limiting path admits recovery paths with the exact moving endpoints and positive masses on the open time interval. With positive endpoints the physical distance equals the infimum over paths positive on the entire interval. In particular, if $x\ne y$, for each $0<\eta<D(x,y)$ and all sufficiently small $\varepsilon$ the physical distance lies between $(D(x,y)-\eta)\sqrt{\varepsilon\log(1/\varepsilon)}$ and $(D(x,y)+\eta)\sqrt{\varepsilon\log(1/\varepsilon)}$.

**Proof of Theorem 2.1.** For either action its metric speed is the square root of the action density. The infimum of lengths equals the square root of the infimum of energies. One inequality is Cauchy–Schwarz. For a finite-length absolutely continuous curve of speed $v_g$ and length $\ell$, use the time variable $s(t)=\int_0^t(v_g+\eta)\,dr/(\ell+\eta)$, with $\eta>0$. This is an absolutely continuous increasing bijection with Lipschitz inverse. The new energy is $(\ell+\eta)\int_0^1 v_g^2/(v_g+\eta)\,dt\le(\ell+\eta)\ell$ by the chain rule and change of variables. Let $\eta\downarrow0$. This also applies at zero mobility and preserves the positive path class. The same argument applies to the effective squared speeds below, which are homogeneous of degree two in the velocity.

For $0<\varepsilon<1$ set $L=\log(1/\varepsilon)$, $b_{i,\varepsilon}(p)=\varepsilon L\Lambda(p_i/m_i,z/\varepsilon)$, and $E_\varepsilon(p)=\int_0^1\sum_i\dot p_i^2/(c_i b_{i,\varepsilon}(p))\,dt$. Its infimum is the squared rescaled distance. Put $M=\max(1,\max_i m_i^{-1})$, $\sigma=e^{-\sqrt L}$, and $\beta=(1-L^{-1/2}-(\log M)/L)^{-1}$. For small $\varepsilon$, $\beta>0$ and $\beta\to1$. On $z\ge\sigma$, monotonicity and the explicit mean give
$b_{i,\varepsilon}(p)\le L(z-\varepsilon M)/(L+\log z-\log M)\le\beta z$, since $z/\varepsilon>M$. Below $\sigma$, monotonicity bounds the mobility by $\beta\sigma$. In particular,

$$
 b_{i,\varepsilon}(p)\le \beta(z+\sigma)\qquad(p\in\Delta).
$$

Bounded scaled action gives a uniform $L^2$ bound on $\dot p$ since $z\le1$. Cauchy–Schwarz gives uniform $1/2$-Hölder continuity, and compactness of $\Delta$ gives a uniformly convergent subsequence by Arzelà–Ascoli. The derivatives converge weakly in $L^2$ along a subsequence. Testing against smooth functions identifies their weak limit with the distributional derivative of the uniform limit, which lies in $AC([0,1];\Delta)$ and retains the limiting endpoints.

For uniform convergence $p_\varepsilon\to p$, take a subsequence attaining a finite $\liminf E_\varepsilon(p_\varepsilon)$ and apply that derivative bound. For fixed $\eta>0$, the mobility estimate yields
$E_\varepsilon(p_\varepsilon)\ge\beta^{-1}\int|\dot p_\varepsilon|_c^2/(z(p_\varepsilon)+\sigma+\eta)\,dt$. The inverse square roots of the regularized denominators converge uniformly, so the weighted derivatives converge weakly in $L^2$. Weak lower semicontinuity followed by monotone convergence as $\eta\downarrow0$ gives $\liminf E_\varepsilon(p_\varepsilon)\ge E_0(p)$. The same regularization proves lower semicontinuity of $E_0$ for bounded-action sequences, using its direct derivative bound from $z\le1$.

For recovery, choose a fixed interior point $q$ and put $z_q=z(q)>0$. On positive states the exact mobility is

$$
 b_{i,\varepsilon}(p)=
 \frac{z-\varepsilon p_i/m_i}{1+(\log z-\log(p_i/m_i))/L}
$$

with its continuous value at a vanishing denominator. Thus $b_{i,\varepsilon}(q)\ge \kappa=z_q/2$ for each $i$ and small $\varepsilon$. When each mass in $(p,z)$ dominates the corresponding mass of $\alpha(q,z_q)$, homogeneity and monotonicity give $b_{i,\varepsilon}(p)\ge\kappa\alpha$. In particular the arc $p(r)=(1-r)x+rq$ for $0\le r\le\delta$ has length at most $2|q-x|_c\sqrt{\delta/\kappa}$, by integration of $(\kappa r)^{-1/2}$. The analogous estimate for $E_0$ uses $\kappa=z_q$.

Given a finite-action limiting curve $p$ with endpoints $x,y$, put $\delta=\max\{1/L,|x_\varepsilon-x|_c,|y_\varepsilon-y|_c\}$, $\tau=\sqrt{\delta}$, and $p^\delta=(1-\delta)p+\delta q$. Traverse $p^\delta$ at linearly rescaled time on $[\tau,1-\tau]$. Each mass there is at least its corresponding mass in $q$ divided by $L$. The exact formula gives $b_{i,\varepsilon}/z=1+O(\log L/L)$ uniformly on this set since $|\log z-\log(p_i/m_i)|=O(\log L)$ and $\varepsilon(p_i/m_i)/z=O(\varepsilon L)$. Also $E_0(p^\delta)\le(1-\delta)E_0(p)$ by its scaled derivative and increased denominator relative to $(1-\delta)z(p)$. At $z(p)=0$ finite action gives $\dot p=0$ almost everywhere. The middle energy therefore has upper limit at most $E_0(p)$ after the time factor $(1-2\tau)^{-1}$.

Join $x_\varepsilon$ to $x^\delta=(1-\delta)x+\delta q$ in time $\tau$ along $(1-s)x_\varepsilon+s x^\delta$ with $s=(t/\tau)^2$. Each mass is bounded below by $s\delta$ times its $q$ mass. The connector energy is at most $4|x^\delta-x_\varepsilon|_c^2/(\kappa\delta\tau)$ since $\dot s^2/s=4/\tau^2$ for $t>0$. The displacement is $O(\delta)$ and the cost is $O(\sqrt\delta)$. The exit uses the reversed connector at $y$. The concatenated paths converge uniformly, with the stated positivity and exact endpoints. Their derivatives give exactly feasible currents. For fixed $\varepsilon$, the same mixing argument uses $\kappa=\min_i b_{i,\varepsilon}(q)>0$ and $b_{i,\varepsilon}(p^\delta)\ge(1-\delta)b_{i,\varepsilon}(p)$. For fixed positive endpoints this gives the equality of infima with the entirely positive path class.

Arcs through $q$ give finite distances. For any fixed $\varepsilon$ the arc bound uses the positive mobility at $q$. The length formula gives symmetry and the triangle inequality, and $D(x,y)\ge |x-y|_c$ follows from $z\le1$. Compactness and lower semicontinuity give attainment of $D^2$. Recover a minimizer for the distance upper bound. For the lower bound take asymptotically minimizing scaled actions, bounded by the upper bound, and apply compactness and the lower bound to their limit. This proves convergence at moving endpoints.

To see continuity of $D$, join $x,y$ to their mixtures with $q$ as above and connect the mixtures by a straight segment with $z\ge\delta z_q$. The two arcs cost $O(\sqrt\delta)$ in length, uniformly in the endpoints. The middle length is at most $|x-y|_c/\sqrt{\delta z_q}$. Take $\delta=|x-y|_c$ for small positive separation. The triangle inequality then gives joint continuity. If convergence were not uniform, a sequence of endpoint pairs with error bounded away from zero would have a convergent subsequence by compactness. The moving-endpoint limit and joint continuity contradict that error.

## 3. The coefficient on the zero-center-mass face

**Theorem 3.1 (Cycloid coefficient and strict separation).** Let $x,y$ be distinct points of the face $z=0$, write $d=|y-x|_c$, $\rho=d/(2\pi)$, $e=(y-x)/d$, and set $\lambda(\theta)=(\theta-\sin\theta)/(2\pi)$. Then $D(x,y)^2\ge 4\pi d/\sqrt C$. Equality holds exactly when the displayed cycloid is feasible for $0\le\theta\le2\pi$.

$$
\begin{aligned}
p_i(\theta)&=(1-\lambda(\theta))x_i+\lambda(\theta)y_i
       -(c_i/\sqrt C)\rho(1-\cos\theta),\\
z(\theta)&=\sqrt C\,\rho(1-\cos\theta).
\end{aligned}
$$

Feasibility is equivalent to $p_i(\theta_i)\ge0$ for every $i$, where $\theta_i\in(0,2\pi)$ uniquely solves $\cot(\theta_i/2)=(y_i-x_i)\sqrt C/(c_i d)$. In particular $\min(x_i,y_i)\ge c_i d/(\pi\sqrt C)$ for all $i$ suffices and holds for nearby distinct endpoints around any fixed strictly positive face point. If the cycloid is infeasible then $D(x,y)>2\sqrt\pi\,C^{-1/4}\sqrt d$.

**Proof of Theorem 3.1.** In the weighted inner product, $-c/\sqrt C$ is the inward unit normal for $c=(c_i)_i$. Write $h=z/\sqrt C$ and $s=p+(c/\sqrt C)h$ on the face hyperplane $\sum_i s_i=1$. The orthogonal splitting gives $|\dot p|_c^2=|\dot s|_c^2+\dot h^2$. The limiting length is $C^{-1/4}$ times the integral of $\sqrt{(|\dot s|_c^2+\dot h^2)/h}$. Relax the leaf inequalities and allow the entire half-space $h\ge0$. A finite-length curve of maximum height $A$ has $A>0$ for distinct face endpoints. At $h>0$, Cauchy–Schwarz gives

$$
 \sqrt{\frac{|\dot s|_c^2+\dot h^2}{h}}\ \ge\
 \frac{\langle e,\dot s\rangle_c}{\sqrt A}
        +\sqrt{1/h-1/A}\,|\dot h|.
$$

At $h=0$ the velocities vanish almost everywhere by finite length. The first term integrates to $d/\sqrt A$. Split at a time of maximum height. Each traversal contributes at least $\int_0^A\sqrt{1/h-1/A}\,dh=\pi\sqrt A/2$, for a total of $\pi\sqrt A$. This follows by applying the chain rule to antiderivatives of bounded truncations and then monotone convergence. The integral itself follows by $h=A\sin^2\phi$. The length is therefore at least $C^{-1/4}(d/\sqrt A+\pi\sqrt A)\ge 2\sqrt\pi\,C^{-1/4}\sqrt d$, with optimal $A=d/\pi$.

The half-space cycloid is $s=x+\rho(\theta-\sin\theta)e$, $h=\rho(1-\cos\theta)$. It has $A=2\rho$ and $|ds/d\theta|_c^2+(dh/d\theta)^2=2\rho h$. Its length attains the lower bound, and linear $\theta$ in time gives finite action. Returning to the leaf coordinates yields the claimed formula and gives $\sum_i p_i+z=1$. For $a_i=(y_i-x_i)/(2\pi)$ and $b_i=(c_i/\sqrt C)\rho>0$, the derivative of $p_i$ is $2\sin^2(\theta/2)(a_i-b_i\cot(\theta/2))$. Because the cotangent decreases strictly, it changes sign from negative to positive just once. The criterion follows by evaluating the minimum per coordinate. The sufficient condition follows by bounding the subtraction by $2b_i$. For example, at three unit-conductance leaves take $x=((1-\omega-t)/2,(1-\omega+t)/2,\omega)$ and $y$ obtained by exchanging the first two entries. When $0<t<1-\omega$ and $0<\omega<\sqrt{2}\,t/(\pi\sqrt3)$, both endpoints are positive on the face but the third coordinate becomes negative at the apex.

For strictness, equality in the length bound forces $A=d/\pi$. Equality in the vertical bound forces monotone ascent and descent, since the weight is positive on $0<h<A$ and $\dot h=0$ almost everywhere on the level sets $h=0,A$. Equality in Cauchy–Schwarz gives $\dot s=\dot X e$ with $\dot X\ge0$ and $\dot X=\sqrt{h/(A-h)}\,|\dot h|$ on $0<h<A$. On both the ascent and descent, integrating this derivative gives $\int_0^A\sqrt{h/(A-h)}\,dh=\pi A/2$, again using truncated antiderivatives and monotone convergence. These contributions already account for the full displacement $d$, so there is no horizontal displacement at the apex level. Integrating up to every intermediate height gives the cycloid image above, by substituting $h=(A/2)(1-\cos\theta)$. Since $D^2$ is attained, equality would force this image to lie in $\Delta$. An infeasible cycloid therefore gives strict separation.

## 4. Matched endpoints and comparison distances

**Theorem 4.1 (Different limits with exactly matched leaf densities).** Let $n\ge2$ and let $f^a,f^b$ be distinct positive leaf profiles after normalization by $\sum_i m_i f_i^k=1$ for $k=a,b$. Set $x_i=m_i f_i^a$ and $y_i=m_i f_i^b$. The moving endpoint densities and probabilities are given by the following identities.

$$
\begin{aligned}
u_i^{k,\varepsilon}&=\frac{f_i^k}{1+\varepsilon H(f^k)},&
u_H^{k,\varepsilon}&=H(u^{k,\varepsilon}),\\
p_i^{k,\varepsilon}&=m_i u_i^{k,\varepsilon},&
z^{k,\varepsilon}&=\varepsilon H(u^{k,\varepsilon}),\\
m_i^\varepsilon&=m_i+\varepsilon r_i,&
R_i^{k,\varepsilon}&=m_i^\varepsilon u_i^{k,\varepsilon}
                    =p_i^{k,\varepsilon}+\varepsilon r_i u_i^{k,\varepsilon}.
\end{aligned}
$$

These are probability endpoints with exactly the same leaf densities on the star and the Kron graph. With these endpoints, $d_\varepsilon^{\rm star}=\sqrt{\varepsilon\log(1/\varepsilon)}(D(x,y)+o(1))$ with $0<D(x,y)<\infty$. The Kron distance converges to $d_0^{\rm Kron}(x,y)>0$ and the distance along paths constrained by $u_H=H(u)$ converges to $d_0^{\rm harm}(x,y)>0$. Both limits are finite. In particular the ratio of the unrestricted star distance to either comparison distance tends to zero. For feasible face cycloids the coefficient is $D(x,y)=2\sqrt\pi C^{-1/4}\sqrt{|y-x|_c}$.

**Proof of Theorem 4.1.** The matched normalization is $\sum_i m_i^\varepsilon u_i=\sum_i m_i u_i+\varepsilon H(u)=1$. For raw positive inputs it is equivalently division by $\sum_i m_i f_i+\varepsilon H(f)$. The star endpoints are interior and converge to $x,y$ on the face, as do the reduced endpoints in their probability coordinates. Theorems 2.1 and 3.1 give the unrestricted asymptotic and positive recovery paths at the displayed moving endpoints.

Use reduced probability coordinates $R$ with $\sum_iR_i=1$ and balanced velocity $v$. Write the squared speeds as

$$
\begin{aligned}
g_\varepsilon^{\rm Kron}(R,v)
 &=\min_{\operatorname{div}j=v}
   \sum_{i<j}\frac{j_{ij}^{\,2}}
     {\bar c_{ij}\Lambda(R_i/m_i^\varepsilon,R_j/m_j^\varepsilon)},\\
g_\varepsilon^{\rm harm}(R,v)
 &=\sum_i \frac{(m_i/m_i^\varepsilon)^2 v_i^2}
     {c_i\Lambda(R_i/m_i^\varepsilon,H((R_j/m_j^\varepsilon)_j))}.
\end{aligned}
$$

At a boundary state the minimum is $+\infty$ if there is no feasible current supported on positive-mobility edges. The harmonic formula follows by parametrizing the harmonic locus by $R_i=m_i^\varepsilon u_i$, so $\dot p_i=(m_i/m_i^\varepsilon)v_i$ and the center velocity follows by conservation. Define the limiting speeds by putting $m_i^\varepsilon=m_i$ in these formulas, with distances from the associated actions. For $\alpha=(1+\varepsilon\max_i r_i/m_i)^{-1}$, each density and its harmonic average lie between $\alpha$ and one times their $\varepsilon=0$ value. Homogeneity and monotonicity give

$$
\begin{aligned}
g_0^{\rm Kron}&\le g_\varepsilon^{\rm Kron}\le \alpha^{-1}g_0^{\rm Kron},\\
\alpha^2g_0^{\rm harm}&\le g_\varepsilon^{\rm harm}\le \alpha^{-1}g_0^{\rm harm}.
\end{aligned}
$$

For the Kron bounds compare the same currents before minimizing. Zero mobility is preserved by these comparisons. Taking lengths gives the corresponding bounds with square-root factors at fixed endpoints. Near a positive probability state the limiting harmonic speed squared is at most a constant times $|v|_c^2$. For the limiting Kron metric all mobilities are bounded below there and a balanced velocity can be routed on the edges to one fixed leaf, with total squared current at most $|v|^2$ in the Euclidean norm. This yields the corresponding local upper bound. Straight segments near the positive limits connect the moving endpoints to $x,y$ at vanishing limiting cost. The triangle inequality and $\alpha\to1$ prove both distance limits.

On the closed reduced simplex all zero-parameter Kron mobilities are at most $W=M\max_{i<j}\bar c_{ij}$. Vertexwise Cauchy–Schwarz gives $|v|^2\le2(n-1)\sum_{i<j}j_{ij}^2$, so $g_0^{\rm Kron}(R,v)\ge |v|^2/[2(n-1)W]$. Also $g_0^{\rm harm}(R,v)\ge |v|_c^2/M$. These inequalities give strictly positive distances for $x\ne y$. The segment from $x$ to $y$ stays positive and has finite length for both metrics.

At a positive state, Proposition 1.1 compares $g_0^{\rm harm}$ and $g_0^{\rm Kron}$ on balanced velocities. At positive $\varepsilon$ even a harmonic path can have center velocity $\varepsilon H(\dot u)$. Its center probability stays at most $\varepsilon M$. For an unrestricted path the global mobility bound in Theorem 2.1 gives

$$
 E_\varepsilon(p)\ \ge\
 \frac{|p(1)-p(0)|_c^2}{\beta(\max_t z(p(t))+\sigma)} .
$$

Thus bounded scaled action between endpoints with distinct limits forces center probabilities bounded below at some times independently of $\varepsilon$. Such excursions have center density of order $\varepsilon^{-1}$. The harmonic state constraint excludes those excursions, while the static comparison tests a prescribed divergence at a single density.

## 5. Sources and scope

The source calculation, *Logarithmic-mean mobility under electrical Kron reduction*, proves the same-density static order for general finite graphs via a current lift uniform in the reciprocal-mean integral. It also gives the static equality kernel and the near-uniform action gap. Proposition 1.1 supplies a self-contained proof of the star specialization. The main result was developed in *Dynamic transport on a positive-mass star and its Kron reduction* and checked in a separate independent proof review, including the physical normalization, compactness and boundary recovery, the cycloid equality case, and the limiting comparison distances. Theorems 2.1–4.1 give the reviewed finite-dimensional result and its proof. Later additions or corrections belong after the append anchor.

- Jan Maas, *Gradient flows of the entropy for finite Markov chains*, J. Funct. Anal. **261** (2011), 2250–2292. The finite reversible-chain transport metric supplies the logarithmic-mean action. [Primary paper](https://arxiv.org/abs/1102.5238)
- Matthias Erbar and Jan Maas, *Ricci curvature of finite Markov chains via convexity of the entropy*, Arch. Ration. Mech. Anal. **206** (2012), 997–1038. The discrete Benamou–Brenier formula makes the continuity equation and action normalization explicit. [Primary paper](https://arxiv.org/abs/1111.2687)
- Florian Dörfler and Francesco Bullo, *Kron reduction of graphs with applications to electrical networks*, IEEE Trans. Circuits Syst. I **60** (2013), 150–163. The Schur complement describes the static electrical reduction. [Primary paper](https://arxiv.org/abs/1102.2950)
- Peter Gladbach, Eva Kopfer and Jan Maas, *Scaling limits of discrete optimal transport*, SIAM J. Math. Anal. **52** (2020), 2759–2802. Their spatial mesh limit compares discrete transport to continuum Wasserstein distance and requires a separate lower-bound analysis. Here the graph is fixed and the limiting metric lives on its finite probability simplex. [Primary paper](https://arxiv.org/abs/1809.01092)

Theory #137 studies heat diffusion on a metric-graph lift, and Theory #181 gives exact finite heat and resolvent aliases on a smooth spherical annulus. Those results concern spectral measurements and static DC response. Here the transport action varies along probability paths on a fixed finite graph. [Theory #137](PASSIVE_METRIC_GRAPH_DIFFUSION.md) · [Theory #181, §§10–11](SCALAR_EUCLIDEAN_NEUMANN_FINITE_DATA_ALIAS.md#10-exact-mixed-observation-aliases-on-a-prescribed-spherical-annulus)

The sharp star limit above is proved for all endpoint pairs. Computing the minimizing constrained trajectories beyond the feasible-cycloid case, and identifying the corresponding scaling and limiting metric for general networks with several vanishing-mass vertices, are further questions.

## 追加锚（本行以下为增补区）
