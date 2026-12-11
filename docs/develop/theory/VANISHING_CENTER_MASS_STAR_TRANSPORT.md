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

## 6. Logarithmic-mean transport with several vanishing hubs

The last question in §5 asks for the scale and limiting metric when several vertex masses vanish. Here the graph is fixed, finite, connected and bipartite, with nonempty leaf and hub classes $B$ and $H$. The names designate vertex classes, so a leaf may meet more than one hub. In particular the result includes several hubs with overlapping neighborhoods. Each edge $ih$ has conductance $c_{ih}>0$, extended by zero off the edge set. The physical masses are $m_i>0$ at leaves and $\varepsilon r_h$ at hubs for fixed $r_h>0$. Write $P=(p,z)$ for the state in the closed simplex $\Delta=\{p_i,z_h\ge0,\ \sum_i p_i+\sum_h z_h=1\}$.

Orient each edge with positive incidence at its leaf. With signed incidence matrix $\partial$, the continuity equation is

$$
 \partial J=\dot P,\qquad
 \dot p_i=\sum_h J_{ih},\qquad \dot z_h=-\sum_i J_{ih}.
 \tag{6.1}
$$

All action sums are over actual edges, each counted once. As in §1, $\Lambda$ is the logarithmic mean, extended to the diagonal and set to zero when either input vanishes. Use $0^2/0=0$ and $j^2/0=+\infty$ for $j\ne0$. The physical squared distance $d_\varepsilon^2$ is the infimum over absolutely continuous probability paths and measurable currents satisfying (6.1) with the prescribed endpoints, of

$$
 \int_0^1\sum_{ih}
 \frac{J_{ih}^2}{c_{ih}\Lambda(p_i/m_i,z_h/(\varepsilon r_h))}\,dt.
$$

If $M_\varepsilon$ is total physical mass, the reversible probability at a vertex of mass $m_v^\varepsilon$ is $m_v^\varepsilon/M_\varepsilon$, the off-diagonal rate is $c_{vw}/m_v^\varepsilon$, and the relative density is $M_\varepsilon P_v/m_v^\varepsilon$. Homogeneity cancels $M_\varepsilon$ against the reversible edge weight $c_{vw}/M_\varepsilon$. The two orientations cancel the factor $1/2$ in the reversible-chain current action. The finite-chain references in §9 use these action and length formulations.

Set $L=\log(1/\varepsilon)$ for $0<\varepsilon<1$ and define

$$
 \begin{aligned}
 b_{ih}^\varepsilon(P)&=\varepsilon L c_{ih}\Lambda(p_i/m_i,z_h/(\varepsilon r_h)),
 & b_{ih}^0(P)&=c_{ih}z_h/r_h,\\
 E_\varepsilon(P,J)&=\int_0^1\sum_{ih}\frac{J_{ih}^2}{b_{ih}^\varepsilon(P)}\,dt,
 & E_0(P,J)&=\int_0^1\sum_{ih}\frac{J_{ih}^2}{b_{ih}^0(P)}\,dt.
 \end{aligned}
 \tag{6.2}
$$

For each prescribed endpoint pair, $\inf E_\varepsilon=d_\varepsilon^2/(\varepsilon L)$.

**Theorem 6.1 (Uniform closed-simplex limit for vanishing hubs).** The expression

$$
 D(X,Y)^2=\min_{\substack{P\in AC([0,1];\Delta),\ \partial J=\dot P\\P(0)=X,\ P(1)=Y}}E_0(P,J)
 \tag{6.3}
$$

defines a finite continuous metric $D$ on $\Delta$. For every $X_\varepsilon\to X$ and $Y_\varepsilon\to Y$ in $\Delta$,

$$
 \frac{d_\varepsilon(X_\varepsilon,Y_\varepsilon)}{\sqrt{\varepsilon\log(1/\varepsilon)}}
 \longrightarrow D(X,Y),\qquad
 \sup_{X,Y\in\Delta}\left|\frac{d_\varepsilon(X,Y)}{\sqrt{\varepsilon\log(1/\varepsilon)}}-D(X,Y)\right|\longrightarrow0 .
 \tag{6.4}
$$

The scale is sharp for distinct limiting endpoints. Bounded scaled actions give subsequential compactness with uniform convergence of probabilities and weak $L^2$ convergence of currents. The continuity equation is preserved, and the lower action limit bounds $E_0$ from below. Every finite-action limiting pair has a recovery sequence with the actual moving endpoints, all coordinates positive at interior times, uniform convergence of the paths, strong $L^2$ convergence of the currents and convergence of the actions. At fixed $\varepsilon>0$ and positive endpoints, the infimum agrees with that over entirely positive paths.

**Proof of Theorem 6.1.** Put $a=p_i/m_i$, $\lambda=z_h/r_h$, $\sigma=\exp(-\sqrt L)$ and $M=\max(1,\max_i m_i^{-1})$. For small $\varepsilon$ set $\beta=(1-L^{-1/2}-(\log M)/L)^{-1}>0$, so $\beta\to1$. For $\lambda\ge\sigma$ one has $\lambda/\varepsilon>M$ and monotonicity gives

$$
 \varepsilon L\Lambda(a,\lambda/\varepsilon)
 \le \frac{L(\lambda-\varepsilon M)}{L+\log\lambda-\log M}\le\beta\lambda .
$$

For $\lambda<\sigma$, use monotonicity and the bound at $\sigma$. Thus throughout $\Delta$,

$$
 b_{ih}^\varepsilon(P)\le\beta c_{ih}(z_h/r_h+\sigma).
 \tag{6.5}
$$

At positive inputs the exact identity, extended continuously when the two densities agree, is

$$
 b_{ih}^\varepsilon(P)/c_{ih}=\frac{\lambda-\varepsilon a}{1+(\log\lambda-\log a)/L}.
 \tag{6.6}
$$

Fix any interior $Q\in\Delta$. On $P\ge Q/L$ coordinatewise, both $a$ and $\lambda$ lie between fixed positive multiples of $1/L$ and fixed upper bounds. Hence $|\log\lambda-\log a|=O(\log L)$ and $\varepsilon a/\lambda=O(\varepsilon L)$, giving $b_{ih}^{\varepsilon}/b_{ih}^0=1+O(\log L/L)$ uniformly on these states. When $p_i=0$ and $z_h>0$, $b_{ih}^\varepsilon=0$ and $b_{ih}^0>0$.

For small $\varepsilon$ and at $\varepsilon=0$ the mobilities have a uniform upper bound $M_b$. Pointwise $|J|^2\le M_b\sum_{ih}J_{ih}^2/b_{ih}$ on finite-action pairs. The current and $\dot P=\partial J$ are therefore bounded in $L^2$ along a bounded-action sequence. Cauchy–Schwarz gives a uniform $1/2$-Hölder estimate for the paths. Compactness of $\Delta$ yields a uniformly convergent subsequence $P_n\to P$ with $J_n\rightharpoonup J$ in $L^2$ after further extraction. Testing against smooth functions gives $\dot P=\partial J$ in distributions, so $P$ is absolutely continuous with this derivative almost everywhere. Convergence preserves the endpoints.

For $\varepsilon_n\to0$, along any such convergent sequence it suffices to consider a subsequence realizing a finite lower limit of the actions. For fixed $\eta>0$, (6.5) gives

$$
 E_{\varepsilon_n}(P_n,J_n)
 \ge\beta_n^{-1}\int_0^1\sum_{ih}
 \frac{J_{n,ih}^2}{c_{ih}(z_{n,h}/r_h+\sigma_n+\eta)}\,dt .
$$

The inverse square roots of these denominators converge uniformly. Multiplying $J_n$ by them preserves weak convergence to the correspondingly weighted $J$, by testing against any $L^2$ field. Weak lower semicontinuity of the squared norm yields the lower bound by the regularized integral at $(P,J)$. Monotone convergence as $\eta\downarrow0$ gives $\liminf_n E_{\varepsilon_n}(P_n,J_n)\ge E_0(P,J)$. The argument with $b^0$ gives lower semicontinuity of $E_0$ itself.

At a zero hub probability every incident limiting current vanishes almost everywhere on the zero set. At a zero leaf probability the continuity equation forces zero net current almost everywhere on the zero set, by the level-set property of the derivative of an absolutely continuous function. Individual currents can still pass through the leaf. For example, on the path $a$–$h_1$–$b$–$h_2$–$c$ with unit conductances and $r_h=1$, take $p_b=0$, $z_1=z_2=1/4$, $p_a=(1-t)/2$ and $p_c=t/2$. The currents $(-1,1,-1,1)/2$ in path order give (6.1) and action $4$. At fixed $\varepsilon$ the incident currents at $b$ must vanish on this face. This conserves each of $p_a+z_1$ and $p_c+z_2$ and prevents any finite-action path on the face between these endpoints.

Connectedness gives a bounded linear right inverse $T$ of $\partial$ on zero-sum vertex vectors. For example, route each nonroot coordinate to a root along a spanning tree with the corresponding signs. By (6.6) and positivity of $Q$, there is $\kappa>0$ with $b_{ih}^\varepsilon(Q)\ge\kappa$ on all edges for small $\varepsilon$ and at zero. If $P\ge\alpha Q$, homogeneity and monotonicity give $b_{ih}^\varepsilon(P)\ge\alpha\kappa$. For the physical mobilities at any fixed $\varepsilon>0$, the same estimate holds with a constant depending on $\varepsilon$.

For a finite $E_0$ pair $(P,J)$ from $X$ to $Y$ define, using the Euclidean vertex norm,

$$
 \delta=\max\{1/L,|X_\varepsilon-X|,|Y_\varepsilon-Y|\},\quad
 \tau=\sqrt\delta,\qquad
 P^\delta=(1-\delta)P+\delta Q,\quad J^\delta=(1-\delta)J.
$$

For small $\varepsilon$ one has $\tau<1/4$. This pair satisfies (6.1) and $E_0(P^\delta,J^\delta)\le(1-\delta)E_0(P,J)$ because $b^0$ is linear and $J_{ih}=0$ almost everywhere where $b_{ih}^0(P)=0$. Run it on $[\tau,1-\tau]$ with a linear time change and the corresponding current multiplier $(1-2\tau)^{-1}$. Since $P^\delta\ge Q/L$, the scaled action on this interval is at most

$$
 \bigl(1+O(\log L/L)\bigr)\frac{(1-\delta)E_0(P,J)}{1-2\tau}.
$$

On $[0,\tau]$ set $U=P^\delta(0)-X_\varepsilon$, $s(t)=(t/\tau)^2$, $P_{\rm in}=X_\varepsilon+sU$, $J_{\rm in}=\dot s\,TU$. This satisfies (6.1) and $P_{\rm in}\ge s\delta Q$. Its energy is at most

$$
 \frac{|TU|^2}{\kappa\delta}\int_0^\tau\frac{\dot s^2}{s}\,dt
 =\frac{4|TU|^2}{\kappa\delta\tau}=O(\sqrt\delta)
$$

because $|U|=O(\delta)$. At the exit reverse the connector from $Y_\varepsilon$ to $P^\delta(1)$, including the sign of its current. The pieces have matching probabilities at the junctions, meet the prescribed endpoints and are positive for $0<t<1$.

The probabilities converge uniformly by uniform continuity of $P$ and the vanishing connector displacements. Each connector has squared current norm $O(\delta^2/\tau)$. The middle time-change operator on currents, extended by zero off the middle interval, has $L^2$ norm $(1-2\tau)^{-1/2}$ and converges strongly to the identity. For continuous fields this follows from uniform continuity on the middle interval and the vanishing measure of the omitted intervals. Density and the operator norm bound give the result for $L^2$ currents. Including the factor $1-\delta$ proves strong convergence to $J$. The upper estimate and the lower bound give convergence of actions. For any fixed $\varepsilon>0$, apply the same mixing and connectors to a finite physical-action pair with fixed endpoints and let $\delta\downarrow0$. The physical mobilities at $P^\delta$ are at least $1-\delta$ times their values at $P$, by monotonicity and homogeneity. When the endpoints are positive the resulting paths are entirely positive.

For either action the square root of the infimum of energy equals the infimum of length, where length is the integral of the square root $f$ of the action integrand. Cauchy–Schwarz gives energy at least length squared. For a pair of finite length $\ell$, reparameterize with $s(t)=(\ell+\eta)^{-1}\int_0^t(f+\eta)\,dr$ for $\eta>0$. This is increasing and absolutely continuous with Lipschitz inverse. Multiplying the current by $dt/ds$ preserves (6.1). The new energy is $(\ell+\eta)\int_0^1 f^2/(f+\eta)\,dt\le(\ell+\eta)\ell$. Let $\eta\downarrow0$. The length formulation gives symmetry and the triangle inequality by reversal and concatenation.

From $X$ toward $Q$, the arc $X+s(Q-X)$ for $0\le s\le\delta$ has length at most $2|T(Q-X)|\sqrt{\delta/\kappa}$, since the mobility is at least $s\kappa$. Thus any two points can be connected via $Q$ with finite length. The current bound and (6.1) give $D(X,Y)\ge |X-Y|/(\|\partial\|\sqrt{M_b})$. The straight segment between the $\delta$ mixtures of $X,Y$ with $Q$ lies in $P\ge\delta Q$ and has length at most $\|T\||Y-X|/\sqrt{\kappa\delta}$. With the two short arcs and $\delta=|Y-X|$ for small positive separation this gives $D(X,Y)=O(|Y-X|^{1/2})$ uniformly. The triangle inequality gives joint continuity.

The compactness and lower bound for $E_0$ yield a minimizer in (6.3). Recover it to bound $\limsup d_\varepsilon^2/(\varepsilon L)$ at any moving endpoints. For the lower bound, choose pairs within $o(1)$ of the scaled infimum along a subsequence realizing the lower limit. They have bounded scaled action by the upper bound. The limit pair has the limiting endpoints and action at least $D(X,Y)^2$. Taking square roots proves moving-endpoint convergence. If the same-endpoint convergence were nonuniform, compactness of $\Delta\times\Delta$ would give a convergent subsequence of endpoint pairs with error bounded away from zero. Moving-endpoint convergence and joint continuity of $D$ contradict this.

## 7. Exact action after current minimization

At a fixed state, write $b_{ih}\ge0$ for the edge mobilities, taking either choice in (6.2) or any nonnegative weights on the edges. Set $A_h=\sum_i b_{ih}$ and call a hub active when $A_h>0$. Use the columns $w_{ih}=b_{ih}/A_h$ on active hubs, with zero columns otherwise, and put $W=(w_{ih})$. Let $K$ be the leaf Laplacian with edge weights

$$
 g_{ij}=\sum_{h:A_h>0}\frac{b_{ih}b_{jh}}{A_h}\quad(i\ne j),\qquad
 (K\phi)_i=\sum_{j\ne i}g_{ij}(\phi_i-\phi_j).
 \tag{7.1}
$$

**Proposition 7.1 (Current-minimized action with hub velocities).** For a tangent velocity $(v,u)=(\dot p,\dot z)$ the minimum of $\sum_{ih}J_{ih}^2/b_{ih}$ subject to (6.1) equals

$$
 \sum_h\frac{u_h^2}{A_h}+(v+Wu)^{\mathsf T}K^\dagger(v+Wu).
 \tag{7.2}
$$

Assign this value $+\infty$ if any inactive hub has $u_h\ne0$ or if $v+Wu\notin\operatorname{ran}K$. The latter condition for finite cost is that $v+Wu$ have sum zero on each component of the graph of positive $g_{ij}$, including each isolated leaf. For the limiting mobility the coefficients are

$$
 C_h=\sum_i c_{ih},\qquad w_{ih}=c_{ih}/C_h,\qquad
 A_h=C_hz_h/r_h,\qquad g_{ij}(z)=\sum_h (z_h/r_h)c_{ih}c_{jh}/C_h .
 \tag{7.3}
$$

One may use these fixed columns of $W$ even where $z_h=0$. In the physical and limiting actions the pointwise minimization gives the exact probability-path action.

**Proof of Proposition 7.1.** Every feasible finite-cost current vanishes at zero mobility and on each active hub is uniquely $J_{ih}=-w_{ih}u_h+I_{ih}$ with $\sum_i I_{ih}=0$ and $I_{ih}=0$ when $b_{ih}=0$. The cross term vanishes since $w_{ih}/b_{ih}=1/A_h$ on positive edges. The cost becomes $\sum_h u_h^2/A_h+\sum_{ih}I_{ih}^2/b_{ih}$ with leaf constraint $\sum_h I_{ih}=(v+Wu)_i$. All positive-mobility neighbors of an active hub belong to a single leaf component, so these centered sums must balance on each component. The Laplacian quadratic form identifies $\ker K$ as the vectors constant on each such component, giving the stated range condition.

For $F=v+Wu\in\operatorname{ran}K$ take $\phi=K^\dagger F$ and use

$$
 I_{ih}=b_{ih}\left(\phi_i-\sum_jw_{jh}\phi_j\right)
$$

on active columns and zero elsewhere. Its column sums vanish and its row sums are $K\phi=F$, so the reconstructed $J$ obeys both constraints. A difference from any other centered current has zero row and column sums and zero entries at zero mobility. Its weighted inner product with this $I$ is zero by summing against the leaf and hub potentials. The centered cost is $\phi^{\mathsf T}K\phi=F^{\mathsf T}K^\dagger F$ by the sum of weighted variances. This proves (7.2). Formula (7.3) follows by substitution, and the fixed columns at zero hub probability make no contribution since those hub velocities must vanish. Each hub contributes a clique on its incident leaves, with contributions added on shared pairs. The matrix is the Schur complement of the active hub block, with the shifted source and the separate hub cost arising from the current decomposition.

Along an absolutely continuous path the positive edge set has finitely many possibilities. On each such set the kernel is fixed and the inverse on its orthogonal complement depends continuously on the positive weights. The formula for $\phi$ and the reconstruction give a measurable minimizing current wherever (7.2) is finite. A finite integral of (7.2) makes that current square integrable because the mobilities are bounded on $\Delta$ for each fixed $\varepsilon$ and at zero. This proves exact minimization of the path action. For a single hub the currents are $J_i=\dot p_i$, and $r_h=1$ gives the limiting speed of Theorem 2.1.

## 8. Exact two-hub coefficient and a matched physical surrogate

Take two leaves and two hubs, with both leaves incident to each hub. Set

$$
 q_h=C_h/r_h,\qquad k_h=c_{1h}c_{2h}/(C_hr_h),\qquad w_h=c_{1h}/C_h,\qquad
 Z=z_1+z_2,\qquad S=p_1+w_1z_1+w_2z_2 .
$$

The centered leaf velocity in (7.2) is $(\dot S,-\dot S)$, so the exact limiting squared speed is

$$
 \frac{\dot z_1^2}{q_1z_1}+\frac{\dot z_2^2}{q_2z_2}+\frac{\dot S^2}{k_1z_1+k_2z_2}.
 \tag{8.1}
$$

**Theorem 8.1 (Feasible cycloid and strict hub selection).** Suppose $q_1\ge q_2$ and $k_1\ge k_2$. Take $X=(x,1-x,0,0)$ and $Y=(y,1-y,0,0)$ with $x\ne y$, and set $\rho=|y-x|/(2\pi\sqrt{k_1})$. For $0\le\theta\le2\pi$ use

$$
 \begin{aligned}
 S&=x+(y-x)(\theta-\sin\theta)/(2\pi),&
 z_1&=\sqrt{q_1}\rho(1-\cos\theta),&z_2&=0,\\
 p_1&=S-w_1z_1,&p_2&=1-S-(1-w_1)z_1.
 \end{aligned}
 \tag{8.2}
$$

If its leaf probabilities are nonnegative, this path attains

$$
 D(X,Y)^2=\frac{4\pi |y-x|}{\sqrt{q_1k_1}}.
 \tag{8.3}
$$

A sufficient feasibility condition is $\sqrt{q_1/k_1}|y-x|/\pi\le\min\{x,y,1-x,1-y\}$. The right side of (8.3) is a lower bound even when the lift is infeasible. If both coefficient orders are strict and the lift is feasible, every minimizing path has $z_2\equiv0$. For any physical paths with moving endpoints tending to $X,Y$ and scaled actions within $o(1)$ of the infimum, $z_{2,\varepsilon}$ then tends uniformly to zero.

**Proof of Theorem 8.1.** Weighted Cauchy–Schwarz with weights $q_hz_h$ bounds the radial sum in (8.1) below by $\dot Z^2/(q_1z_1+q_2z_2)$, hence by $\dot Z^2/(q_1Z)$. Also $k_1z_1+k_2z_2\le k_1Z$. The resulting projected squared speed is

$$
 \frac{\dot Z^2}{q_1Z}+\frac{\dot S^2}{k_1Z}.
 \tag{8.4}
$$

Both comparisons respect the zero-mobility convention and are equalities when lifted with $z_1=Z$, $z_2=0$. Set $q=q_1$, $k=k_1$, $H=Z/\sqrt q$, $\xi=\operatorname{sgn}(y-x)(S-x)/\sqrt k$ and $d=|y-x|/\sqrt k$. The projected length is $q^{-1/4}$ times the length integral with speed $\sqrt{(\dot\xi^2+\dot H^2)/H}$ from $(0,0)$ to $(d,0)$. Allow the entire half-plane $H\ge0$ for a lower bound. A finite-length curve has positive maximum height $A$, since velocities vanish almost everywhere where $H=0$. For $H>0$, Cauchy–Schwarz gives

$$
 \sqrt{(\dot\xi^2+\dot H^2)/H}\ge\dot\xi/\sqrt A+\sqrt{1/H-1/A}\,|\dot H|.
$$

The horizontal term integrates to $d/\sqrt A$. On each side of a time of maximum height the vertical term contributes at least $\int_0^A\sqrt{1/H-1/A}\,dH=\pi\sqrt A/2$. Apply the chain rule to antiderivatives of bounded truncations of the vertical weight, then use monotone convergence. The integral follows by $H=A\sin^2\phi$. This is the cycloid calibration of Theorem 3.1 in the projected coordinates. The length is at least $q^{-1/4}(d/\sqrt A+\pi\sqrt A)\ge2\sqrt\pi\,q^{-1/4}\sqrt d$.

The cycloid $\xi=\rho(\theta-\sin\theta)$, $H=\rho(1-\cos\theta)$ has $(d\xi/d\theta)^2+(dH/d\theta)^2=2\rho H$. Its length attains the bound and at $\theta=2\pi t$ the speed is constant almost everywhere, so energy equals length squared. The lift (8.2) gives the same speed. The maximum of $z_1$ is $\sqrt{q/k}|y-x|/\pi$ and $S$ stays between $x$ and $y$, proving the sufficient feasibility condition and (8.3).

With both orders strict, the length of an energy minimizer is at most $D$, while its projected length is at least $D$ and at most its original length. The pointwise speed comparisons are then equalities almost everywhere. Where $z_2>0$ the radial denominator $q_1z_1+q_2z_2$ is strictly smaller than $q_1 Z$ and the horizontal denominator is strictly smaller than $k_1Z$. Equality forces $\dot Z=\dot S=0$ there. The full speed in (8.1) then vanishes and in particular $\dot z_2=0$ there. On the zero set its derivative is zero almost everywhere by absolute continuity, so $z_2\equiv0$. For physical near-minimizers, Theorem 6.1 and the lower bound give a subsequential limit that minimizes (6.3). If $\sup_t z_{2,\varepsilon}(t)$ stayed bounded away from zero along a subsequence, uniform convergence along a further subsequence would contradict $z_2\equiv0$.

**Theorem 8.2 (Strict surrogate gap with matched harmonic data).** Give both leaves physical mass $1$, take conductance columns $(1,1)$ and $(1,2)$, and put $r_1=1$, $r_2=2$. There is a physical single-hub surrogate with $r_*=3$ and conductances $21/11$ and $3$ that matches the electrical Kron conductance, total hub physical mass and both harmonic effective leaf masses. For the harmonic moving endpoints built from $f^a=(1/3,2/3)$ and $f^b=(2/3,1/3)$ below, the two networks have identical leaf densities and identical total hub probability at each endpoint. Their limiting squared coefficients on the scale $\varepsilon\log(1/\varepsilon)$ are

$$
 D^2=\frac{4\pi}{3},\qquad D_*^2=\frac{4\pi}{3}\sqrt{\frac{11}{7}} .
 \tag{8.5}
$$

The ratio of the physical surrogate distance to the original two-hub distance tends to $(11/7)^{1/4}>1$.

**Proof of Theorem 8.2.** In the two-hub network,

$$
 (q_1,k_1,w_1)=(2,1/2,1/2),\qquad (q_2,k_2,w_2)=(3/2,1/3,1/3).
$$

Both coefficient orders are strict. For $x=1/3$, $y=2/3$ the peak probability of hub 1 is $2/(3\pi)<1/3$, so Theorem 8.1 yields $D^2=4\pi/3$ and every minimizer uses $z_2\equiv0$.

The electrical reduced conductance is $g_{\rm el}=1/2+2/3=7/6$. With $r_*=r_1+r_2=3$ and $w_*=(r_1w_1+r_2w_2)/r_*=7/18$, put $C_*=g_{\rm el}/[w_*(1-w_*)]=54/11$. The surrogate conductances $C_*w_*$ and $C_*(1-w_*)$ are $21/11$ and $3$. For a leaf density vector $u$, let $H_h(u)=w_hu_1+(1-w_h)u_2$ and use $w_*$ in the surrogate. Then

$$
 r_*H_*(u)=\sum_h r_h H_h(u)=(7/6)u_1+(11/6)u_2.
$$

For $f=f^a$ or $f^b$, put $u=f/(1+\varepsilon\sum_h r_h H_h(f))$. The two-hub probabilities at the leaves are $u$, with $z_h=\varepsilon r_h H_h(u)$ at the hubs. For the surrogate the leaf probabilities are also $u$ and the hub probability is $\varepsilon r_*H_*(u)=\sum_h z_h$. Homogeneity of the harmonic maps gives total probability one in each network. In particular the common leaf densities are $f^a/(1+29\varepsilon/18)$ and $f^b/(1+25\varepsilon/18)$. These identities match the leaf densities at both harmonic endpoints and the total hidden probability exactly. The surrogate hub density is the physical-mass-weighted average of the individual hub densities. The two harmonic effective leaf masses are $1+(7/6)\varepsilon$ and $1+(11/6)\varepsilon$ in both networks. The moving endpoints are positive and converge to the stated leaf-face pairs.

The one-hub squared speed is (8.4) with $q_*=C_*/r_*=18/11$ and $k_*=g_{\rm el}/r_*=7/18$. Its cycloid has peak probability $6/(\pi\sqrt{77})<1/3$ and is feasible, giving $D_*^2=4\pi/(3\sqrt{q_*k_*})=(4\pi/3)\sqrt{11/7}$. Theorem 6.1 includes one hub with any $r_*>0$. Equivalently, in Theorem 2.1 put $\varepsilon'=r_*\varepsilon$, so $\varepsilon'\log(1/\varepsilon')/[\varepsilon\log(1/\varepsilon)]\to r_*$. This gives the same normalization for the surrogate. Applying moving-endpoint convergence on the common scale yields the ratio in the theorem. Thus the electrical Kron conductance, total hub mass and harmonic effective leaf masses do not determine the sharp physical transport coefficient under this single-hub replacement.

## 9. Sources for the multi-hub extension

The finite-star proof in §§2–4 supplies the mobility estimates, endpoint recovery and cycloid calibration. The multi-hub extension keeps the edge currents and both incidence constraints through the limit, and yields the shifted leaf source and separate hub action in Proposition 7.1. The earlier static calculation in §5 uses a prescribed hidden divergence at a harmonic state. Here the hub probabilities can vary along unrestricted paths. Theorem 8.2 compares physical networks with vanishing hub masses, while Theorem 4.1 also analyzes leaf-only electrical reduction and restriction to the harmonic locus. [Theory #185](https://github.com/the-omega-institute/trureturing-source-theories/pull/185)

- Jan Maas, *Gradient flows of the entropy for finite Markov chains*, J. Funct. Anal. **261** (2011), 2250–2292. Section 3 studies the action and topology for a fixed reversible chain. Lemma 3.6 gives the edge-field formulation and Lemma 3.9 the length formulation. [arXiv:1102.5238v2](https://arxiv.org/abs/1102.5238v2)
- Matthias Erbar and Jan Maas, *Ricci curvature of finite Markov chains via convexity of the entropy*, Arch. Ration. Mech. Anal. **206** (2012), 997–1038. Definition 2.3 and Lemma 2.9 give the transport and edge-current action formulations, and Lemma 3.1 gives the length characterization. [arXiv:1111.2687v2](https://arxiv.org/abs/1111.2687v2)
- Florian Dörfler and Francesco Bullo, *Kron reduction of graphs with applications to electrical networks*, IEEE Trans. Circuits Syst. I **60** (2013), 150–163. Section 2.1 and Lemma 2.1 give the static electrical Laplacian Schur complement. [arXiv:1102.2950v1](https://arxiv.org/abs/1102.2950v1)
- Peter Gladbach, Eva Kopfer and Jan Maas, *Scaling limits of discrete optimal transport*, SIAM J. Math. Anal. **52** (2020), 2759–2802. Theorems 1.1 and 1.4 analyze discrete transport on refining spatial meshes toward continuum Wasserstein distance. The present limit holds on a fixed graph and simplex as the physical hub masses degenerate. [arXiv:1809.01092v3](https://arxiv.org/abs/1809.01092v3)

An independent audit derived the finite-chain normalization, current minimum with active-component constraints, weak lower bound and strong recovery, and the exact cycloid coefficients and harmonic endpoint matching. The proof applies to fixed connected bipartite graphs with common vanishing scale $\varepsilon$ and arbitrary fixed positive $r_h$. The explicit two-hub distance formula uses cycloid feasibility.

## 追加锚（本行以下为增补区）

## 10. Logarithmic-mean transport with direct hub edges

Let $G$ be a fixed finite undirected graph with nonempty vertex classes $B$ and $H$. A leaf means a vertex $i\in B$ with fixed physical mass $m_i>0$. A hub $h\in H$ has physical mass $\varepsilon r_h$, with $r_h>0$ fixed. Each edge has a fixed positive conductance $c_e$. Write $E_s,E_f,E_b$ for the leaf–hub, hub–hub and leaf–leaf edges, respectively. Let $C$ range over the connected components of $(H,E_f)$, including singleton hubs. The **slow quotient graph** has vertices $B$ and the components $C$, and edges induced by $E_s$, retaining multiplicities.

Use probability coordinates $P=(p,z)$ in the closed simplex $\Delta$. Define $x=\pi P=(p,Z)$, with $Z_C=\sum_{h\in C}z_h$. The quotient $\Delta_q=\pi\Delta$ is the full probability simplex on $B$ and the components $C$. Use signed incidence with $+$ at the leaf of every leaf–hub edge, $-$ at its hub, and arbitrary fixed signs on the other edges. Write $B_s,B_f,B_b$ for the incidence matrices. The continuity equation for the respective currents $j,k,l$ is

$$
\dot P=B_sj+B_fk+B_bl.
$$

Set $A=\pi B_s$ and $A_b=\pi B_b$, extending $\pi$ linearly to vertex vectors. The leaf entries of $Aj$ are $\sum_h j_{ih}$, and its component entries are $-\sum_{h\in C}\sum_i j_{ih}$, with sums over incident edges. Also $\pi B_f=0$.

Use the physical mass convention of §1. The logarithmic mean $\Lambda(a,b)$ is $(b-a)/(\log b-\log a)$ on positive unequal inputs, $a$ on the diagonal and zero when either input is zero. The integral formula $\int_0^1a^{1-s}b^s\,ds$ gives monotonicity and homogeneity. The squared physical distance $d_\varepsilon^2$ is the infimum of

$$
\int_0^1 \sum_{e=uv}\frac{J_e^2}{c_e\Lambda(P_u/m_u^\varepsilon,P_v/m_v^\varepsilon)}\,dt
$$

over absolutely continuous states $P$ with prescribed endpoints and measurable currents $J=(j,k,l)$ satisfying the continuity equation almost everywhere. Here $m_i^\varepsilon=m_i$ and $m_h^\varepsilon=\varepsilon r_h$. Count each edge once and use $0^2/0=0$, with cost $+\infty$ for nonzero current at zero mobility.

**Theorem 10.1 (Uniform quotient limit for a connected slow graph).** Assume the slow quotient graph is connected. For $x=(p,Z)$ and velocity $v$, set $\kappa_{ih}=c_{ih}/r_h$ and

$$
\begin{aligned}
\alpha_h(j_h)&=\left(\sum_{i:ih\in E_s}\frac{j_{ih}^2}{\kappa_{ih}}\right)^{1/2},\\
g(Z,v)&=\min_{Aj=v}\sum_C\frac{\bigl(\sum_{h\in C}\alpha_h(j_h)\bigr)^2}{Z_C}.
\end{aligned}
\tag{10.1}
$$

Here $j_h$ comprises the slow currents incident to $h$, with norm zero for the empty tuple. The sum defining $\alpha_h$ is over the edges incident to that hub. Use the same zero-denominator convention and take an infeasible minimum to be $+\infty$. Then

$$
D(x_0,x_1)^2=\min_{x\in\operatorname{AC}([0,1];\Delta_q)}\int_0^1g(Z(t),\dot x(t))\,dt,
\qquad x(0)=x_0,\quad x(1)=x_1,
\tag{10.2}
$$

defines a finite continuous metric with attained minima. For $L=\log(1/\varepsilon)$,

$$
\sup_{X,Y\in\Delta}
\left|\frac{d_\varepsilon(X,Y)}{\sqrt{\varepsilon L}}-D(\pi X,\pi Y)\right|
\longrightarrow 0.
\tag{10.3}
$$

In particular the rescaled distance converges to $D(x_0,x_1)$ at arbitrary moving physical endpoints whose projections converge to $x_0,x_1$. Individual endpoint hub probabilities can vary arbitrarily within those constraints. Distinct limiting projections have a strictly positive distance coefficient. Equality of all leaf probabilities and all hub component totals characterizes the fibers collapsed at this scale. The action is derived in §11 and the limit is proved in §12.

## 11. Group-norm action and allocation

**Proposition 11.1 (Group norm, dual action and measurable minimizers).** Formula (10.2) is equivalent to minimizing

$$
E_0(x,z,j)=\int_0^1\sum_{ih\in E_s}\frac{j_{ih}^2}{\kappa_{ih}z_h}\,dt
\tag{11.1}
$$

over the same paths $x$, with measurable $z,j$ satisfying $z_h\ge0$, $\sum_{h\in C}z_h=Z_C$ and $Aj=\dot x$ almost everywhere. For prescribed $Z_C,j$, write $N_C=\sum_{h\in C}\alpha_h(j_h)$. If $Z_C,N_C>0$, the unique minimizing split is

$$
 z_h=Z_C\,\frac{\alpha_h(j_h)}{N_C}.
\tag{11.2}
$$

If $N_C=0$, every feasible split is optimal. For $Z_C=0$, only zero currents in that component have finite cost. The dual formula is

$$
g(Z,v)=\sup_\phi\left[2\phi\cdot v-
\sum_C Z_C\max_{h\in C}\sum_{i:ih\in E_s}\kappa_{ih}(\phi_i-\phi_C)^2\right],
\tag{11.3}
$$

where the innermost sum again runs over the edges incident to $h$. The effective velocity domain is the image of $A$ restricted to edges with $Z_C>0$ at their component endpoint. Equivalently $v$ sums to zero on each connected component of that active graph, including isolated vertices. These formulas apply to disconnected slow quotient graphs as well.

*Proof.* Only $x$ has a time derivative in the admissibility condition of (11.1). At finite cost the norms vanish at zero allocation. Cauchy–Schwarz over the positive $z_h$ gives

$$
\sum_{h\in C}\frac{\alpha_h(j_h)^2}{z_h}\ \ge\ \frac{N_C^2}{Z_C}.
$$

For $Z_C,N_C>0$, equality requires proportionality on the positive support and therefore excludes zero-current hubs from that support. This gives (11.2) and the stated zero cases. Alternatively, at fixed $z$, minimize the quadratic costs of parallel edges between $i$ and $C$ at fixed total current. Cauchy–Schwarz gives the aggregate mobility $\sum_{ih:\,h\in C}\kappa_{ih}z_h$, counting each edge. At zero aggregate mobility the aggregate current must vanish.

Let $F(Z,j)=\sum_C N_C^2/Z_C$. It is closed and convex jointly in $(Z,j)$, by the closed perspectives of squared norms. With $K=\max(\{1\}\cup\{\kappa_{ih}:ih\in E_s\})$, we have $F(Z,j)\ge |j|^2/K$ on the simplex, since $Z_C\le1$ and squaring the sum of norms dominates the sum of their squares. Bounded-cost currents along any convergent sequence of states and velocities thus have a convergent subsequence. This gives attainment whenever the constrained minimum is finite and closedness of $g$. Convexity follows from the linear incidence constraint. The active velocity domain follows by tree routing on each active component. In particular, zero $Z_C$ forces $v_C=0$. Zero leaf mass adds no pointwise constraint to $g$. Along a simplex-valued absolutely continuous path a leaf derivative already vanishes almost everywhere on its zero set.

With pairing $2\phi\cdot v$, taking the conjugate of $g$ gives the supremum of $2(A^{\mathsf T}\phi)\cdot j-F(Z,j)$ over $j$. The dual norm to $N_C$ is the maximum of the dual norms of the individual hub tuples. Cauchy–Schwarz gives the upper bound and using one maximizing hub gives equality. Maximizing the magnitude of $j$ gives $Z_C$ times the square of that dual norm, also for $Z_C=0$ when the only finite-cost current is zero. Biconjugacy proves (11.3). A component devoid of slow edges has zero cost and zero velocity in its coordinate.

For a measurable selector, fix the set of positive $Z_C$, restrict to active edges, and minimize $F(Z,j)+|j|^2/n$ with $Aj=v$. The unique regularized minimizer is continuous on this stratum and its fixed incidence image. Indeed, translate a comparison current by a fixed linear right inverse applied to the change in $v$. Its cost converges, coercivity bounds the optimizing currents, and every limit minimizes the limiting strictly convex objective. As $n\to\infty$, the regularized currents converge to the minimum-Euclidean-norm minimizer of $F$. Comparison with that minimizer bounds their norms by its norm and their $F$-costs converge to the minimum. Strict convexity of the squared Euclidean norm on the convex set of minimizers gives uniqueness of the limit. These finitely many strata and their velocity ranges are Borel. Formula (11.2), using a fixed proportional split when the current norm vanishes, gives a Borel allocation. Finite integral action implies $j\in L^2$. Integrating the selected minimum proves the equivalence of (10.2) and (11.1).

## 12. Proof of uniform quotient convergence

### 12.1. Mobility estimates and lower bound

Define $E_\varepsilon$ by dividing the physical action by $\varepsilon L$. Its infimum is $d_\varepsilon^2/(\varepsilon L)$. Equivalently the mobilities in its denominators are the physical mobilities multiplied by $\varepsilon L$, namely

$$
\begin{aligned}
 b_{ih}^\varepsilon&=\varepsilon L c_{ih}\Lambda(p_i/m_i,z_h/(\varepsilon r_h)) &&(ih\in E_s),\\
 b_{hk}^\varepsilon&=L c_{hk}\Lambda(z_h/r_h,z_k/r_k) &&(hk\in E_f),\\
 b_{ij}^\varepsilon&=\varepsilon L c_{ij}\Lambda(p_i/m_i,p_j/m_j) &&(ij\in E_b).
\end{aligned}
$$

The last mobilities are $O(\varepsilon L)$ uniformly over $\Delta$. On an edge $ih$ put $a=p_i/m_i$, $\lambda=z_h/r_h$ and $M=\max(1,\max_i m_i^{-1})$. For large $L$, take $\sigma=e^{-\sqrt L}$ and $\beta=(1-L^{-1/2}-(\log M)/L)^{-1}$. If $\lambda\ge\sigma$, then $\lambda/\varepsilon>M$. Monotonicity in $a$ and the mean formula give

$$
 b_{ih}^\varepsilon/c_{ih}\le \frac{L(\lambda-\varepsilon M)}{L+\log\lambda-\log M}\le\beta\lambda .
$$

For $\lambda<\sigma$, monotonicity gives the bound at $\sigma$. Thus on the whole simplex,

$$
 b_{ih}^\varepsilon(P)\le\beta c_{ih}(z_h/r_h+\sigma),\qquad \beta\longrightarrow1,\quad \sigma\longrightarrow0.
\tag{12.1}
$$

For positive inputs the exact formula, filled in continuously at equal densities, is

$$
 b_{ih}^\varepsilon/c_{ih}=\frac{\lambda-\varepsilon a}{1+(\log\lambda-\log a)/L}.
\tag{12.2}
$$

Fix an interior $Q\in\Delta$. On $P\ge Q/L$ coordinatewise, both $a,\lambda$ are bounded above and bounded below by positive multiples of $1/L$, and $\varepsilon a/\lambda=O(\varepsilon L)$. Thus $b_{ih}^\varepsilon/(\kappa_{ih}z_h)=1+O(\log L/L)$ uniformly there. At $Q$ the slow mobilities are at least a positive constant and the fast mobilities at least a positive constant times $L$ for large $L$. Homogeneity and monotonicity multiply these lower bounds by $s$ on $P\ge sQ$ for $0\le s\le1$.

For a sequence with bounded $E_\varepsilon$ and $\varepsilon\to0$, (12.1) bounds the slow currents $j_\varepsilon$ in $L^2$. The leaf–leaf currents obey $\|l_\varepsilon\|_2^2\le O(\varepsilon L)E_\varepsilon$ and tend to zero in $L^2$. Consequently $\dot x_\varepsilon=Aj_\varepsilon+A_bl_\varepsilon$, with $x_\varepsilon=\pi P_\varepsilon$, is bounded in $L^2$. Cauchy–Schwarz gives a common $1/2$-Hölder bound. Pass to a subsequence with uniform $x_\varepsilon\to x$, weak $L^2$ convergence $j_\varepsilon\rightharpoonup j$ and weak-* $L^\infty$ convergence of $z_\varepsilon$ to $z$, using separability of $L^1$. Distributional testing gives $\dot x=Aj$. Nonnegativity and the identities $\sum_{h\in C}z_h=Z_C$ pass by $L^1$ testing. The projected endpoint traces pass by uniform convergence.

For $j\in L^2$ and nonnegative $b\in L^\infty$, the extended perspective is

$$
\int j^2/b=\sup_{\psi\in L^\infty}\int(2\psi j-\psi^2b).
\tag{12.3}
$$

The quadratic inequality gives one bound. For equality clip $j/b$ at magnitude $n$ on $b>0$ and take $n\operatorname{sgn}(j)$ on $b=0$. These integrands increase to the extended cost, so monotone convergence gives equality. Dropping the fast and leaf–leaf costs, the test bound with (12.1) gives

$$
 E_\varepsilon\ge
 \sum_{ih\in E_s}\int_0^1\left[2\psi_{ih}j_{\varepsilon,ih}
 -\psi_{ih}^2\beta c_{ih}(z_{\varepsilon,h}/r_h+\sigma)\right]dt .
$$

The current terms pass by weak $L^2$ convergence and the allocation terms by weak-* $L^\infty$ convergence. Taking the supremum gives $\liminf E_\varepsilon\ge E_0(x,z,j)$, including oscillating allocations and zero limiting masses. The same test with $\beta=1,\sigma=0$ gives lower semicontinuity of $E_0$. The limit constraints require a trace only of $x$.

### 12.2. Attainment and topology

Connectedness gives a fixed linear right inverse $T$ of $A$ on balanced quotient vectors, for instance by routing on a spanning tree. Let $q=\pi Q$. Along a quotient path $x\ge s q$, allocate each $Z_C$ in proportions $Q_h/q_C$. Each $z_h\ge sQ_h$, so a balanced velocity $v$ lifted to $Tv$ has instantaneous cost at most $C_0|v|^2/s$. Here and below $C_0$ denotes a finite graph-dependent constant independent of $\varepsilon$ and may change between bounds.

The curve $x+t^2\delta(q-x)$, for $0\le t\le1$, joins $x$ to $x^\delta=(1-\delta)x+\delta q$ with floor $t^2\delta q$ and squared velocity $4t^2\delta^2|q-x|^2$. Its action is $O(\delta)$. Connecting through $q$ gives finiteness. For $d=|x-y|>0$ small, join the mixtures $x^\delta,y^\delta$ by a straight segment with floor $\delta q$, costing $O(d^2/\delta)$ on unit time. Concatenating on thirds multiplies each part's action by three. Taking $\delta=d$ gives $D(x,y)\le C_0\sqrt d$. Conversely $E_0\ge\|j\|_2^2/K$ and $\dot x=Aj$ give $D(x,y)\ge |x-y|/(\|A\|\sqrt K)$.

The constant path has zero cost and time reversal gives symmetry. Concatenating curves of actions $E_1,E_2$ on intervals of lengths $s,1-s$ costs $E_1/s+E_2/(1-s)$, with infimum $(\sqrt{E_1}+\sqrt{E_2})^2$. The zero-action cases follow by limits of the durations. Taking infima gives the triangle inequality. With the local upper bound it implies joint continuity. Minimizing triples are compact in the senses of §12.1 by $\dot x=Aj$ and the current bound. Limit admissibility and lower semicontinuity give an attained minimum of (11.1) and hence of (10.2).

### 12.3. Recovery with the actual endpoint lifts

Take any finite-action triple $(x,z,j)$ in (11.1), with endpoints $x_0,x_1$. Take physical endpoints $X_\varepsilon,Y_\varepsilon$ whose projections tend to these values. Let $P=(p,z)$ be the measurable full state. Extend $x$ constantly on the two half-lines outside $[0,1]$, extend $j$ by zero and extend $z$ by constant allocations of the corresponding endpoint component totals. The extensions have zero added action and satisfy $\dot x=Aj$ distributionally because $x$ is continuous at the endpoints. Convolve with a nonnegative smooth kernel of integral one supported on $[-\eta,\eta]$, obtained by dilating a fixed kernel. The convolutions $P^\eta,x^\eta,j^\eta$ preserve the simplex, $x^\eta=\pi P^\eta$ and $\dot x^\eta=Aj^\eta$. They obey

$$
 \|x^\eta-x\|_\infty\le C_0\sqrt{\eta}\|\dot x\|_2,\qquad
 \|j^\eta\|_2\le\|j\|_2,\qquad
 \|\dot z^\eta\|_{L^2(0,1)}\le C_0/\eta .
$$

The bounds use the Hölder estimate on the extended path, convolution of the zero-extended current, and the differentiated kernel's $L^1$ norm with $0\le z_h\le1$, respectively. Convexity of the perspectives and Jensen's inequality bound the mollified action on $[0,1]$ by the original action, since the extended action vanishes outside that interval.

Mix $P_m=(1-\delta)P^\eta+\delta Q$ and set $j_m=(1-\delta)j^\eta$, with $\delta>0$. The projected continuity equation is preserved. Let $T_f$ be the combined incidence right inverse on the zero-sum vectors of each fast component, built by tree routing and acting on the zero space for singletons. The residual $R=\dot P_m-B_sj_m$ has zero leaf entries and zero sum on each fast component since $\pi R=0$. With $k_m=T_fR$ and $l=0$, full continuity is exact. The residual uses only $\dot z_m$ and the hub part of $B_sj_m$. Since $P_m\ge\delta Q$,

$$
 \|k_m\|_2^2\le C_0(\eta^{-2}+\|j\|_2^2),\qquad
 E_\varepsilon^f(P_m,k_m)\le \frac{C_0(\eta^{-2}+\|j\|_2^2)}{L\delta}.
\tag{12.4}
$$

The slow action after mixing in (11.1) is at most $1-\delta$ times the mollified cost because the currents scale by $1-\delta$ and each allocation dominates $(1-\delta)z_h^\eta$. For $\delta\ge1/L$, (12.2) bounds the middle slow cost in $E_\varepsilon$ by $(1+O(\log L/L))(1-\delta)E_0(x,z,j)$.

The endpoint lifts can differ by order one within a fiber. At the entry write $U=P_m(0)-X_\varepsilon$ and $s=(t/\tau)^2$ on $[0,\tau]$. Use

$$
\begin{aligned}
P_{\rm entry}&=X_\varepsilon+sU,\\
j_{\rm entry}&=\dot s\,T(\pi U),\\
k_{\rm entry}&=\dot s\,T_f(U-B_sT(\pi U)),\qquad l_{\rm entry}=0 .
\end{aligned}
$$

The residual lies in $\ker\pi$, giving exact full continuity. The exit is the reversed construction from $Y_\varepsilon$. The floor on each connector is $s\delta Q$. From $\int_0^\tau\dot s^2/s\,dt=4/\tau$, the slow and fast costs are bounded respectively by

$$
 \frac{C_0|\pi U|^2}{\delta\tau},\qquad \frac{C_0}{L\delta\tau},
\tag{12.5}
$$

using bounded $|U|$. Each $|\pi U|$ is bounded by a constant times $\delta+\sqrt\eta$ plus the relevant projected endpoint error.

For every rate of endpoint convergence use

$$
 \eta=L^{-1/4},\qquad
 \delta=\max\{L^{-1/8},|\pi X_\varepsilon-x_0|,|\pi Y_\varepsilon-x_1|\},
 \qquad \tau=\sqrt\delta .
$$

Then $\delta\ge1/L$ for large $L$, $\sqrt\eta\le\delta$, and $|\pi U|=O(\delta)$. The connector costs are $O(\sqrt\delta)$ and $O(L^{-13/16})$. The middle fast cost tends to zero with its $\eta^{-2}$ term $O(L^{-3/8})$. Traverse the middle on $[\tau,1-\tau]$ by a linear time change multiplying currents and action by $(1-2\tau)^{-1}$ and tending to the identity. The path is absolutely continuous, meets the exact physical endpoints and is strictly positive on $(0,1)$. Its action has upper limit at most $E_0(x,z,j)$.

The projected paths converge uniformly by the mollification bound, continuity of $x$ and the mismatch estimate. Slow currents converge strongly in $L^2$ by convolution of the zero extension, vanishing mixing and continuity of shrinking-interval rescaling extended by zero. The rescaling convergence follows first for continuous functions and then by density and the uniform operator bound, including the current's time factor. The squared $L^2$ norm of the connector currents is $O(\delta^2/\tau)$. Allocations converge strongly in each finite $L^p$ by the approximate identity, the same rescaling argument and bounded allocations on the shrinking connectors. They also converge weak-* in $L^\infty$. The lower bound gives convergence of actions to $E_0(x,z,j)$.

### 12.4. From moving endpoints to uniform convergence

Recover a minimizing triple for the upper limit. For the lower limit take admissible curves with currents within $o(1)$ of the infimum of $E_\varepsilon$. The upper construction bounds their actions. On a subsequence realizing a finite lower limit, §12.1 gives an admissible limit with the projected endpoints and cost at least $D(x_0,x_1)^2$. This proves moving-endpoint convergence of squared rescaled distances and hence of distances. If (10.3) failed, some sequence of endpoint pairs would have error bounded away from zero. A subsequence of their projections converges in the compact $\Delta_q\times\Delta_q$, contradicting moving-endpoint convergence and joint continuity of $D$. Fixed leaf–leaf edges are allowed because their currents vanish in the lower bound and recovery uses only slow and fast hub edges.

## 13. Fibers and disconnected slow quotient graphs

**Proposition 13.1 (Physical scale on a collapsed fiber).** If $\pi X=\pi Y$, then $d_\varepsilon(X,Y)\le C_0\sqrt\varepsilon$ uniformly on fibers, even for a disconnected slow quotient graph. For fixed distinct lifts in the same fiber the order is exactly $\sqrt\varepsilon$.

*Proof.* Keep the leaves and component totals fixed. In each fast component of mass $Z_C>0$, interpolate from the initial allocation to $Z_C\theta$, with fixed positive proportions $\theta$, using $s=t^2$. The coordinate floor $sZ_C\theta_h$ gives a fast scaled mobility at least $c_0 LsZ_C$ on each internal edge. Tree routing gives a current bounded by $C_0\dot s Z_C$. The contribution to $E_\varepsilon$ is $O(Z_C/L)$. Components with zero mass, a single hub, or coincident endpoint allocations may be kept constant. Reverse the construction from the other endpoint, joining the two paths on half intervals. This bounds the physical action by $C_0\varepsilon$. Conversely the physical mobilities are at most $C_0/\varepsilon$ for $0<\varepsilon<1$, since $\Lambda\le\max$. Integrated continuity and Cauchy–Schwarz give $d_\varepsilon(X,Y)\ge c_0\sqrt\varepsilon\,|X-Y|$.

**Proposition 13.2 (Component masses and the endpoint qualification).** For each connected component $K$ of the slow quotient graph, including isolated vertices, let $M_K(x)=\sum_{w\in K}x_w$. The quotient action conserves every $M_K$. If the limiting endpoint projections have different component masses, the scaled distances diverge to $+\infty$. If the physical endpoints have exactly matching slow-component masses at each $\varepsilon$, the rescaled distances converge to the block distance, uniformly on the equal-mass relation for physical endpoint pairs. Matching masses only in the limit is insufficient for moving endpoints.

*Proof.* In the projected continuity equation only the leaf–leaf currents crossing $K$ can change $M_K$. Thus for every finite-action curve with physical endpoints $X,Y$,

$$
 |M(\pi Y)-M(\pi X)|\le C_0\|l\|_2\le C_0\sqrt{\varepsilon L E_\varepsilon}.
\tag{13.1}
$$

A nonzero limiting difference implies divergence. If the full graph has separate components, a physical transfer across them is impossible. More generally finiteness of the physical distance is equivalent to equality of endpoint masses on each full-graph component. Necessity follows by continuity and sufficiency follows by interpolating quadratically to a positive reference allocation on each positive-mass component and routing on its tree. Monotonicity of the physical mobilities as $\varepsilon$ decreases bounds the distance above by its value at $\varepsilon=1$. In particular a fixed nonzero slow-component mass transfer compatible with the full graph has physical distance of order one by (13.1).

On a slice with equal component masses $M_K$, the squared quotient distance is

$$
 \sum_{K:M_K>0} M_K\,D_K(x|_K/M_K,y|_K/M_K)^2 ,
\tag{13.2}
$$

where $D_K$ is the connected mass-one quotient metric, with value zero on singleton quotient blocks. The action separates into blocks and is homogeneous of degree one when masses and currents are scaled together. Independent unit-time minimizers attain (13.2). Across slices the quotient action is infinite. The lower bound of §12.1 applies on the full graph. For the upper bound suppress all crossing leaf–leaf currents. If endpoint masses agree block by block at each $\varepsilon$, normalize the positive-mass blocks and apply Theorem 10.1 on each nonsingleton block. If a block has positive limiting mass the normalized projections converge, so this supplies the moving-endpoint upper bound there. A block whose mass tends to zero has uniformly bounded mass-one scaled cost multiplied by its vanishing mass. An isolated leaf has no cost and an isolated fast component uses Proposition 13.1. This proves moving-endpoint convergence on the pairwise matching-mass relation. Formula (13.2) is continuous on that compact relation because the mass-one distances are bounded. The subsequence argument of §12.4 gives uniform convergence there.

For the claimed obstruction with matching limiting masses, join leaves $a,b$ by a unit leaf–leaf edge and attach one hub $h$ only to $a$, with unit parameters. In $(a,b,h)$ coordinates take $X=(1,0,0)$ and $Y_\varepsilon=(1-q,q,0)$, where $q\to0$. The projections converge to the same point. The $ab$ current alone carries $\dot p_b$, and $p_a\le1-p_b$. Monotonicity gives a lower bound on the physical action by the one-edge action with mobility $\Lambda(1-p_b,p_b)$. Integrating its speed gives a distance lower bound $\int_0^q\Lambda(1-s,s)^{-1/2}\,ds$, also for nonmonotone paths by the chain rule for bounded truncations of the integrand. Keeping $h$ at zero and using constant-speed parametrization attains it. The integral is asymptotic to $q\sqrt{\log(1/q)}$, by the explicit mean and differentiation of that asymptotic at zero. Taking $q=k\sqrt\varepsilon$ with $k>0$ gives scaled distance tending to $k/\sqrt2$. Taking $q=\sqrt\varepsilon\,L^{1/4}$ gives divergence even though $q=o(\sqrt{\varepsilon L})$. The general moving-endpoint asymptotics for nonzero component-mass mismatches tending to zero remain open here.

## 14. Exact coefficients on the unit chain

**Theorem 14.1 (Free allocation and its forced switch).** On the chain $a$–$h_1$–$h_2$–$b$, with both leaf masses, both $r_h$ and all three conductances equal to one, take quotient endpoints $(u,1-u,0)$ and $(u+\Delta_*,1-u-\Delta_*,0)$, with $0\le u<1$ and $0<\Delta_*\le1-u$. The squared quotient distance is $16\Delta_*$. Every minimizing unit-time triple in (11.1) has left and right essential allocation limits $(0,\Delta_*)$ and $(\Delta_*,0)$ at time $1/2$.

*Proof.* There is one fast component and the slow currents are fixed by leaf velocities $v_a,v_b$. Write $\xi=p_a-p_b$ and $Z=1-p_a-p_b$. By $|v_a|+|v_b|=\max(|v_a-v_b|,|v_a+v_b|)$, the optimized density is

$$
 g(Z,v)=\frac{(|v_a|+|v_b|)^2}{Z}=\frac{\max(|\dot\xi|,|\dot Z|)^2}{Z}.
\tag{14.1}
$$

The horizontal displacement is $d=2\Delta_*$. For a finite-action competitor the peak $H=\max Z$ is positive because all velocities vanish almost everywhere on $Z=0$. At $Z>0$,

$$
 \frac{\max(|\dot\xi|,|\dot Z|)}{\sqrt Z}\ \ge\
 \frac{\dot\xi}{\sqrt H}+\left(\frac1{\sqrt Z}-\frac1{\sqrt H}\right)|\dot Z|.
\tag{14.2}
$$

The coefficients are nonnegative and sum to $1/\sqrt Z$. The horizontal term integrates to $d/\sqrt H$. Split at a peak time. On each side the weighted vertical variation is at least $\int_0^H(1/\sqrt z-1/\sqrt H)\,dz=\sqrt H$, by the chain rule with bounded truncations of the weight and monotone convergence. Length is at least $d/\sqrt H+2\sqrt H\ge4\sqrt{\Delta_*}$. Unit-time action is at least length squared by Cauchy–Schwarz.

The attaining curve is

$$
\begin{array}{c|ccc}
 & Z & p_a & p_b\\ \hline
0\le t\le 1/2 & 4\Delta_*t^2 & u & 1-u-Z\\
1/2\le t\le 1 & 4\Delta_*(1-t)^2 & u+\Delta_*-Z & 1-u-\Delta_*
\end{array}
$$

and its leaves remain nonnegative. Allocate $(z_1,z_2)=(0,Z)$ on the ascent and $(Z,0)$ on the descent. Only $b$ moves on the ascent and only $a$ moves on the descent, so the splits attain (11.2). Its speed is $4\sqrt{\Delta_*}$ almost everywhere and its action is $16\Delta_*$.

For any minimizer the height bound forces $H=\Delta_*$. The positive weight on $0<Z<H$ forces monotone ascent and descent by equality in vertical variation, using the vanishing derivative almost everywhere on each level set. On $0<Z<H$ equality in (14.2) gives $\dot\xi=|\dot Z|$. This accounts for the whole horizontal increment $2H$. At height $H$ equality forces $\dot\xi\ge0$, so $\dot\xi=0$ there almost everywhere. Equality in Cauchy–Schwarz forces constant positive speed, excluding waiting at zero and at the peak. On the ascent and descent $|\dot Z|/\sqrt Z=4\sqrt{\Delta_*}$, so integrating the derivative of $\sqrt Z$ on the positive portions and using continuity gives the displayed profile and time $1/2$. It follows that the only moving leaf on either side has nonzero velocity almost everywhere there. Formula (11.2) now forces the specified one-sided essential limits. The displayed representative has ordinary one-sided limits. Values of measurable allocations on null sets are arbitrary.

**Theorem 14.2 (Equal allocation on the same chain).** Prescribe $z_1=z_2=Z/2$ in the action (11.1) on the unit chain of Theorem 14.1. If $\min(u,1-u-\Delta_*)\ge\Delta_*/\pi$, the equal-allocation squared distance is $8\pi\Delta_*$. In particular at $u=\Delta_*=1/3$ the same chain and endpoint pair have squared distances $16/3$ with optimized allocation and $8\pi/3$ with prescribed equal allocation.

*Proof.* The squared speed becomes $2(v_a^2+v_b^2)/Z=(\dot\xi^2+\dot Z^2)/Z$, the limiting action of the star in Theory #185 with conductances $1/2,1/2$ and unit hub coefficient. The cycloid bound can also be seen directly. At $Z>0$, the vector $(1/\sqrt H,\sqrt{1/Z-1/H})$ has norm $1/\sqrt Z$. Applying Cauchy–Schwarz to $(\dot\xi,|\dot Z|)$, integrating and splitting the vertical traversal as in (14.2) gives the length bound

$$
 \frac{d}{\sqrt H}+2\int_0^H\sqrt{1/z-1/H}\,dz
 =\frac{d}{\sqrt H}+\pi\sqrt H\ \ge\ 2\sqrt{\pi d}.
$$

The integral uses $z=H\sin^2\theta$ and equality in the height bound occurs at $H=d/\pi$. With $\rho=d/(2\pi)=\Delta_*/\pi$, the cycloid

$$
 \xi-\xi(0)=\rho(\theta-\sin\theta),\qquad
 Z=\rho(1-\cos\theta),\qquad \theta=2\pi t
$$

has this height and constant speed $2\sqrt{\pi d}$. It stays feasible because $0\le\xi-\xi(0)\le d$, $Z\le2\rho$, and the stated endpoint mass condition gives both $p_a,p_b\ge0$. It attains action $4\pi d=8\pi\Delta_*$.

The exact-endpoint recovery in §12.3 applies to the discontinuous minimizing allocation of Theorem 14.1. For comparison, if each leaf is instead joined to both linked hubs by conductance $1/2$, with the same hub mass coefficients, the aggregate mobility per leaf is $Z/2$ for every split. On that different attachment pattern the equal-allocation formula is the optimized value. The graphs have the same unweighted quotient adjacency and total conductance from each leaf to the component. The distribution of the attachments among the hubs changes the quotient action.

## 15. Sources for the direct hub extension

The physical convention and the feasible star cycloid are from Theorems 2.1 and 3.1 of Theory #185. [Pinned manuscript at #185](https://github.com/the-omega-institute/trureturing-source-theories/blob/b6db07e53c975eea803dfeef0da46af03c76defc/docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md)

The closed-simplex slow mobility comparison, incidence formulation and boundary connector without hub–hub edges are from Theorem 6.1 of Theory #186. When every fast component is a singleton, (11.1) recovers its slow action. [Pinned multi-hub proof at #186](https://github.com/the-omega-institute/trureturing-source-theories/blob/b3dcb187fd3379677d238b432da7ebfec4f6314f/docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md#6-logarithmic-mean-transport-with-several-vanishing-hubs)

## 追加锚（本行以下为增补区）

## 16. Critical and mixed hub conductances

This continuation of §§10–15 allows a direct hub edge to keep a finite mobility at the scale $\sqrt{\varepsilon\log(1/\varepsilon)}$. Write $L=\log(1/\varepsilon)$. A leaf $i$ has mass $m_i>0$ and a hub $h$ has mass $\varepsilon r_h$ with $r_h>0$. On the closed probability simplex $\Delta$, write $P=(p,z)$ and $u_v=P_v/m_v^\varepsilon$. The logarithmic mean $\Lambda(a,b)=\int_0^1 a^{1-t}b^t\,dt$ extends continuously by zero when either argument is zero. Use $\Psi(j,b)=j^2/b$ with $\Psi(0,0)=0$ and $\Psi(j,0)=+\infty$ for $j\ne0$.

Orient each edge once, with incidence $\partial$ positive at its receiving end. The squared distance $d_\varepsilon^2$ minimizes the integral of $\sum_{vw}\Psi(J_{vw},c_{vw}^\varepsilon\Lambda(u_v,u_w))$ over absolutely continuous probability paths satisfying $\dot P=\partial J$. For total physical mass $M_\varepsilon$, the reversible weights of the continuous-time generator are $c_{vw}^\varepsilon/M_\varepsilon$ and the relative densities are $M_\varepsilon u_v$. Homogeneity cancels $M_\varepsilon$, and counting each unoriented edge once absorbs the factor $1/2$ of the oriented sum. If the generator $Q_{\rm phys}$ is written as a Markov kernel $I+\alpha Q_{\rm phys}$ for sufficiently small $\alpha>0$, the kernel metric is the continuous-time metric divided by $\sqrt{\alpha}$. Dividing the physical energy by $\varepsilon L$ multiplies the mobilities by $\varepsilon L$. [Maas](https://arxiv.org/abs/1102.5238v2) · [Erbar–Maas](https://arxiv.org/abs/1111.2687v2)

All conductances are finite and nonnegative at finite $\varepsilon$. For **every potential leaf–hub edge** $ih$, assume $c_{ih}^\varepsilon\to c_{ih}\in[0,\infty)$. Retain it exactly when $c_{ih}>0$. All leaf–leaf conductances are uniformly bounded and their edges are in the vanishing set $V_0$. On each potential hub–hub edge suppose $a_e^\varepsilon=Lc_e^\varepsilon\to a_e\in[0,\infty]$. Put it in $V_0$ for $a_e=0$, in the retained set $R$ for $0<a_e<\infty$, and in the fast set $F$ for $a_e=+\infty$. Include the retained leaf–hub edges in $R$ and the other leaf–hub edges in $V_0$. The leaf–hub assumption excludes an additional genuinely fast mechanism. For example, on the retained unit edges $a$–$h_1$, $b$–$h_1$ and $b$–$h_2$, adding $a$–$h_2$ of conductance $L$ makes the scaled squared distance from $e_a$ to $e_{h_2}$ at most $O(1/L)$ by the two-vertex star calculation in Theorem 2.1. With that extra edge omitted, the connected retained graph gives a positive limit.

Let $\pi$ keep all leaf probabilities and the hub probability totals of the components of $(H,F)$, including singletons. Put $A=\pi\partial_R$. The retained mobilities of a lift $P$ are

$$
 b_{ih}(P)=c_{ih}z_h/r_h,\qquad b_{hk}(P)=a_{hk}\Lambda(z_h/r_h,z_k/r_k).
$$

For an absolutely continuous projected path $x$ use measurable $P\in\Delta$ with $\pi P=x$ almost everywhere, and $J\in L^2$ with $\dot x=AJ$. Write $f(P,J)=\sum_{e\in R}\Psi(J_e,b_e(P))$. An edge of $R$ internal to a fast component has zero projected incidence and its optimal current is zero.

**Theorem 16.1 (Closed-simplex limit for critical and mixed rates).** Suppose the retained graph on the contracted vertices is connected. The minimum of $\int_0^1 f(P,J)\,dt$ over the above pairs with given projected endpoints is attained. Its square root $D$ is a continuous metric on $\pi\Delta$, and $D(\pi X,\pi Y)$ is a continuous pseudometric on $\Delta$ with zero pairs exactly $\pi X=\pi Y$. In particular,

$$
\sup_{X,Y\in\Delta}\left|\frac{d_\varepsilon(X,Y)}{\sqrt{\varepsilon L}}-D(\pi X,\pi Y)\right|\longrightarrow0.
\tag{16.1}
$$

Every finite-action pair has recovery with convergence of the scaled action, the exact physical endpoints $X_\varepsilon,Y_\varepsilon$ whenever their projections tend to the prescribed endpoints, and strictly positive coordinates at every interior time. The recovery converges uniformly in projection, strongly in $L^2$ on retained currents, and strongly in every finite $L^p$ on the full states. With $F=\varnothing$, the projection is the full state and convergence is uniform there, each hub velocity enters the continuity equation, and the limit is a metric on the full simplex.

**Proposition 16.2 (Effective action and active incidence).** The pointwise effective integrand and its dual are

$$
g(x,v)=\min_{\pi P=x,\,AJ=v} f(P,J)
=\sup_\phi\left[2\phi\cdot v-\max_{\pi P=x}\sum_{e\in R}b_e(P)(A^\top\phi)_e^2\right].
\tag{16.2}
$$

The finite minimum admits a Borel minimizing allocation and current. At fixed $P$ let $L_P=A\operatorname{diag}(b(P))A^\top$. For $v\in\operatorname{ran}L_P$ the minimum is $v^\top L_P^\dagger v$, attained by $J=\operatorname{diag}(b(P))A^\top L_P^\dagger v$. Off this range the cost is $+\infty$. The range is the incidence image of the edges of positive mobility, so it consists of velocities balancing on every active component, including isolated vertices. At fixed $x$ the finite domain of $g$ is the incidence image of the maximal active graph, realized by any split assigning positive proportions within each component of positive total mass.

**Proof.** On the positive quadrant the Hessian of $a^{1-s}b^s$ has quadratic form $-s(1-s)a^{1-s}b^s(da/a-db/b)^2$ for $0<s<1$. Integration gives concavity of $\Lambda$, and the weighted arithmetic–geometric mean inequality gives $\Lambda(a,b)\le(a+b)/2$. Each summand of $f$ is the supremum of $2uJ_e-u^2 b_e(P)$ over $u\in\mathbb R$. Thus $f$ is closed and jointly convex. Its bounded mobilities imply $f\ge |J|^2/K$ for some $K>0$. Compactness of the allocation fiber and this coercivity give attainment at finite value and closedness of the projected epigraph. Linearity of the constraints gives convexity of $g$. Maximizing first over each edge current gives the conjugate in $v$ with pairing $2\phi\cdot v$ and the attained maximum over the compact allocation fiber in (16.2). Biconjugacy gives the formula, including infinite values. At fixed $P$ the displayed potential current is feasible on $\operatorname{ran}L_P$. Pairing with the potential gives weighted orthogonality to divergence-free active currents. A strictly positive proportional split in each positive component activates every edge that any allocation of $x$ can activate.

For the selector, minimize $f+(|P|^2+|J|^2)/n$ on the same fiber. The minimizer is unique at finite $g$. Its membership in any closed subset is equality of the unrestricted regularized value and the value restricted to that subset. Both values are lower semicontinuous by the same compactness of bounded sublevels, so the unique minimizer is Borel. Comparison with the minimum-norm minimizer of $f$ bounds its norm by that minimum norm and forces its $f$-value to converge to $g$. All subsequential limits are that same minimum-norm minimizer, unique by convexity and strict convexity of the squared norm. Their pointwise limit is Borel. Along a path of finite integrated $g$ the selected current is in $L^2$ by coercivity, giving the same path action. When only leaf–hub edges are retained, set $\alpha_h^2=\sum_i J_{ih}^2/(c_{ih}/r_h)$ over retained attachments. At fixed $J$ the optimal cost on a fast component of mass $Z_C$ is $(\sum_{h\in C}\alpha_h)^2/Z_C$, with split $z_h=Z_C\alpha_h/\sum_{k\in C}\alpha_k$ for positive numerator and mass. Cauchy–Schwarz and the perspective convention give the remaining cases. This recovers Proposition 11.1.

## 17. Proof of the mixed-rate limit

### 17.1. Mobility estimates and weak compactness

Write $b^\varepsilon_e$ for the physical mobility multiplied by $\varepsilon L$. On hub edges it is exactly $a_e^\varepsilon\Lambda(z_h/r_h,z_k/r_k)$. On leaf–leaf edges it is uniformly $O(\varepsilon L)$. For a leaf attachment put $a=p_i/m_i$, $\lambda=z_h/r_h$, and fix $M\ge\max(1,\max_i 1/m_i)$. For positive inputs the scalar identity, independent of conductance, is

$$
\varepsilon L\Lambda(a,\lambda/\varepsilon)
=\frac{\lambda-\varepsilon a}{1+(\log\lambda-\log a)/L}.
$$

At $\lambda=\varepsilon a$ its continuous value is $\varepsilon L a$. With $\sigma=\exp(-\sqrt L)$ and $\beta=(1-L^{-1/2}-\log M/L)^{-1}$, monotonicity first replaces $a$ by $M$. For $\lambda\ge\sigma$ the denominator is at least $\beta^{-1}$ and the numerator at most $\lambda$. Below $\sigma$ monotonicity bounds the expression by its value at $\sigma$. Hence $b_{ih}^\varepsilon\le\beta c_{ih}^\varepsilon(\lambda+\sigma)$. In particular $b_{0,\varepsilon}=\max_{P,e\in V_0}b_e^\varepsilon(P)\to0$, where an empty maximum is zero. On $P\ge Q/L$ for a fixed positive reference simplex point $Q$, the scalar factor relative to $\lambda$ is $1+O(\log L/L)$ because $a,\lambda$ are bounded above and bounded below by positive multiples of $1/L$. On retained attachments the full ratio includes $c_{ih}^\varepsilon/c_{ih}$. On retained hub edges the ratio is $a_e^\varepsilon/a_e$. Thus on this floor $b_e^\varepsilon=(1+o(1))b_e$ uniformly on $R$.

Set $T_\varepsilon=\min(L,\min_{e\in F} a_e^\varepsilon)$ with empty minimum $+\infty$. On $P\ge sQ$ for $0\le s\le1$, monotonicity and homogeneity give lower bounds $\kappa s$ on $R$ and $\kappa s T_\varepsilon$ on $F$. Here $T_\varepsilon\to\infty$ even with different fast rates, and the constant $\kappa>0$ is independent of small $\varepsilon$. The limiting attachment mobility can be positive at $p_i=0<z_h$ whereas the physical mobility vanishes there. The global upper envelope and the relative estimate on the positive floor supply the two controls needed at such states.

A bounded scaled action $E_\varepsilon$ bounds the retained currents in $L^2$ and bounds the squared $L^2$ norm of the vanishing currents by $b_{0,\varepsilon}E_\varepsilon$. Since $\pi\partial_F=0$, the projected paths are bounded in $H^1$. Extract uniform convergence of projections $x_\varepsilon\to x$, weak $L^2$ convergence $J_\varepsilon\rightharpoonup J$ on $R$, and weak $L^2$ convergence $P_\varepsilon\rightharpoonup P$ of the simplex-valued states. The weak limit remains in the simplex by closedness and convexity, and $\pi P=x$ almost everywhere. The projected equation passes to distributions and the projected endpoints pass by uniform convergence.

On $R$ use the upper envelopes $B_e^\varepsilon(P)$ given by the leaf–hub estimate and the exact hub–hub mobilities. These converge uniformly to $b_e(P)$. For each bounded measurable $\psi$ the action term is bounded below by the integral of $2\psi J_{\varepsilon,e}-\psi^2 B_e^\varepsilon(P_\varepsilon)$. The functional $P\mapsto-\int\psi^2 b_e(P)$ is convex and norm-continuous on simplex-valued $L^2$ fields by boundedness and continuity of $b_e$. Extended by $+\infty$ it is weakly lower semicontinuous there. Supremizing after passage to the limit gives $\liminf E_\varepsilon\ge\int f(P,J)$. Indeed clipping $J_e/b_e$ at magnitude $n$ on $b_e>0$ and using $n\operatorname{sign}(J_e)$ at $b_e=0$ gives nonnegative tests increasing to the perspective. The same test with $b_e$ directly gives lower semicontinuity for the limiting action. This argument allows oscillation within fast fibers. When $F$ is empty, a zero hub coordinate forces every incident current to vanish almost everywhere on its zero set. On a zero leaf set the net current vanishes almost everywhere by the level-set property of absolutely continuous functions, and individual limiting currents can cancel there.

### 17.2. Exact moving endpoints and recovery

First take $F=\varnothing$ and a finite-action path $P,J$. Mix with $Q$ at fraction $\delta=\max(1/L,|X_\varepsilon-P(0)|,|Y_\varepsilon-P(1)|)$ and multiply $J$ by $1-\delta$. Joint convexity bounds the mixed limiting action by $(1-\delta)\int f(P,J)$. The physical scaled comparison on the floor $\delta Q$ gives the same bound up to $1+o(1)$. Use a spanning-tree right inverse of $\partial_R$ on zero-sum displacements. At entry put $U=(1-\delta)P(0)+\delta Q-X_\varepsilon$, $\tau=\sqrt\delta$, and $s=(t/\tau)^2$. The connector $X_\varepsilon+sU$ has floor $s\delta Q$ and current given by the right inverse applied to $\dot s U$. Since $\int_0^\tau\dot s^2/s=4/\tau$, its scaled cost is $O(|U|^2/(\delta\tau))=O(\sqrt\delta)$, and its squared current norm is $O(\delta^2/\tau)$. Reverse the corresponding connector at exit. The action on the middle acquires a factor $(1-2\tau)^{-1}$ under affine time compression. This yields exact endpoints, positivity on the open interval, uniform state convergence and strong current convergence. The lower bound gives action convergence.

For general $F$ choose a right inverse $T$ of $A$ on balanced quotient vectors and a right inverse $T_F$ of $\partial_F$ on $\ker\pi$. These come from a spanning tree on the quotient and one within each fast component. Extend $x$ by constants, $P$ by any corresponding constant lifts, and $J$ by zero off the interval. The projected equation has no derivative atom at the joins. Convolve with a nonnegative unit-integral smooth kernel of width $\eta$ to get $P^\eta,J^\eta$. Jensen and integration over the extended line bound their action on $[0,1]$ by the original action, since the extension adds zero action. The projected error is $O(\sqrt\eta\,\|\dot x\|_2)$, $\|J^\eta\|_2\le\|J\|_2$ and $\|\dot P^\eta\|_2=O(1/\eta)$ by the kernel derivative's $L^1$ norm and boundedness of $P$. Mix $P^\eta,J^\eta$ as above, denoting the mixed fields by $P_m,J_m$. Use the fast middle current $T_F(\dot P_m-\partial_R J_m)$, whose argument belongs to $\ker\pi$. Its cost is at most $C(\eta^{-2}+\|J\|_2^2)/(\delta T_\varepsilon)$. The retained cost uses the same interior comparison as before.

Connect $X_\varepsilon$ to $P_m(0)$ with the same quadratic parameter. For $U=P_m(0)-X_\varepsilon$ route $\dot s T\pi U$ on $R$ and $\dot s T_F(U-\partial_R T\pi U)$ on $F$. The respective costs are $O(|\pi U|^2/(\delta\tau))$ and $O(1/(\delta\tau T_\varepsilon))$, using bounded full displacement even when the endpoint allocations differ by order one. Use the reversed connector at exit. Choose

$$
\eta=T_\varepsilon^{-1/4},\qquad
\delta=\max\{T_\varepsilon^{-1/8},|\pi X_\varepsilon-x(0)|,|\pi Y_\varepsilon-x(1)|\},
\qquad\tau=\sqrt\delta .
$$

Then $\delta\ge1/L$ for small $\varepsilon$, $|\pi U|=O(\delta)$, and the fast middle and connector costs are $O(T_\varepsilon^{-3/8})$ and $O(T_\varepsilon^{-13/16})$. The retained connectors cost $O(\sqrt\delta)$. Compress time on the middle as before. Convolution and mixing converge strongly in finite $L^p$ for states and in $L^2$ for retained currents. The affine compression has the same convergence by approximation with continuous fields and bounded operator norms. On the shrinking connectors the states are bounded and the squared retained current norms are $O(\delta^2/\tau)$. This proves all recovery claims, including uniform projected convergence, exact full continuity and strict positivity on the open interval.

### 17.3. Attainment and uniformity

For the limit problem the same compactness and lower semicontinuity give attainment at finite value. For finiteness and continuity choose $q=\pi Q$. If $x\ge s q$, a split proportional to $Q$ in each component has $P\ge s Q$. A tree routing of $\dot x$ costs at most $C|\dot x|^2/s$. The quadratic connector from $x$ to its $\delta$-mixture with $q$ costs $O(\delta)$, and the straight segment between the mixtures of $x,y$ costs $O(|x-y|^2/\delta)$ at unit time. Concatenate on equal thirds with $\delta=|x-y|$ for small separations to get $D(x,y)\le C\sqrt{|x-y|}$. Routing through $q$ gives global finiteness. Bounded mobility and integrated continuity give $D(x,y)\ge c_0|x-y|$ on a nonsingleton quotient. Reversal gives symmetry, and concatenation on durations proportional to the two lengths gives the triangle inequality. Compactness and recovery prove convergence for any moving endpoint projections. Compactness of the endpoint pair and continuity of $D$ then give (16.1). At fixed $\varepsilon$, the full-incidence compactness argument also gives attainment whenever the physical action is finite.

**Proposition 17.1 (Fibers and disconnected blocks).** Equal projected endpoints admit scaled squared cost at most $C\sum_C Z_C/T_\varepsilon$ with projection held fixed. For a disconnected retained quotient with connected blocks $K$, the scaled distances converge uniformly on the relation of exactly matching block masses at each $\varepsilon$. The squared limit is

$$
\sum_{K:M_K>0} M_K D_K(x_K/M_K,y_K/M_K)^2
$$

on a slice of common block masses $M_K$, with the mass-one distance $D_K$ of each block. Different limiting block masses force divergent scaled distances. Equality of limiting block masses alone allows divergence as well as convergence.

**Proof.** Within a positive-mass fast component route through its fixed positive proportional split by quadratic connectors. For component mass $Z_C$, the fast mobility floor scales as $sZ_C T_\varepsilon$ and the current as $\dot s Z_C$, giving the stated cost. Components of zero mass have zero current. For the block claim, integrating the physical continuity equation across any block boundary and applying Cauchy–Schwarz bounds its endpoint mass difference by $C\sqrt{b_{0,\varepsilon} E_\varepsilon}$ for every admissible path. Only vanishing edges contribute across this boundary. Exact matching allows suppression of those edges for recovery. Each positive block is normalized to mass one and its action scales linearly with its mass. Uniform boundedness of the mass-one distances allows blocks tending to zero. Singleton leaves have zero cost and singleton fast blocks use the fiber estimate. Recovery uses positive allocations within the positive-mass blocks. The lower bound uses the full graph. The displayed block formula is continuous on the compact matched relation, giving uniform convergence by the same moving-endpoint argument.

For a vanishing bridge on the unit-attachment chain $a$–$h_1$–$h_2$–$b$, let $Lc_{h_1h_2}^\varepsilon=t_\varepsilon\downarrow0$ with $t_\varepsilon>0$ and $r_1=r_2=1$. Take leaf-face endpoints with $p_a=u$ and $p_a=u+t_\varepsilon^{1/4}$ for fixed $u\in(0,1)$. The integral of the bridge current is $t_\varepsilon^{1/4}$ and its scaled mobility is at most $t_\varepsilon/2$, so the scaled action is at least $2/\sqrt{t_\varepsilon}$. By contrast a transfer of $q=t_\varepsilon^2$ between the same leaves on this chain has cost $O(q/t_\varepsilon)$ on the squared scale. The positive reference mobilities are at least $\kappa t_\varepsilon$. Use a mixture of fraction $q$, quadratic connectors and a straight mixed middle on fixed time subintervals. The connector displacements and middle displacement are $O(q)$, and the floors are bounded below by a constant times $s q t_\varepsilon$ on the connectors and $q t_\varepsilon$ in the middle. Thus this unmatched pair converges to zero distance.

## 18. Exact finite-critical interpolation on the unit chain

Give $a$–$h_1$–$h_2$–$b$ unit leaf masses, unit hub mass coefficients $r_h$, unit leaf attachments, and a critical coefficient $c>0$ on $h_1h_2$. In coordinate order $(p_a,p_b,z_1,z_2)$, take $X=(u,1-u,0,0)$ and $Y=(u+d,1-u-d,0,0)$ for $0\le u<1$ and $0<d\le1-u$. Write $Z=z_1+z_2$, $\xi=p_a-p_b$, $S=p_a+z_1$, and

$$
 I=\int_u^{u+d}\frac{ds}{\sqrt{\Lambda(s,1-s)}},
 \qquad J_*=\int_0^1\frac{ds}{\sqrt{\Lambda(s,1-s)}} .
$$

The squared integrands have logarithmic growth at $s=0,1$, so both lengths are finite even for zero endpoint leaves. Orient the leaf edges toward the leaves and the bridge toward $h_1$. Incidence gives the leaf currents $\dot p_a,\dot p_b$ and the bridge current $\dot S$ by summing the equations on the $a,h_1$ side. Theorem 16.1 gives the exact finite-critical squared distance

$$
 E(c)=D_c(X,Y)^2=
 \min\int_0^1\left[\frac{\dot p_a^2}{z_1}+\frac{\dot p_b^2}{z_2}+
 \frac{\dot S^2}{c\Lambda(z_1,z_2)}\right]dt .
 \tag{18.1}
$$

**Theorem 18.1 (Strict interpolation and exact endpoints).** For the stated endpoints the following hold.

$$
\begin{aligned}
 16d+\frac{I^2}{c}&\le E(c)
 \le\min\left\{(4+I/\sqrt c)^2,\;(4\sqrt d+\sqrt{d/c}\,J_*)^2\right\},\\
 E(c_1)-E(c_2)&\ge I^2(1/c_1-1/c_2)>0\qquad(0<c_1<c_2),\\
 \lim_{c\downarrow0}cE(c)&=I^2,\qquad
 \lim_{c\to\infty}E(c)=16d .
\end{aligned}
\tag{18.2}
$$

The function $E$ is a continuous decreasing bijection onto $(16d,\infty)$. At the pair $u=d=1/3$ of Theorem 14.1, the fast squared distance is $16/3$ and exactly one finite critical coefficient gives $E(c)=8\pi/3$, the prescribed equal-allocation value of Theorem 14.2.

**Proof.** The leaf cost dominates $\int (|\dot p_a|+|\dot p_b|)^2/Z$, which minimizes to $16d$ by Theorem 14.1. Since $z_1\le S$ and $z_2\le1-S$, the bridge mobility without $c$ is at most $\Lambda(S,1-S)$. Time Cauchy–Schwarz bounds the unweighted bridge action below by the square of the length of its $S$ projection. The chain rule for primitives of $\min(n,\Lambda(s,1-s)^{-1/2})$, followed by monotone convergence, bounds that length below by $I$. Here $\dot S=0$ almost everywhere on the two endpoint levels of $S$. In particular $I\ge\sqrt{2}d$ by the arithmetic-mean bound. Test a $c_1$ minimizer at $c_2$ to get the strict comparison. As a function of $q=1/c$, the value is a finite concave function of $q>0$ by the affine dependence of each finite path cost on $q$.

For the first upper bound empty both leaves into their adjacent hubs, keeping $S$ fixed. If the masses are $m$ and $1-m$, set $(z_1,z_2)=(m,1-m)t^2$ on this leg to get constant speed $2$. Transfer on the hub edge alone at length $I/\sqrt c$ and refill the leaves by reversing the first construction with the final masses, at length $2$. For the second bound, move only $d$ from $b$ to $h_2$, across the bridge, then to $a$. The leaf legs have length $2\sqrt d$ each and the bridge leg has length $\sqrt{d/c}\,J_*$. For either concatenation, a path of speed $f$ and length $\ell$ can be reparametrized with the time map $(\ell+\delta)^{-1}\int_0^t(f+\delta)$ for $\delta>0$, giving energy at most $(\ell+\delta)\ell$. Let $\delta\downarrow0$. This gives the two bounds and the endpoints in (18.2). The rate theorem below quantifies the obstruction from the one-sided essential allocation limits of Theorem 14.1.

For the equal split, use the cycloid $z_i=Z/2$, $Z=(d/\pi)(1-\cos(2\pi t))$ and $\xi-\xi(0)=(d/\pi)(2\pi t-\sin(2\pi t))$. The precise feasibility condition for this path is $\min(u,1-u-d)\ge(d/\pi)(1-\pi/4)$, by evaluating the minimum of each leaf at angle $\pi/2$ or its reflection. Its leaf action is $8\pi d$. The identities $\dot S=\dot\xi/2$, $\Lambda(z_1,z_2)=Z/2$ and $\dot\xi=2\pi Z$ give extra bridge action $2\pi d/c$. Hence $E(c)\le 8\pi d+2\pi d/c$ whenever this cycloid is feasible.

## 19. Sharp large-conductance exponent

**Theorem 19.1 (Sharp cost of the allocation switch).** For every endpoint pair in §18 and every $c>0$,

$$
 E(c)-16d\ge d\min\{2^{-12},(1/12)c^{-2/3}\}.
 \tag{19.1}
$$

For $c\ge64$ the two-sided bound is

$$
 \frac{d}{256}c^{-2/3}\le E(c)-16d
 \le(256/3+2\pi^2)d\,c^{-2/3}.
 \tag{19.2}
$$

In particular $c(E(c)-16d)\to+\infty$. The estimates include endpoints with zero leaf probabilities.

### 19.1. Calibration and defects

**Proof of Theorem 19.1.** For the lower bound divide all masses and currents by $d$. By homogeneity this divides the action by $d$. In normalized coordinates $\xi(1)-\xi(0)=2$, $Z(0)=Z(1)=0$ and $\dot Z=-v_1-v_2$, where $v_1=\dot p_a$, $v_2=\dot p_b$. Let the normalized leaf excess be $e=\int(v_1^2/z_1+v_2^2/z_2)-16$. Finite leaf energy forces both velocities to vanish almost everywhere where $Z=0$, so $A=\max Z>0$. Choose any maximum time $t_0$, and use the sign $s=1$ before $t_0$ and $s=-1$ after it. On $Z>0$ set

$$
 \alpha=1/\sqrt A,\quad \beta=1/\sqrt Z-\alpha,\quad
 W=(\alpha-s\beta,-\alpha-s\beta),\quad r=\sqrt{Z/A},\quad q=z_1/Z .
$$

Take $W=0$ on $Z=0$. Then $W\cdot v=\alpha\dot\xi+s\beta\dot Z$ on $Z>0$ and $W\sqrt Z=(2r-1,-1)$ before the maximum and $(1,1-2r)$ after it. Consequently $\Theta=1-z_1W_1^2-z_2W_2^2$ equals $4qr(1-r)$ before the maximum, $4(1-q)r(1-r)$ after it, and $1$ on $Z=0$. By the chain rule with $\beta$ truncated at $n$ and then dominated convergence,

$$
 \ell_{\rm cal}:=\int W\cdot v=\frac{2}{\sqrt A}+2\int_0^A(1/\sqrt z-\alpha)\,dz
 =\frac{2}{\sqrt A}+2\sqrt A\ge4 .
$$

The domination uses $|\beta\dot Z|\le (|v_1|+|v_2|)/\sqrt Z\le(v_1^2/z_1+v_2^2/z_2)^{1/2}$ at positive height and zero contribution on $Z=0$. Let $R_i=v_i-4z_iW_i$. Completing the square gives

$$
 e=\int(R_1^2/z_1+R_2^2/z_2)+16\int\Theta+8(\ell_{\rm cal}-4).
 \tag{19.3}
$$

All terms are nonnegative. On a vanishing denominator both the velocity and residual vanish almost everywhere. Weighted Cauchy–Schwarz bounds each of $\int_B|R_1\pm R_2|$ and $\int_B|R_1|$ by $\sqrt{Ae|B|}$ on any measurable time set $B$. The last term gives $e\ge16(\sqrt A-1)^2/\sqrt A$. For $e\le1$ it follows that $1/2\le\sqrt A\le2$, then $|A-1|\le(3\sqrt2/4)\sqrt e\le2\sqrt e$.

For $M=\max(|\dot\xi|,|\dot Z|)=|v_1|+|v_2|$, the quotient speed is $M/\sqrt Z$, set to zero on $Z=0$. Its excess over $W\cdot v$ on $Z>0$ is $\alpha(M-\dot\xi)+\beta(M-s\dot Z)\ge\alpha(s\dot Z-\dot\xi)_+$. Its integrated length is at most $\sqrt{16+e}$. Since $\ell_{\rm cal}\ge4$, this gives

$$
 \int (s\dot Z-\dot\xi)_+\le\sqrt A\,e/8 .
 \tag{19.4}
$$

### 19.2. The allocation change in a short interval

Assume $0<\delta\le1/16$ and $e\le\delta^2/16$. Then $|A-1|\le\delta/2$. Set $H=A-2\delta$ and $U=\{Z>H\}$. On $Z\ge H$ we have $7/8\le A\le9/8$, $Z\ge3/4$ and $Z/A\ge6/7$, so $r\ge7/8$. The chain rule for $\min(Z,H)$ on the two sides of $t_0$ gives $\int_{Z\le H}s\dot Z=2H$, since $\dot Z=0$ almost everywhere on the level set. By (19.4) and the net contrast increment $2$,

$$
 \int_U\dot\xi\le 2-2H+\sqrt A\,e/8\le4\delta+4\sqrt e+e/4 .
$$

On $U$, the calibrated part of $\dot\xi$ is $4(z_1W_1-z_2W_2)\ge4\sqrt Z(2r-1)\ge2$. The residual bound gives $2|U|\le4\delta+6\sqrt e+e/4\le6\delta$, so $|U|\le3\delta$.

Take the last hit of $H$ before $t_0$ and the first hit of $H$ afterward. Between them the path stays in $U$. The passage from that last hit to the first subsequent hit of $A-\delta$, and the passage from the last hit of $A-\delta$ to the first hit of $H$ afterward, both stay between the two levels. Each traverses net height $\delta$ in its own direction. The calibrated height velocity has absolute value at most $4\sqrt Z\le8$ and the residual is $-(R_1+R_2)$. For a passage of duration $T$, integration with the appropriate sign gives $\delta\le8T+2\sqrt e\le8T+\delta/2$, so $T\ge\delta/16$.

On both passages $1-r=(A-Z)/(A(1+r))\ge\delta/(2A)$, hence $r(1-r)\ge\delta/4$. If $q>1/4$ almost everywhere on the first passage, the first formula for $\Theta$ and the passage duration would imply $16\int\Theta\ge\delta^2/4>e$. On the second passage the same argument with $1-q$ excludes $q<3/4$ almost everywhere there. Choose interior times $t_-,t_+$ in the two passages with $q(t_-)\le1/4$ and $q(t_+)\ge3/4$. Then $t_+-t_-\le3\delta$ and $z_1(t_+)-z_1(t_-)\ge A/2-3\delta/2$. Between these times $W_1\ge0$ on both sides of $t_0$. Integrating $v_1=4z_1W_1+R_1$ gives $p_a(t_+)-p_a(t_-)\ge-2\sqrt e\ge-\delta/2$. Thus

$$
 S(t_+)-S(t_-)\ge A/2-2\delta\ge1/4.
 \tag{19.5}
$$

This argument allows arbitrarily many height crossings. If $e=0$, (19.5) holds for all such $\delta$ with the time separation tending to zero, contradicting continuity of $S$.

### 19.3. Lower bound and rounded competitor

On the interval of (19.5), $\Lambda(z_1,z_2)\le Z/2\le9/16$. Weighted Cauchy–Schwarz, in product form at zero mobility, gives unweighted bridge action at least $(1/16)/((9/16)3\delta)=1/(27\delta)$. When $0<e\le2^{-12}$ take $\delta=4\sqrt e$. The normalized total excess is at least $e+1/(108c\sqrt e)\ge(1/12)c^{-2/3}$, since $e+k/\sqrt e$ has minimum $3(k/2)^{2/3}$ on $e>0$. When $e>2^{-12}$ the leaf term suffices. Restoring $d$ and taking the infimum yields (19.1). For $c\ge64$ both entries of its minimum dominate $(1/256)c^{-2/3}$.

For the upper bound return to probability coordinates. The fast path has $Z_f=4d\min(t,1-t)^2$, $\dot\xi_f=8d\min(t,1-t)$, and $\xi_f(0)=2u-1$. Its leaves are $(u,1-u-Z_f)$ before the peak and $(u+d-Z_f,1-u-d)$ afterward. It assigns all hub mass to $h_2$ before the peak and $h_1$ afterward. For $0<w\le1/4$ keep this path outside $[b_-,b_+]$ with $b_\pm=1/2\pm w$. On that interval keep $\xi=\xi_f$ and put

$$
 q=\frac{t-b_-}{2w},\qquad \dot Z=(1-2q)\dot\xi_f,\qquad
 Z(b_-)=Z_f(b_-),\qquad (z_1,z_2)=(qZ,(1-q)Z).
$$

The height derivative is odd about $1/2$ and on the first half it is between $0$ and $\dot Z_f$. Hence $Z$ matches both joins and $d/4\le Z\le Z_f\le d$. The leaves $(1-Z\pm\xi)/2$ dominate their fast-path values, so the joined path is nonnegative and absolutely continuous, even at zero endpoint leaves. On the first half $(Z_f-Z)^{\boldsymbol{\cdot}}=2q\dot\xi_f\le4d(t-b_-)/w$, so reflection gives $\int_{b_-}^{b_+}(Z_f-Z)\,dt\le(4/3)dw^2$. The leaf velocities are $q\dot\xi_f$ and $-(1-q)\dot\xi_f$. The new leaf density on the replacement interval is $\dot\xi_f^2/Z$, while the fast density is $16d$. The excess leaf cost is at most $(256/3)dw^2$ by $Z\ge d/4$.

The bridge current vanishes outside the interval. Inside it $\dot S=2q(1-q)\dot\xi_f+Z/(2w)\le2d+d/(2w)\le d/w$. Using $\Lambda(z_1,z_2)=Z\Lambda(q,1-q)$ and $dt=2w\,dq$ gives unweighted bridge cost at most $(8d/w)K$, where

$$
 K=\int_0^1\frac{dq}{\Lambda(q,1-q)}
 =\int_0^1\log\frac{1+x}{1-x}\frac{dx}{x}
 =2\sum_{n\ge0}(2n+1)^{-2}=\pi^2/4.
$$

The change of variable $x=2q-1$ and symmetry give the second integral. The nonnegative logarithm series justifies termwise integration and covers the singularities at both joins. Take $w=c^{-1/3}$ to obtain the upper bound in (19.2).

**Proposition 19.2 (Lower bound across a hub cut).** Partition the hubs as $H_1\sqcup H_2$, with $a$ attached only to $H_1$ and $b$ only to $H_2$, and only hub edges crossing the cut. Take the leaf endpoints of §18 with zero hub masses at both ends. Write $z_i=\sum_{h\in H_i}z_h$, and bound the summed leaf-edge mobilities by $M_i(P)\le z_i$ and the total cut mobility by $M_{\rm cut}(P)\le\Gamma(z_1+z_2)$ for $\Gamma>0$. Then

$$
 E_{\rm graph}-16d\ge d\min\{2^{-12},3(432\Gamma)^{-2/3}\}.
 \tag{19.6}
$$

For hub mobilities $\gamma_e\Lambda(z_h/r_h,z_k/r_k)$ one can take $\Gamma=\max_h(2r_h)^{-1}\sum_{e\ {\rm crossing},\,e\ni h}\gamma_e$ when this maximum is positive. In a simple graph the leaf bounds hold if each attachment has $c_{ih}/r_h\le1$. The bound also holds after contraction of fast components wholly within either side, with the mobility bounds on the lifted allocations.

**Proof.** The leaf-edge sets and cut-edge set are disjoint. Summing continuity gives leaf velocities as the respective leaf inflows and the velocity of $S=p_a+z_1$ as net cut inflow into the $a$ side. The weighted Cauchy–Schwarz inequality on each edge set bounds the action by the pooled leaf action and the cut cost $\int\dot S^2/M_{\rm cut}$. The perspective convention covers zero mobilities. After normalization by $d$, the same calibration and crossing proof applies to the pooled variables, whose time traces are absolutely continuous in both the original and contracted graphs. The interval of (19.5) has cut cost at least $(1/16)/(\Gamma(9/8)3\delta)=1/(54\Gamma\delta)$. For $\delta=4\sqrt e$ the minimum of $e+1/(216\Gamma\sqrt e)$ is $3(432\Gamma)^{-2/3}$. The large-$e$ branch is as before. The formula for $\Gamma$ follows from the arithmetic-mean bound edge by edge. On the contracted graph, pooled variables are sums of projected totals, the summed projected equation still gives exactly the retained cut current, and the estimates use only almost-everywhere bounds on the lift. The chain is the case $\Gamma=c/2$.

## 20. Harmonic endpoints and comparison distances on the same chain

**Proposition 20.1 (Matched harmonic densities at a critical bridge).** On the unit chain of §18 let the physical bridge be $\gamma=c_{h_1h_2}^\varepsilon$ with $L\gamma\to c\in(0,\infty)$. Put $K_2=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ and $H_\gamma=(I_2+\gamma K_2)^{-1}$. For $s=u,u+d$, use leaf densities $U=(s,1-s)/(1+\varepsilon)$ and physical endpoints $(U,\varepsilon H_\gamma U)$. For the electrical Kron distance with matched endpoint leaf densities and the physical distance constrained to harmonic hub densities throughout, respectively, one has

$$
 d_{\rm Kron}^2=\frac{(1+\varepsilon)I^2}{g_{\rm DC}}
 \sim \frac{L I^2}{c},\qquad
 d_{\rm harm}^2\sim\frac{L I^2}{c},
 \qquad g_{\rm DC}=\frac{\gamma}{1+2\gamma}.
 \tag{20.1}
$$

At the same physical endpoints the unrestricted distance satisfies $d_\varepsilon^2\sim\varepsilon L E(c)$. Both squared ratios of the unrestricted distance to the comparison distances are asymptotic to $\varepsilon cE(c)/I^2$.

**Proof.** Since $\mathbf 1^\top H_\gamma=\mathbf 1^\top$, the harmonic lift normalizes with effective diagonal probability masses $1+\varepsilon$ at both leaves. These masses match the leaf densities, and the reduced probabilities are $(s,1-s)$. The dynamic response derivative at zero Laplace frequency is the matrix $I_2+\varepsilon H_\gamma^2$. The Kron squared speed is $(1+\varepsilon)\dot s^2/[g_{\rm DC}\Lambda(s,1-s)]$, giving (20.1) by the one-dimensional length formula. Under the harmonic constraint write $A_\gamma(s)=(s+\gamma)/(1+2\gamma)$. The two hub densities are $(A_\gamma(s),1-A_\gamma(s))/(1+\varepsilon)$. The leaf currents have magnitude $|\dot s|/(1+\varepsilon)$ and the bridge current is $\dot s[1+\varepsilon/(1+2\gamma)]/(1+\varepsilon)$ by the cut equation. Thus the harmonic-constrained squared speed is $\dot s^2$ times

$$
 \frac{1}{1+\varepsilon}\left[
 \frac1{\Lambda(s,A_\gamma(s))}
 +\frac1{\Lambda(1-s,1-A_\gamma(s))}
 +\frac{(1+\varepsilon/(1+2\gamma))^2}{\gamma\Lambda(A_\gamma(s),1-A_\gamma(s))}
 \right].
$$

Multiplying this coefficient by $\gamma$ gives the pointwise limit $1/\Lambda(s,1-s)$ on $(0,1)$. For $\gamma\le1/2$, $A_\gamma(s)\ge s/2$ and $1-A_\gamma(s)\ge(1-s)/2$. Monotonicity and homogeneity bound the square root of the scaled coefficient by a constant times $s^{-1/2}+(1-s)^{-1/2}+\Lambda(s,1-s)^{-1/2}$, which is integrable. The length formula and dominated convergence prove the harmonic asymptotic including $s=0,1$. The exact physical endpoints converge to $X,Y$ of §18. Theorem 16.1 then gives the unrestricted asymptotic.

## 21. Boundary response and entropy production

**Proposition 21.1 (Critical bridge readout and response-equivalent networks).** Prescribe a Laplace-domain boundary voltage or density and zero source in the hub block of the linear equation with conductance Laplacian plus $s$ times physical mass matrix. In a time-dependent heat measurement this means zero interior initial source in the Laplace equation. On the unit chain of §20 the response and its off-diagonal magnitude are

$$
 S_\varepsilon(s)=(1+s)I_2-[(1+s\varepsilon)I_2+\gamma K_2]^{-1},\qquad
 g_\varepsilon(s)=-S_\varepsilon(s)_{ab}=\frac{\gamma}{A(A+2\gamma)},
 \quad A=1+s\varepsilon,\quad s\ge0 .
$$

The limiting unscaled DC response is zero, and $L g_{\rm DC}\to c$. For the known chain $\gamma=A^2g_\varepsilon(s)/(1-2Ag_\varepsilon(s))$ and $LA^2g_\varepsilon(s)\to c$ uniformly for $s\ge0$. Two candidate bridges give separation $|\gamma_2-\gamma_1|/[(A+2\gamma_1)(A+2\gamma_2)]$ in $g_\varepsilon(s)$. This exceeds $2\delta$ exactly when the two closed absolute-error intervals of radius $\delta$ are disjoint. For $\gamma_i=c_i/L$ with distinct fixed $c_i>0$ the separation is asymptotic to $|c_2-c_1|/(LA^2)$ uniformly for $s\ge0$.

In the symmetric network of two unit leaves each attached to both hubs by unit edges, with equal physical hub masses $\varepsilon$, the response is independent of $\gamma$ at every Laplace frequency. At the **hub endpoints** $e_{h_2},e_{h_1}$, the full-state critical squared distance satisfies

$$
 \frac1{2+c/2}\le D_c(e_{h_2},e_{h_1})^2\le \frac{J_*^2}{c}.
 \tag{21.1}
$$

Thus choosing $c_2>(2+c_1/2)J_*^2$ and $\gamma_i=c_i/L$ gives identical boundary response for every $\varepsilon,s$ and different full-state transport distances at those hub endpoints. Every leaf-face distance in this symmetric example is independent of $c$.

**Proof.** The boundary and coupling blocks on the chain are $(1+s)I_2$ and $-I_2$, so the Schur complement gives the first formula. Inversion of $AI_2+\gamma K_2$ gives the scalar formula. At DC the response is $g_{\rm DC} K_2$. Subtraction and $A\ge1$ give the separation and uniform estimates. The derivative at zero is the one used in §20.

More generally write $D_0$ for a grounded hub block before inserting an internal bridge $\gamma b b^\top$ with $b=e_h-e_k$. Write $C$ for the hub-by-boundary coupling and $R_s=(D_0+sM_H)^{-1}$ when the block is positive definite. The rank-one inverse identity inside the Schur complement gives

$$
 S_\gamma(s)-S_0(s)=\frac{\gamma}{1+\gamma b^\top R_s b}(C^\top R_s b)(C^\top R_s b)^\top .
$$

For $\gamma>0$ the response changes exactly when $C^\top R_s b\ne0$, and its signal under excitation $U$ is nonzero exactly when $b^\top R_s C U\ne0$. The DC bridge sensitivity is Dörfler–Bullo, Theorem 3.15, equation (3.25) in arXiv v1. [Dörfler–Bullo](https://arxiv.org/abs/1102.2950v1)

For the symmetric network the columns of $C$ are both $-\mathbf 1$, and $R_s=(2+s\varepsilon)^{-1}I_2$. The response is $(2+s)I_2-[2/(2+s\varepsilon)]\mathbf 1\mathbf 1^\top$ for every $\gamma$. The mobility incident to $h_1$ is $2z_1+c\Lambda(z_1,z_2)\le2+c/2$. Weighted Cauchy–Schwarz across that incidence cut bounds the action below by the first bound in (21.1), since the change in $z_1$ is one. A hub-only transfer gives the upper bound by the length $J_*/\sqrt c$. For leaf-face endpoints, summing the two leaf currents at each leaf bounds the leaf action below by $\int(\dot p_a^2+\dot p_b^2)/Z$ with $Z=z_1+z_2$. Every competitor of this pooled problem lifts by $z_1=z_2=Z/2$ with each leaf current divided equally and zero bridge current, realizing the bound with the prescribed endpoints. At fixed conductances, separately, scaling all $r_h$ by $\lambda>0$ divides all retained mobilities by $\lambda$ and scales the limit distance by $\sqrt\lambda$ on the same probability coordinates and projection. Electrical DC is independent of the masses. Dynamic response may depend on them.

**Proposition 21.2 (Entropy-production readouts).** At positive physical densities $u_v=P_v/m_v^\varepsilon$, the unforced heat entropy production is

$$
 \mathrm{EP}_\varepsilon(P)=\sum_{vw}c_{vw}^\varepsilon(u_v-u_w)(\log u_v-\log u_w).
$$

For a bridge $h_1h_2$ of conductance $\gamma$ at positive $\lambda_i=z_i/r_i$ its contribution satisfies

$$
 \varepsilon L\,\mathrm{EP}^{h_1h_2}_\varepsilon(P)
 =(L\gamma)(\lambda_1-\lambda_2)(\log\lambda_1-\log\lambda_2).
 \tag{21.2}
$$

On the same state, varying only $\gamma$ cancels the unchanged terms in total production and gives the same formula with $L(\gamma_2-\gamma_1)$ for the difference. The signal is sensitive to $\gamma$ exactly when the two positive densities differ. Equal positive densities give zero signal with positive mobility for $\gamma>0$. At fixed $\gamma>0$, the extended production diverges as one density tends to zero with the other fixed positive. Edges of zero conductance have zero production.

**Proof.** Differentiate $\sum_v P_v\log u_v$ under the physical heat edge law $J_{\rm heat}=c_{vw}^\varepsilon(u_w-u_v)$ toward $v$ and pair each current with the logarithmic drop. The additive entropy normalization has zero derivative. On each positive-conductance edge, production is exactly $J_{\rm heat}^2/[c_{vw}^\varepsilon\Lambda(u_v,u_w)]$. Substitution of the hub densities yields (21.2). At a fixed positive state the leaf attachment contribution satisfies

$$
 \frac{\varepsilon L}{L^2}\mathrm{EP}^{ih}_\varepsilon
 =c_{ih}^\varepsilon(z_h/r_h-\varepsilon p_i/m_i)
 \left[1+\frac{\log(z_h/r_h)-\log(p_i/m_i)}{L}\right]
 \longrightarrow c_{ih}z_h/r_h .
$$

In the all-critical setting with positive retained leaf edges these leaf contributions dominate total production on the transport scale. The edge contribution or the difference experiment resolves the bridge coefficient. For positive clamped leaf densities $U_a,U_b$ on the unit chain, the common stationary current is $g_{\rm DC}(U_a-U_b)$. The logarithmic drops telescope to give $\mathrm{EP}_{\rm stat}=g_{\rm DC}(U_a-U_b)(\log U_a-\log U_b)$. Consequently $L\,\mathrm{EP}_{\rm stat}\to c(U_a-U_b)(\log U_a-\log U_b)$, with sensitivity exactly for $U_a\ne U_b$.

## 22. Sources and scope of the critical-rate continuation

Theorems 2.1 and 3.1 and §4 of Theory #185 treat the star, closed-simplex recovery, the feasible cycloid and matched leaf densities with fixed positive conductances. The present matched-density example has vanishing reduced conductance. Theory #186 proves the leaf–hub action without direct hub edges and gives the active-component constraint in Proposition 7.1 and the matched static single-hub surrogate in Theorem 8.2. The present response example uses two physical networks with the same full boundary response and transport between hub endpoints. Theorems 10.1, 14.1 and 14.2 and Proposition 13.2 of Theory #188 supply the fixed-positive hub-conductance case $Lc_{hk}^\varepsilon\to\infty$, the exactly matched disconnected limit, the forced one-sided essential limits and the two exact unit-chain coefficients. Theory #187 concerns Wu's cold Gibbs marginal slice. [Theory #185](https://github.com/the-omega-institute/trureturing-source-theories/pull/185) · [Theory #186](https://github.com/the-omega-institute/trureturing-source-theories/pull/186) · [Theory #187](https://github.com/the-omega-institute/trureturing-source-theories/pull/187) · [Pinned Theory #188](https://github.com/the-omega-institute/trureturing-source-theories/blob/5a6857887dd288b136317ea7c86b69c7e9bbb91b/docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md#10-logarithmic-mean-transport-with-direct-hub-edges)

Maas, Theorem 1.2, Example 2.6 and Lemmas 3.6 and 3.9, and Erbar–Maas, Definition 2.3 and Lemmas 2.9 and 3.1, give the logarithmic-mean transport action, its entropy heat flow, current representation and length reparametrization. Dörfler–Bullo §2.1 and Lemma 2.1 give the static reduction, and Theorem 3.15 gives the DC rank-one update. The earlier local derivation *Dynamic Kron reduction for boundary heat* gives the dynamic Schur complement and invisible antisymmetric hub mode. Here those identities enter the critical-scale bridge readout and hub-endpoint transport separation. [Maas](https://arxiv.org/abs/1102.5238v2) · [Erbar–Maas](https://arxiv.org/abs/1111.2687v2) · [Dörfler–Bullo](https://arxiv.org/abs/1102.2950v1)

Gladbach–Kopfer–Maas Theorems 1.1 and 1.4 concern spatial mesh refinement. Gladbach–Kopfer–Maas–Portinale treat periodic homogenization with geometry-dependent allocation, including the one-dimensional periodic case. Mielke–Stephan's corrected Theorems 5.3 and 5.4 concern tilted EDP convergence for fast–slow reactions with cosh-type dissipation and fast equilibration. The results here concern a fixed graph, unrestricted quadratic logarithmic-mean action, measurable fast-fiber allocations and exact moving probability endpoints. Attribution of the critical and mixed-rate limits, quantitative switch, and critical-scale transport comparisons is scoped to the checked sources. [Scaling limits](https://arxiv.org/abs/1809.01092v3) · [Periodic homogenization](https://arxiv.org/abs/2110.15321) · [One-dimensional homogenization](https://arxiv.org/abs/1905.05757v2) · [Fast–slow reactions](https://arxiv.org/abs/1911.06234v2)

The critical-rate derivation and the sharp-switch derivation were independently audited before this append. Their source SHA-256 digests are respectively 6304013b4caf3dcda011a352bfdaeca5ab4bb0c6e433410d6319f19711a49981 and e27a21573e91d7dcc34f2355c5608775d6003c3eb24390d08ef1d0d27fb0bb7c. The quantitative argument in §19 supplies the sharp power for the upper estimate from the critical-rate derivation.

## 追加锚（本行以下为增补区）

## 23. A positive full-data fibre with different leaf-profile transport

This continuation strengthens the hub-endpoint example of Proposition 21.1 in a different family: the sharp transport coefficient between matched positive leaf profiles varies along a continuum with identical complete boundary heat and dynamic Dirichlet-to-Neumann data. Proposition 21.1, including the independence of its symmetric leaf-face distances from the bridge, retains its stated scope. The observation obstruction also has an exact passive interval-PDE realization. The target inferred from that PDE is the physical logarithmic-mean distance on its calibrated design graph; no identification with the PDE's intrinsic nonlinear transport is used.

### 23.1. Physical models, harmonic preparations and exact data

Let $\theta\in\mathbb R/(2\pi\mathbb Z)$ and set

$$
x_h=\frac45\cos\left(\theta+\frac{2\pi(h-1)}3\right),\qquad
a_h=1+x_h,\quad b_h=1-x_h,\qquad h=1,2,3.
$$

The design graph has leaves $a,b$, hubs $1,2,3$, and exactly the six edges $ah,bh$ with conductances $a_h,b_h$. Here “leaf” denotes the class of §6, not degree one. All conductances lie in $[1/5,9/5]$, and every model has the same connected $K_{2,3}$ topology, no grounds and physical mass matrix $M_\varepsilon=\operatorname{diag}(1,1,\varepsilon,\varepsilon,\varepsilon)$, $0<\varepsilon<1$. For probabilities $P=(p_a,p_b,z_1,z_2,z_3)$ use precisely the action of §6:

$$
\mathcal A_{\varepsilon,\theta}(P,J)
=\int_0^1\sum_{h=1}^3\left[
\frac{J_{ah}^2}{a_h\Lambda(p_a,z_h/\varepsilon)}
+\frac{J_{bh}^2}{b_h\Lambda(p_b,z_h/\varepsilon)}\right]dt,
\qquad
\dot p_i=\sum_hJ_{ih},\quad \dot z_h=-J_{ah}-J_{bh}.
\tag{23.1}
$$

Each undirected edge is counted once; the zero-mobility perspective convention is that of §6. This is the physical reversible-chain normalization, with no further mass or time rescaling.

Fix $f^0=(2/5,3/5)$ and $f^1=(3/5,2/5)$. For $f_a+f_b=1$ put

$$
H_h^\theta(f)=\frac{a_hf_a+b_hf_b}{2},\qquad
N_\varepsilon=1+\frac32\varepsilon,\qquad
P_\varepsilon^\theta(f)
=\frac{(f_a,f_b,\varepsilon H_1^\theta(f),\varepsilon H_2^\theta(f),\varepsilon H_3^\theta(f))}{N_\varepsilon}.
\tag{23.2}
$$

Since $\sum_hx_h=0$, one has $\sum_hH_h^\theta(f)=3/2$. Thus these are strictly positive probability vectors. At both endpoints the leaf densities $f/N_\varepsilon$ and total hidden probability $3\varepsilon/(2N_\varepsilon)$ agree across the entire family. The individual hidden coordinates may differ. They are determined by harmonic extension of the clamped leaf densities, a physical zero-interior-source preparation rule; they are not extra observed interior data. Each harmonic effective leaf mass is $1+3\varepsilon/2$. Harmonicity is imposed on the endpoints, not on the intervening transport paths.

Write $d_\varepsilon(\theta)$ for the distance defined by (23.1) between the two preparations (23.2), and $L=\log(1/\varepsilon)$.

**Proposition 23.1 (Complete graph boundary-data collision).** With zero initial temperature, the full two-input, two-output boundary response at $a,b$ is independent of $\theta$, at every $\varepsilon$ and every positive Laplace frequency, and so is the entire boundary heat impulse matrix at all positive ages. The static response is also common.

**Proof.** If $C_\theta$ has rows $(a_h)_h,(b_h)_h$, then

$$
\sum_hx_h^2=\frac{24}{25},\qquad
C_\theta C_\theta^\top=G=\frac1{25}
\begin{pmatrix}99&51\\51&99\end{pmatrix},\qquad
K_\theta=\begin{pmatrix}3I_2&-C_\theta\\-C_\theta^\top&2I_3\end{pmatrix}.
$$

Eliminating the hub block of $K_\theta+sM_\varepsilon$ gives the Dirichlet-to-Neumann matrix

$$
S_\varepsilon(s)=(3+s)I_2-\frac{G}{2+\varepsilon s},\qquad
S_\varepsilon(0)=\frac{51}{50}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\tag{23.3}
$$

For $s>0$ the full pencil and its Schur complement are positive definite. If $J_B$ is boundary inclusion, the boundary current-to-temperature transfer of $M_\varepsilon\dot u+K_\theta u=J_BI$ is

$$
J_B^\top(K_\theta+sM_\varepsilon)^{-1}J_B=S_\varepsilon(s)^{-1}.
$$

Spectral calculus and uniqueness of the Laplace transform give equality of the full heat matrices at every positive age. Equivalently all sufficiently regular boundary current histories give the same boundary temperatures, and all compatible clamped boundary temperature histories give the same currents. These are zero-initial-state experiments; arbitrary independent hidden initial sources and interior sensors are not supplied. The collision is of complete self and cross data, not merely DC or a finite menu. All six conductances realizing it are positive.

### 23.2. Sharp coefficient and physical recovery for both alternatives

**Theorem 23.2 (Uniform sharp transport on the same-data circle).** Define

$$
t(\theta)=\min_h|x_h(\theta)|,\qquad
k_h=\frac{1-x_h^2}{2},\quad k_*=\max_hk_h=\frac{1-t(\theta)^2}{2},\qquad
D(\theta)=2\sqrt{\frac\pi5}\,[1-t(\theta)^2]^{-1/4}.
$$

Then

$$
\sup_\theta\left|\frac{d_\varepsilon(\theta)}{\sqrt{\varepsilon L}}-D(\theta)\right|\longrightarrow0.
\tag{23.4}
$$

In particular this holds for moving $\theta=\theta_\varepsilon$. Both fixed models

$$
\theta_A=\frac\pi6,\quad x^A=(2\sqrt3/5,-2\sqrt3/5,0),\qquad
\theta_B=0,\quad x^B=(4/5,-2/5,-2/5)
$$

have recovery paths with the actual endpoints (23.2), positive in every coordinate at every time, and with physical actions $\varepsilon L(D_A^2+o(1))$ and $\varepsilon L(D_B^2+o(1))$, respectively, where

$$
D_A=2\sqrt{\pi/5},\quad D_B=2\sqrt{\pi/5}(25/21)^{1/4},\qquad
D_A^2=\frac{4\pi}{5},\quad D_B^2=\frac{4\pi}{\sqrt{21}}.
\tag{23.5}
$$

These alternatives are not permutations of the hidden labels.

**Proof.** The limiting mobilities of the scaled action $\mathcal A_{\varepsilon,\theta}/(\varepsilon L)$ are $c_{ih}z_h$. The following calculation and recovery verify the needed instance of Theorem 6.1 uniformly in this conductance family.

Put $w_h=a_h/2$, $Z=\sum_hz_h$ and $S=p_a+\sum_hw_hz_h$. Write

$$
J_{ah}=-w_h\dot z_h+I_h,\qquad
J_{bh}=-(1-w_h)\dot z_h-I_h,\qquad \sum_hI_h=\dot S.
$$

Expanding and minimizing the remaining quadratic by Cauchy–Schwarz gives the exact squared speed

$$
F_\theta(P,\dot P)
=\sum_h\frac{\dot z_h^2}{2z_h}
+\frac{\dot S^2}{\sum_hk_hz_h}
\ \ge\ \frac{\dot Z^2}{2Z}+\frac{\dot S^2}{k_*Z}.
\tag{23.6}
$$

When $Z>0$, the minimizing currents have $I_h=k_hz_h\dot S/(\sum_lk_lz_l)$; the perspective convention covers the zero set. In particular finite cost on $Z=0$ forces all these currents and velocities to vanish almost everywhere there.

The limiting endpoints are $X=(2/5,3/5,0,0,0)$ and $Y=(3/5,2/5,0,0,0)$. Set $d=1/5$, $q=2$, $k=k_*$, $H=Z/\sqrt q$ and $\xi=(S-2/5)/\sqrt k$. The speed in the pooled problem is $q^{-1/4}\sqrt{(\dot\xi^2+\dot H^2)/H}$, with horizontal displacement $\ell=d/\sqrt k$. For any candidate of finite energy and maximum height $A>0$, Cauchy–Schwarz yields, on $H>0$,

$$
\sqrt{\frac{\dot\xi^2+\dot H^2}{H}}
\ge\frac{\dot\xi}{\sqrt A}
+\sqrt{\frac1H-\frac1A}\,|\dot H|.
$$

The vertical integral on the two sides of a maximum is at least $2\int_0^A\sqrt{1/H-1/A}\,dH=\pi\sqrt A$. This follows first for bounded truncations of the vertical weight by the absolutely continuous chain rule and then by monotone convergence; it allows repeated crossings and nonmonotone horizontal paths. Derivatives vanish almost everywhere on $H=0$ for a finite-energy candidate. Hence its length is at least $q^{-1/4}(\ell/\sqrt A+\pi\sqrt A)\ge2\sqrt\pi(qk)^{-1/4}\sqrt d$. The case $A=0$ cannot join the endpoints. Unit-time energy is at least length squared, giving $4\pi d/\sqrt{2k_*}$.

Choose any $h_*$ attaining $k_*$ and let $r=d/(2\pi\sqrt{k_*})$. Equality is realized by the cycloid, $0\le\phi\le2\pi$,

$$
\begin{aligned}
S&=\frac25+\frac{d}{2\pi}(\phi-\sin\phi),&
z_{h_*}=Z&=\sqrt2\,r(1-\cos\phi),&z_h&=0\quad(h\ne h_*),\\
p_a&=S-w_{h_*}Z,&p_b&=1-S-(1-w_{h_*})Z.
\end{aligned}
\tag{23.7}
$$

It is feasible in the actual simplex. Indeed, if no $x_h$ vanishes, two have the same sign, with magnitudes $u,v\ge t$ and third magnitude $u+v$. Thus $24/25=u^2+v^2+(u+v)^2\ge6t^2$; the zero case is immediate. Therefore $t\le2/5$, $k_*\ge21/50$, and $\max Z\le2/(\pi\sqrt{21})<2/5$. Since $S\in[2/5,3/5]$ and $0<w_h<1$, both leaf probabilities stay strictly positive. Taking $\phi=2\pi t_{\rm path}$ gives constant speed, since $\xi_\phi^2+H_\phi^2=2rH$. Currents from (23.6), with $I_h=0$ off $h_*$, realize equality. The limiting minimum is consequently

$$
E(\theta)=\frac{4\pi}{5\sqrt{2k_*}}=D(\theta)^2.
\tag{23.8}
$$

For the physical lower bound, let $B_{ih}^\varepsilon=\varepsilon Lc_{ih}\Lambda(p_i,z_h/\varepsilon)$, $\sigma=e^{-\sqrt L}$ and $\beta=(1-L^{-1/2})^{-1}$. Monotonicity of the logarithmic mean and $p_i\le1$ give, for sufficiently small $\varepsilon$,

$$
B_{ih}^\varepsilon(P)\le\beta c_{ih}(z_h+\sigma).
\tag{23.9}
$$

For $z_h\ge\sigma$, use $\varepsilon L\Lambda(1,z_h/\varepsilon)=L(z_h-\varepsilon)/(L+\log z_h)\le\beta z_h$; below $\sigma$ use monotonicity at $\sigma$. The constants are uniform in $\theta$. Along $\varepsilon_n\downarrow0$, $\theta_n\to\theta$, bounded scaled actions therefore bound currents and probability derivatives in $L^2$. After extraction, probabilities converge uniformly, currents converge weakly, and endpoints and incidence persist. For any bounded measurable edge field $v$, the dual inequality $J^2/B\ge2vJ-Bv^2$, together with (23.9), passes to the limit and gives the integral of $2vJ-c_{ih}(\theta)z_hv^2$. Its supremum over bounded $v$ is the limiting perspective action, including on zero mobilities. Thus the lower limit is at least (23.8).

For the upper bound and exact physical endpoints, let $(P_\theta,J_\theta)$ be (23.7) and its realizing current. Take $Q=(1,1,1,1,1)/5$, $\delta=1/L$, $\eta=\sqrt\delta$, and

$$
P_\theta^\delta=(1-\delta)P_\theta+\delta Q,\qquad
J_\theta^\delta=(1-\delta)J_\theta.
$$

Every coordinate is at least $\delta/5$, and the limiting action is at most $(1-\delta)E(\theta)$. On this mixed path the exact formula

$$
\frac{B_{ih}^\varepsilon}{c_{ih}}
=\frac{z_h-\varepsilon p_i}{1+(\log z_h-\log p_i)/L}
$$

shows $B_{ih}^\varepsilon/(c_{ih}z_h)=1+o(1)$ uniformly: the logarithmic ratio is $O(\log L)$ and $\varepsilon p_i/z_h\le5\varepsilon L$. Run the mixed path on $[\eta,1-\eta]$ with currents divided by $1-2\eta$.

Both endpoint connectors are physical. Their respective differences from $P_\varepsilon^\theta(f^0)$ and $P_\varepsilon^\theta(f^1)$ are $O(\delta)$ uniformly. On the fixed $K_{2,3}$, a spanning-tree right inverse $T$ of incidence on zero-sum vectors has bounded norm. For the initial connector let $V=T(P_\theta^\delta(0)-P_\varepsilon^\theta(f^0))$, and on $[0,\eta]$ use

$$
P(t)=(1-r_t)P_\varepsilon^\theta(f^0)+r_tP_\theta^\delta(0),\qquad
J(t)=r_t'V,\qquad r_t=(t/\eta)^2.
\tag{23.10}
$$

Then $P(t)\ge r_t\delta Q$ and $B_{ih}^\varepsilon(P(t))\ge r_t\delta B_{ih}^\varepsilon(Q)$, with $B_{ih}^\varepsilon(Q)\to c_{ih}/5$ uniformly and bounded below. Its scaled action is at most

$$
C\frac{\|V\|^2}{\delta}\int_0^\eta\frac{(r_t')^2}{r_t}\,dt
\le C\frac{\delta}{\eta}\longrightarrow0.
$$

For the final connector apply the same construction from $P_\varepsilon^\theta(f^1)$ to $P_\theta^\delta(1)$ and reverse time and current. All coordinates, including those at the actual endpoints, remain positive. The concatenated path satisfies the continuity equation and has scaled action $E(\theta)+o(1)$ uniformly. In particular (23.7) with $h_*=3$ for model $A$, and $h_*=2$ for model $B$, followed by this mixing and these two connectors gives the two asserted physical recovery sequences. The uniform lower bound forces their actions to converge to the corresponding minimum, not just to bound it from above.

Finally, a failure of uniform lower convergence would give a violating sequence $\theta_\varepsilon$ with a convergent subsequence on the compact circle. The preceding lower bound and continuity of $E$ contradict that failure. The upper construction is already uniform. Taking square roots proves (23.4), and the two explicit $k_*$ values $1/2$ and $21/50$ give (23.5).

### 23.3. Matched uniform inverse minimax constant

**Proposition 23.3 (Exact-data inverse risk).** Give the observer $\varepsilon$, the calibrated family and its preparation rule, and the entire boundary experiment of Proposition 23.1. Allow arbitrary private randomization, causal choices, repetitions and stopping, with no interior measurements. For absolute loss let

$$
R_\varepsilon=\inf_{\widehat d}\sup_\theta
\mathbb E_\theta|\widehat d-d_\varepsilon(\theta)|.
$$

Then, writing $m_\varepsilon=\inf_\theta d_\varepsilon(\theta)$ and $M_\varepsilon=\sup_\theta d_\varepsilon(\theta)$,

$$
R_\varepsilon=\frac{M_\varepsilon-m_\varepsilon}{2},\qquad
\frac{R_\varepsilon}{\sqrt{\varepsilon\log(1/\varepsilon)}}
\longrightarrow\sqrt{\frac\pi5}\left[(25/21)^{1/4}-1\right]>0.
\tag{23.11}
$$

**Proof.** All observations, and hence the distribution of every estimate produced from them, are independent of $\theta$. For any two fixed labels, the triangle inequality gives worst expected error at least half their target gap; taking infimum and supremum gives the lower bound in the first identity. The deterministic midpoint gives equality. Labels may be fixed before the private seed is drawn. The same argument applies under any common conditional noise law for the allowed boundary experiments, since the entire adaptive transcript law is common.

The bound $0\le t(\theta)\le2/5$ is attained at $\theta_A,\theta_B$, so the coefficient range is exactly $[D_A,D_B]$. Uniform convergence in (23.4) gives $m_\varepsilon/\sqrt{\varepsilon L}\to D_A$ and $M_\varepsilon/\sqrt{\varepsilon L}\to D_B$. The explicit estimate $\sqrt{\varepsilon L}(D_A+D_B)/2$ attains the leading constant without knowledge of finite-$\varepsilon$ extrema. For estimating $D$ itself the exact minimax absolute risk is $(D_B-D_A)/2$; for the squared physical distance the leading absolute risk is $(D_B^2-D_A^2)\varepsilon L/2$. In particular $d_\varepsilon(\theta_B)/d_\varepsilon(\theta_A)\to(25/21)^{1/4}>1$. No boundary-data modulus tending to zero can recover $D$ on this class, even from complete exact data.

### 23.4. Exact passive edge-only PDE realization at the full external boundary

**Theorem 23.4 (Full degree-one boundary collision for an interval PDE).** Every model above has a passive heat realization on a common compact metric graph, with strictly positive edge conductivities and distributed capacities, no vertex point capacities, and exactly two degree-one vertices. Its complete Dirichlet-to-Neumann maps and boundary heat matrices at these two vertices are independent of $\theta$. If these PDE data are used to estimate the design-graph target $d_\varepsilon(\theta)$, the same matched minimax conclusion (23.11) holds.

**Proof.** Use the interval assembly mechanism of [*Passive metric-graph diffusion*, Theorem 1.1](PASSIVE_METRIC_GRAPH_DIFFUSION.md), with

$$
D_{\rm lift}=\frac4\varepsilon,\qquad \tau=\frac\varepsilon2.
$$

Replace each design edge by a unit interval with conductivity $c_e$ and density $\rho_e=\tau c_e$. Add one unit loop at each design vertex, with conductivity and density

$$
\ell_a=\ell_b=\frac{4/\varepsilon-3}{2},\qquad
\ell_h=1,\qquad \rho_{\rm loop,v}=\tau\ell_v.
\tag{23.12}
$$

Every coefficient is strictly positive for $0<\varepsilon<1$. A loop can be subdivided into three length-$1/3$ intervals with the same coefficients and ordinary degree-two Kirchhoff gluing. The companion's sufficient hypothesis $D>4\Lambda$ for its spectrally capped class is not invoked at this explicit $D_{\rm lift}$; positivity and the exact response identity are verified directly below.

On $\bigoplus_eL^2(\rho_e\,dx)$ take the form $\sum_e\int c_e|u_e'|^2dx$ on continuous edgewise $H^1$ functions. Interior approximation gives density; interval trace bounds give closedness. Integration by parts yields $\rho_e\partial_tu_e=c_e\partial_x^2u_e$ on actual open intervals, continuity of temperature and conductivity-weighted Kirchhoff balance at unforced vertices. Truncation decreases energy and constants have zero energy, so the unforced Neumann flow is positive, passive and conservative. There are no point-mass summands in this Hilbert space. The core total heat capacity is

$$
\tau\left(\sum_{\rm design\ edges}c_e+\sum_v\ell_v\right)
=\frac\varepsilon2\left(6+\frac4\varepsilon\right)=2+3\varepsilon.
$$

For Laplace frequency $s>0$ put $\zeta=\sqrt{\tau s}$, $F=\zeta/\sinh\zeta$, and $h=D_{\rm lift}(\cosh\zeta-1)$. An interval with endpoint temperatures $U,V$ has temperature $[U\sinh(\zeta(1-x))+V\sinh(\zeta x)]/\sinh\zeta$ and its physical input conormal currents are

$$
c_eF\begin{pmatrix}\cosh\zeta&-1\\-1&\cosh\zeta\end{pmatrix}
\begin{pmatrix}U\\V\end{pmatrix}.
$$

A loop contributes $2\ell_vF(\cosh\zeta-1)$ to the vertex diagonal. Since $K_{\theta,vv}+2\ell_v=D_{\rm lift}m_v$, assembly gives exactly $F[K_\theta+hM_\varepsilon]$, not an asymptotic approximation. Eliminate the hubs to obtain the two-port core admittance

$$
K_{{\rm core},\varepsilon}(s)=F S_\varepsilon(h).
\tag{23.13}
$$

Attach to each old port $a,b$ a common unit lead of conductivity one and density one. All old vertices obey Kirchhoff balance; the two free lead tips are the only degree-one vertices. Set $A_s=\sqrt s\coth\sqrt s$ and $B_s=\sqrt s/\sinh\sqrt s$. Eliminating the old ports gives the actual tip Dirichlet-to-Neumann matrix

$$
K_{{\rm tip},\varepsilon}(s)
=A_sI_2-B_s^2[K_{{\rm core},\varepsilon}(s)+A_sI_2]^{-1}.
\tag{23.14}
$$

The inverted matrix and the tip admittance are positive definite for $s>0$ by the positive loaded form. Equations (23.13)–(23.14) are independent of $\theta$ at every positive frequency, with common DC limits. The leads add capacity two, so the total is $4+3\varepsilon$, independent of $\theta$.

Equality of the complete heat matrices follows at these same tips. Let $\mathscr A$ be the nonnegative unforced Neumann/Kirchhoff operator and $C$ the two-tip trace. The trace inequality makes $U=C(\mathscr A+1)^{-1/2}$ bounded. The physical impulse matrix is

$$
H_{\rm tip}(t)=U(\mathscr A+1)e^{-t\mathscr A}U^\ast,\qquad t>0.
$$

Spectral calculus makes this continuous at positive times. Diagonal Tonelli and polarization give its Laplace transform $U(\mathscr A+1)(\mathscr A+s)^{-1}U^\ast$, the loaded-form Neumann-to-Dirichlet matrix $K_{{\rm tip},\varepsilon}(s)^{-1}$. Uniqueness of the transform proves equality at every positive age. Thus every compatible smooth prescribed tip-temperature history with zero initial state has the same tip currents, and every smooth tip-current history has the same tip temperatures. The proof of Proposition 23.3 now applies unchanged to these PDE observations and the same design-graph target.

### 23.5. Attribution, inherited context and scope

The owner-supplied ordinary derivation is `petz-ratio-critical-q61-breadth-20261209/kron/independent-proof.txt` (9 December 2026; SHA-256 `a7777e40257046f4445dcc5ce52c55053dbe3c7f14311a628a12134bd9d31ad1`). This appendix is an audited and edited, repo-derived continuation of that derivation at Theory source pin `626389f5459cfcad21da74083523389a33c36d7d`, not a new attribution of its general tools. Theorem 6.1 supplies the closed-simplex and moving-endpoint framework, Proposition 7.1 the current minimum, §§3 and 8 the cycloid method, and §21 the earlier all-frequency hub-endpoint alias. The new conjunction is the strictly positive three-hub full-data fibre, its matched leaf preparations and varying sharp coefficient, the uniform matched inverse constant, and their exact edge-only full-tip PDE data realization.

The physical logarithmic-mean action and its length formulation come from [Maas, arXiv:1102.5238v2, §1 and Lemmas 3.6 and 3.9](https://arxiv.org/abs/1102.5238v2) and [Erbar–Maas, arXiv:1111.2687v2, Definition 2.3 and Lemmas 2.9 and 3.1](https://arxiv.org/abs/1111.2687v2). Electrical reduction is credited to [Dörfler–Bullo, arXiv:1102.2950v1, §2.1](https://arxiv.org/abs/1102.2950v1). The exact interval lift, lead transformation and edge-only form are inherited from [*Passive metric-graph diffusion*, §§1–2](PASSIVE_METRIC_GRAPH_DIFFUSION.md); its §4 distinguishes steady equilibrium dissipation from a nonlinear transport distance. Its §5 records the equilateral Weyl-function context of Post, arXiv:0712.1501v2, and the tree inverse-problem context of Avdonin–Mikhaylov–Nurtazina, arXiv:2505.07466v1. Those external versions and priority were not freshly audited here.

“Full boundary” here means every degree-one vertex under the metric-graph external-boundary convention: precisely the two tips. It does not mean all internal vertices or all edge interiors. The core and its augmentation have cycles, so tree uniqueness from full or reduced leaf data does not apply. The all-time tip equality above follows from the full-frequency identity, rather than from the finite-menu lead statements of the companion. [*Metric hidden Betti sensor and frequency counts*, §§1–2](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md) provides physical response context with positive vertex capacities; its sensor counts are not transferred to this edge-only transport problem.

The PDE lift transports an observation obstruction, not nonlinear path lengths. No isometry with (23.1), no distinct intrinsic PDE transport distances and no Wasserstein identification are asserted. The coefficients are positive at each fixed $\varepsilon$ and uniformly positive over $\theta$ at that $\varepsilon$; they are not uniformly elliptic as $\varepsilon\downarrow0$. Boundary-loop conductivities grow and some distributed densities vanish. [*Scalar Euclidean Neumann finite-data aliases*, §§1–2](SCALAR_EUCLIDEAN_NEUMANN_FINITE_DATA_ALIAS.md) concerns finite averaged smooth-domain data; it supplies no all-data smooth Euclidean analogue of this result. Recovery of intrinsic nonlinear PDE transport on a fixed uniformly elliptic smooth domain remains outside this appendix. The proofs here are ordinary mathematics, with exact algebra checked separately; no Lean/kernel certification, ledger coverage or exhaustive literature-priority claim is made.

## 追加锚（本行以下为增补区）

## 24. Exact supplementary hub readout and its sharp noise modulus

Use the graph transport action and the actual harmonic endpoint
preparation of §23. For fixed $m\ge3$ and $0<Q<m/(m-1)$, allow the
full moment fibre
$$
\mathcal F_m(Q)=\{x\in\mathbb R^m:\ \sum_i x_i=0,\ \sum_i x_i^2=Q\}.
$$
The graph is $K_{2,m}$, with edges $c_{ai}=1+x_i$, $c_{bi}=1-x_i$,
boundary masses one and hub masses $\varepsilon\in(0,1)$. For each
coordinate Cauchy–Schwarz on the remaining $m-1$ entries gives
$|x_i|\le\sqrt{Q(m-1)/m}<1$. Use the leaf profiles $(2/5,3/5)$
and $(3/5,2/5)$, harmonically extended and normalized as in §23
with denominator $1+m\varepsilon/2$. Let $d_\varepsilon(x)$
denote their physical graph transport distance.

**Theorem 24.1 (Full moment fibre and an interior PDE sensor).**
The complete boundary heat and dynamic Dirichlet-to-Neumann data are
common to the fibre, both on the graph and in its edge-only metric
graph lift with two degree-one boundary tips. On that lift, clamp
the two tips at temperatures $1,0$ and measure one old hub temperature
at equilibrium. Its value is
$$
Y_i=\frac12+\frac{x_i}{2(1+m-Q)} .
\tag{24.1}
$$
The uniform limiting transport coefficient is
$$
D_m(x)=2\sqrt{\pi/5}\,(1-\min_i|x_i|^2)^{-1/4}.
\tag{24.2}
$$
Here the estimated distance remains the graph transport target and
the PDE supplies its physical observation.

*Proof.* With $C$ the two-by-$m$ matrix of conductances, the moment
identities give
$$
CC^{\mathsf T}=
\begin{pmatrix}m+Q&m-Q\\ m-Q&m+Q\end{pmatrix},\qquad
S_\varepsilon(s)=(m+s)I-\frac{CC^{\mathsf T}}{2+\varepsilon s}.
$$
The graph DC response is $s_0\begin{psmallmatrix}1&-1\\-1&1\end{psmallmatrix}$
with $s_0=(m-Q)/2$. Apply the edge-only lift of §23, replacing its
global coefficient by $D_{\rm lift}=2m/\varepsilon$ and keeping
$\tau=\varepsilon/2$. Add a unit loop at each original vertex $v$
of conductivity $(D_{\rm lift}m_v-\deg_c v)/2$ and capacity density
$\tau$ times its conductivity. These are positive since the old
weighted degrees are $m$ and two. Every original unit edge also has
capacity density $\tau$ times its conductivity. The same interval
identity gives the core resolvent conormal matrix
$F(s)[K+h(s)M_\varepsilon]$ before eliminating internal hubs, with
$F(s)=\sqrt{\tau s}/\sinh\sqrt{\tau s}$ and
$h(s)=D_{\rm lift}(\cosh\sqrt{\tau s}-1)$.
The two identical unit leads preserve common boundary data by
elimination. As in §23, inversion and uniqueness of the Laplace
transform give common full tip heat data. At DC the loops are
constant. The old port temperatures $U_a,U_b$ satisfy
$U_a+U_b=1$ and $U_a-U_b=1/(1+2s_0)$ by the unit lead balance.
The old hub is an interior vertex and its Kirchhoff balance gives
$Y_i=((1+x_i)U_a+(1-x_i)U_b)/2$, which proves (24.1).

For the transport limit the current minimization of §23 applies
with all $m$ hubs. Set $k_i=(1-x_i^2)/2$, $k_*=\max_i k_i$,
$Z=\sum_i z_i$, and $S_\ell=p_a+\sum_i(1+x_i)z_i/2$.
The minimized limiting action density is
$\sum_i\dot z_i^2/(2z_i)+\dot S_\ell^2/\sum_i k_i z_i$.
Radial pooling gives the lower density
$\dot Z^2/(2Z)+\dot S_\ell^2/(k_*Z)$ and a cycloid into a
maximizing hub attains it. This path fits the simplex. In fact
$\min_i|x_i|^2\le Q/m<1/(m-1)\le1/2$, so its maximum hidden
mass is bounded above by $2\sqrt2/(5\pi)<2/5$. Since $S_\ell$
stays in $[2/5,3/5]$, both leaf probabilities remain positive.
The cycloid energy is $4\pi/(5\sqrt{2k_*})$. Apply the
uniform mobility bound and true-endpoint recovery of §23 with
the fixed incidence right inverse and the uniform mixture on
the $m+2$ vertices. This yields uniform convergence of
$d_\varepsilon/\sqrt{\varepsilon\log(1/\varepsilon)}$ to
(24.2). $\square$

**Theorem 24.2 (Sharp one-sensor noise loss).**
For $m=3,Q=24/25$, put $A=4/5$, $u=A/2$,
$C_*=2\sqrt{\pi/5}$ and
$$
\kappa=\frac{C_*u\sqrt{6A}}{4(1-u^2)^{5/4}} .
\tag{24.3}
$$
One exact labelled hub reading determines $d_\varepsilon$ for every
$\varepsilon$ and $D_3$. In normalized coordinate units, for error
at most $\eta$ and absolute loss, the minimax risk for $D_3$ at
one predetermined hub is $\kappa\sqrt{\eta/2}+O(\eta)$.
If a private seed chooses the single queried label and the bounded
three-coordinate error vector is fixed before that seed, the
minimax risk is $\kappa\sqrt{\eta/2}/3+O(\eta)$.

*Proof.* Given one coordinate $x$, the other two coordinates are
$(-x\pm\sqrt{2Q-3x^2})/2$. Permuting two hubs acts isometrically
on the graph action with the actual prepared endpoints, so this
solves the exact recovery assertion. Write $\Phi(x)$ for (24.2)
under that reconstruction. It is even and locally Lipschitz in
$(-A,A)$. At $x=A-h$ for small $h\ge0$, the minimum absolute
coordinate is $(A-h-\sqrt{6Ah-3h^2})/2$. Hence
$$
\Phi(A-h)=\Phi(A)-\kappa\sqrt h+R(h)
$$
where $R$ is Lipschitz near zero. Indeed the expression is analytic
in $\sqrt h$, and removing its constant and linear terms leaves
$h$ times an analytic function of $\sqrt h$, with bounded derivative
in $h$. Together with the interior Lipschitz bounds and the other
endpoint by symmetry, this gives the uniform oscillation at distance
$\delta$ as $\kappa\sqrt\delta+O(\delta)$, using
$|\sqrt h-\sqrt{h'}|\le\sqrt{|h-h'|}$. The endpoint pair attains
the leading constant. The midrange of feasible target values
at each reply attains half of the oscillation at distance
$2\eta$. A pair with the same midpoint reply proves the matching
lower bound, also for arbitrary randomized estimates.

For a private choice of one label, query uniformly and use that
same midrange. At most one coordinate can have absolute value
larger than any fixed $A_0\in(\sqrt{Q/2},A)$, so at least two
labels give uniformly $O(\eta)$ errors and the exceptional label
contributes at most one third of the fixed-hub risk.
For the lower bound, choose uniformly a hidden label $j$ before
the seed and use equally likely endpoint alternatives $x_j=A$
and $x_j=A-2\eta$, with the other coordinates filled by the
quadratic formula. In the two experiments prescribe the same
reply $A-\eta$ at $j$ and the exact readings at other hubs.
The independent seed queries $j$ with probability $1/3$
after averaging over this prior. On that event the estimator
has the same output in the two experiments. The triangle
inequality yields one third of the fixed-hub two-point lower
bound. Equation (24.1) gives the conversion from physical
temperature error to $\eta$. $\square$

**Theorem 24.3 (Optimal number of exact supplementary readings).**
For the full positive moment fibre, $m-2$ distinct exact hub
readings suffice to recover the unordered parameters and
$d_\varepsilon$ for every $\varepsilon$, as well as $D_m$. For
any adaptive privately randomized rule with hard cap $k\le m-3$,
there is a fixed input where the probability of wrong recovery
of $D_m$ is at least
$$
\frac12\frac{\binom{m-k}{3}}{\binom m3}.
\tag{24.4}
$$
This also holds for the unordered parameters and for the finite
graph distance at all sufficiently small $\varepsilon>0$.

*Proof.* The unobserved two roots are determined up to interchange
by their remaining sum and sum of squares. For the lower bound
let $c=\sqrt{Q/[m(m-1)]}$ and choose an unordered triple $J$
uniformly before the private seed. In both alternatives put
$c$ on every label outside $J$. In the first put the values
$(c,c,-(m-1)c)$ on the triple. In the second rotate its centered
vector in the plane of zero triple sum by a common small positive
angle, toward the direction $(1,-1,0)$. The initial centered
vector is a positive multiple of $(1,1,-2)$, orthogonal to that
direction. Thus for sufficiently small nonzero angle the second
of the two initially equal positive entries decreases to a
value strictly between zero and $c$, the first increases, and
the last entry stays below $-c$. The triple's first and second
moments are preserved. The target $D_m$ changes by a fixed
positive amount, independent of the label triple. The moment
bound in the theorem's setup guarantees physical positivity.

For each seed, run the rule on the common transcript returning
$c$, padding its distinct queries to $k$ if it stops early.
Such prefixes have physical completions from an untouched triple.
With probability $\binom{m-k}{3}/\binom m3$ over the triple, the
entire queried list avoids it. On that event the two alternatives
have identical transcripts. A fair independent choice of the
alternative then gives the error-probability lower bound (24.4)
after averaging over the seed and triple. The same argument
gives an absolute-loss floor of (24.4) times the target gap.
All alternatives are chosen before the private seed. Uniform
transport convergence and permutation symmetry transfer the
distinct target values to the finite graph distances for
sufficiently small $\varepsilon$. $\square$

**Proposition 24.4 (Joint small-mass and small-noise transfer).**
On the calibrated fixed-$m$ fibre, the approximation of the scaled
physical graph distance by its limiting coefficient has uniform
error $O(\log(1/\varepsilon)^{-1/2})$. For the single labelled
$K_{2,3}$ measurement, the same leading minimax constant as for the
limiting coefficient applies to the scaled finite-mass distance if
the normalized observation error $\eta\to0$ and
$\eta\log(1/\varepsilon)\to\infty$.

*Proof.* Let $L=\log(1/\varepsilon)$,
$\sigma=\exp(-\sqrt L)$, and $\beta=(1-L^{-1/2})^{-1}$.
The uniform mobility upper bound of §23 is
$B_e^\varepsilon(P)\le\beta c_e(z_h+\sigma)$.
For an arbitrary physical path $P$, add $\sigma$ to each hub mass
and divide its new mass and current by $1+m\sigma$. This preserves
the continuity equation. The limiting path action is at most
$\beta/(1+m\sigma)$ times the scaled physical action. Each new
endpoint differs from its pure-leaf limit by $O(\sigma)$ and has
hub masses at least $\sigma/(1+m\sigma)$.
Join each pure-leaf endpoint to the new endpoint by the
squared-parameter interpolation of §23. A fixed incidence right
inverse gives a current proportional to the interpolation derivative
with vector size $O(\sigma)$. The limiting mobility on its support
is bounded below by a constant times the interpolation parameter
times $\sigma$. Its limiting action is therefore $O(\sigma)$.
The triangle inequality for the limiting length, obtained by
rescaling concatenated path actions, bounds the endpoint error
by $O(\sqrt\sigma)$. This proves the uniform lower bound
on the scaled physical distance with error $O(L^{-1/2})$.

For the upper bound, the mixed cycloid recovery of §23 with mixing
$1/L$ and connector times $L^{-1/2}$ has scaled connector actions
$O(L^{-1/2})$. The central mobility differs by relative
$O(\log L/L)$, and rescaling the central time interval costs
relative $O(L^{-1/2})$. The limit distance is uniformly
bounded away from zero, so taking square roots gives the stated
uniform absolute error.

For any estimate, the two worst absolute losses for the finite
scaled target and the limiting target differ by at most their
uniform distance. Taking the two infima proves the same bound
on the minimax risks. Under the displayed joint scale, that bound
is $o(\sqrt\eta)$, which transfers the exact leading constant.
$\square$

The physical lift and endpoint action are inherited from §23.
For the hidden-triple query method on a different spectral target,
see [Metric hidden Betti sensor and frequency counts](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md).
The DC computation, the sharp single-coordinate noise constants
and the positive-moment transport inversion are supplied by an
independent ordinary proof and exact algebraic replay. The joint
finite-mass transfer uses the uniform path comparison above.

## 追加锚（本行以下为增补区）

## 25. Identical boundary heat and different continuum transport

Use the circle $x_i=(4/5)\cos(\vartheta+2\pi(i-1)/3)$ from §23. Write
$c_{ai}=1+x_i$, $c_{bi}=1-x_i$, with $\sum_i x_i=0$ and
$\sum_i x_i^2=24/25$. Take the edge-only lift of §23.4 at
$\varepsilon=1/2$. Each design edge is a unit interval with conductivity
$c_e$ and capacity density $\rho_e=c_e/4$. Add unit loops of conductivity
$5/2$ at $a,b$ and conductivity $1$ at each of the three hubs, also with
$\rho_e=c_e/4$. Add unit leads with $c_e=\rho_e=1$ ending at tips
$t_a,t_b$. The tips are the only degree-one vertices. The total capacity
is $M=11/2$, with $1/5\le c_e\le5/2$ and $1/20\le\rho_e\le1$
throughout the family.

Let $q_x$ be harmonic with tip values $(1,-1)$, using conductivity-weighted
Kirchhoff balance. Set $\mu_{x,t}=\rho_e(1+tq_x)\,dz/M$ for $|t|<1$.
These probability states are prepared by clamping the tips at
$((1+t)/M,(1-t)/M)$ and waiting for equilibrium. Let $W_x$ be the continuum
distance of the conservative action
$$
 W_x^2=\inf\int_0^1\sum_e\int_e \frac{J_e(r,z)^2}{c_e u_e(r,z)}\,dz\,dr.
$$

The infimum uses the continuity equation $\partial_r(\rho_e u_e)+\partial_zJ_e=0$,
unit total mass, balanced vertex fluxes, and reflecting tips. Use the
lower-semicontinuous completion of the action. The mobility $c_eu_e$
gives the physical heat equation as the entropy gradient flow, since the
entropy first variation $\log u_e+1$ gives flux $-c_eu_e'$.

**Theorem 25.1 (A continuum transport obstruction in the positive Kron fibre).**
The full labelled heat and Dirichlet-to-Neumann responses at the tips,
including insulated release of any $\mu_{x,t}$, are identical throughout the
circle. The distance between $\mu_{x,t}$ and $\mu_{x,t+h}$ can differ. In fact,
set
$$
 g_0=\frac{137966227}{518453760},\qquad
 \kappa=\frac{8375}{3731296},\qquad
 g_x(t)=\lim_{h\to0}\frac{W_x(\mu_{x,t},\mu_{x,t+h})^2}{h^2}.
$$

Then $g_x(0)=g_0$ and $g_x'(0)=-\kappa\cos(3\vartheta)$. The minimax
expected absolute error for $g_x'(0)$ from these boundary observations is
exactly $\kappa$. Denote the corresponding risks for the squared distance
and distance by $R_{\rm sq}(t,h)$ and $R_{\rm dist}(t,h)$. Uniformly for
small $|t|,|h|$ with $h\ne0$,
$$
 \begin{aligned}
 R_{\rm sq}(t,h)/h^2 &=\kappa|t|+O(t^2+\sqrt{|h|}),\\
 R_{\rm dist}(t,h)/|h| &=\frac{\kappa}{2\sqrt{g_0}}|t|+O(t^2+\sqrt{|h|}).
 \end{aligned}
$$

These estimates give the sharp iterated coefficients and the same
coefficients along $|h|=o(t^2)$. For the graph pair
$x^A=(2\sqrt{3}/5,-2\sqrt{3}/5,0)$ and $x^B=(4/5,-2/5,-2/5)$ of §23,
the squared distances differ by at least
$(8422586687/9840770818560000)h^2$ at $t=1/1000$ for all sufficiently
small $h>0$.

**Proof.** For frequency $s>0$ write
$\zeta=\sqrt{s}/2$, $F=\zeta/\sinh\zeta$ and $z_s=8(\cosh\zeta-1)$.
By the edge conormal formula of §23.4, the admittance at the two core
ports is $K_{\rm core}=F S_{1/2}(z_s)$, where
$$
 S_{1/2}(y)=(3+y)I_2-\frac{1}{25(2+y/2)}
                    \begin{pmatrix}99&51\\51&99\end{pmatrix}.
$$

A lead has diagonal admittance $A_s=\sqrt{s}\coth\sqrt{s}$ and
off-diagonal entry $-B_s=-\sqrt{s}/\sinh\sqrt{s}$. Eliminating the
core ports gives the actual labelled tip admittance
$$
 K_{\rm tip}(s)=A_s I_2-B_s^2(K_{\rm core}+A_s I_2)^{-1}.
$$

Thus the whole loaded tip admittance and its inverse are common.
The Neumann form is $\mathfrak a(u,w)=\sum_e\int_e c_e u_e'w_e'$ on
continuous edgewise $H^1$ functions in $L^2(\rho\,dz)$. The tip trace is
bounded in the shifted form norm. Laplace uniqueness gives the common
tip impulse heat matrices at every positive age, as in §23.4.

At zero frequency $K_{\rm tip}(0)=(51/152)K_2$, with
$K_2=\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$.
Put $v=25/76$. The harmonic values at $a,b,i$ are $v,-v,vx_i$,
respectively. The field is affine on each interval and constant on each
loop. Its integral against capacity vanishes. The leads and port loops
cancel, and the two design edges and loop at hub $i$ contribute
$3vx_i/4$. Thus $\mu_{x,t}$ has unit mass and positive density.
Let $N_x$ denote the Neumann operator, $C$ the tip trace and
$b=(1,-1)$. In the weak form,
$\mathfrak a(q_x,w)=f\cdot Cw$ with $f=K_{\rm tip}(0)b$.
The loaded form equation gives
$$
 C(N_x+s)^{-1}q_x=\frac{b-K_{\rm tip}(s)^{-1}f}{s}.
$$

The constant mode also has common release. This proves the claim for
prepared states, and superposition covers later linear boundary inputs.
The common responses give identical transcript laws for adaptive boundary
experiments under any common conditional observation noise.

On continuous edgewise $H^1$ functions modulo constants write
$$
 a_t(\phi,\psi)=\sum_e\int_e c_e(1+tq_x)\phi_e'\psi_e',
 \qquad f_x(\psi)=\sum_e\int_e\rho_e q_x\psi_e .
$$

Poincaré and $|q_x|\le1$ give the unique solution modulo constants
$a_t(\phi_t,\psi)=f_x(\psi)$. Define $g_x(t)=f_x(\phi_t)/M$.
The flux $J=c_e(1+tq_x)\phi_t'/M$ generates the velocity
$\partial_t\mu_{x,t}$. The difference from any other feasible flux has zero
weak divergence and pairs to zero with $\phi_t$. The flux therefore
minimizes the instantaneous energy for this velocity and has energy
$g_x(t)$.

The path $r\mapsto\mu_{x,t+rh}$ with flux scaled by $h$ gives upper action
$h^2\int_0^1 g_x(t+rh)\,dr$. For the reverse bound consider an admissible
path with energy $E=O(h^2)$. Each thermal-metric Lipschitz test $w$ satisfies
$$
 \left|\int w\,d(\mu_r-\mu_{x,t})\right|\le
             {\rm Lip}(w)\sqrt E
$$

by the weak continuity equation and Cauchy–Schwarz. The thermal line
element is $\sqrt{\rho_e/c_e}\,dz$. Put $B=(c_e/\rho_e)|\phi_t'|^2$.
It is uniformly bounded and edgewise Lipschitz on every compact
$t$-interval inside $(-1,1)$. Indeed the flux
$c_e(1+tq_x)\phi_t'$ has derivative $-\rho_e q_x$, has uniformly bounded
$L^2$ norm by coercivity, and the coefficient and its inverse are
uniformly bounded and edgewise Lipschitz. For $0<\delta<1/4$, majorize
$B$ by a continuous Lipschitz function $B_\delta$ using its common upper
bound within thermal distance $\delta/2$ of the finite vertex set,
interpolating to $B$ by distance $\delta$. The Lipschitz constant is
$O(\delta^{-1})$. The prepared measure has uniformly bounded density,
so $\int B_\delta\,d\mu_{x,t}\le g_x(t)+O(\delta)$. The first estimate
gives
$$
 \int_0^1\int B\,d\mu_r\,dr\le
 g_x(t)+O(\delta+\sqrt E/\delta).
$$

Pairing the continuity equation with $\phi_t$ gives
$h^2g_x(t)^2\le E\int_0^1\int B\,d\mu_r\,dr$. Both inequalities extend
to the completed action by applying them with the continuous majorant
and passing through the defining relaxation. With $\delta=\sqrt{|h|}$
the lower action bound is $h^2(g_x(t)-O(\sqrt{|h|}))$.
The upper path estimate then proves the distance limit and its uniform
$O(\sqrt{|h|})$ error after division by $h^2$. Uniform local Lipschitz
continuity of $g_x$ also follows from the inverse formula below.

On the Hilbert energy space with inner product $a_0$ define $T_x$ by
$a_0(T_xu,w)=\sum_e\int_e c_e q_xu_e'w_e'$. It is self-adjoint of norm
at most one. The solution is $\phi_t=(I+tT_x)^{-1}\phi_0$, so
$$
 \begin{aligned}
 g_x'(0)&=-\sum_e\int_e c_e q_x|\phi_0'|^2/M,\\
 |g_x(t)-g_x(0)-t g_x'(0)|&\le g_x(0)t^2/(1-|t|).
 \end{aligned}
$$

To evaluate the finite integrals set $P=-15875/15504$ and choose
$\phi_0(a)=0$. The other vertex values are
$$
 \phi_0(b)=P,\quad
 \phi_0(i)=P/2+x_i(-P/2+v/4),\quad
 \phi_0(t_a)=59/152,\quad
 \phi_0(t_b)=P-59/152 .
$$

On an oriented edge $u\to w$ with $\tau=\rho_e/c_e$ the derivative is
$$
 \phi_0'(z)=\phi_0(w)-\phi_0(u)
       +\tau[q_u(1/2-z)+(q_w-q_u)(1/6-z^2/2)].
$$

This solves the edge equation $-(c_e\phi_0')'=\rho_e q_x$. For the
vertex equation the edge load at $u$ is $\tau c_e(2q_u+q_w)/6$,
with the reversed load at $w$. Substitution of the displayed values
verifies the Kirchhoff equations using the first two moments of $x$.
For an arm of parameter $r$, including its hub loop, polynomial
integration yields
$$
 \begin{aligned}
 \sum_{\rm arm}\int c_e|\phi_0'|^2
     &=\frac{84053375}{160249344}-\frac{163229875}{320498688}r^2,\\
 \sum_{\rm arm}\int c_e q_x|\phi_0'|^2
     &=\frac{11515625}{358204416}r^3-\frac{2046875}{75411456}r .
 \end{aligned}
$$

The port loops and leads add $3125/1108992$ and $65183/173280$,
respectively, to the first expression and cancel in the second.
Summing over arms and dividing by $M$ gives $g_x(0)=g_0$ and
$g_x'(0)=-(1046875/179102208)\sum_i x_i^3$. The third moment is
$(48/125)\cos(3\vartheta)$, giving the stated derivative.

Under a common transcript law the maximum absolute-loss risk is at
least half the target range by the triangle inequality on the two
extremal alternatives, chosen before any private randomization. The
constant midrange attains the bound. Apply this to $g_x'(0)$ and to
the expansions of $g_x(t)$ and $\sqrt{g_x(t)}$. Uniform positivity
near $t=0$ permits taking the square root of the action estimate,
giving both risk formulas. Finally, at $t_*=1/1000$ the expansion
gives $g_A(t_*)-g_B(t_*)\ge\kappa/1000-2g_0/999000
=8422586687/4920385409280000$. The local action bound gives at least
half this gap after division by $h^2$ for all sufficiently small
positive $h$. $\square$

The thermal ground metric is common to the family. The interior
probability measures are determined by the coefficients and the common
boundary preparation. The graph distance obstruction of §23 and the
continuum obstruction above use the same physical fibre and the same
pair of positive designs. [Exact rational calculation](../kron-continuum-25/replay.py)

## 追加锚（本行以下为增补区）

## 26. Centered preparations and the joint inverse limit

Keep the positive continuum fibre and the harmonic probability states of
§25. For a center $t$ and separation $h\ne0$ with $|t|+|h|/2<1$, set
$$
 F_{x,h}(t)=h^{-2}W_x(\mu_{x,t-h/2},\mu_{x,t+h/2})^2 .
$$

Write $g_0=137966227/518453760$ and $\kappa=8375/3731296$ as in
Theorem 25.1. Two particular coefficients of the fibre are
$x^B=(4/5,-2/5,-2/5)$ and its negative.

**Theorem 26.1 (Joint sharp rates for the reflected pair).** The two
coefficient models $\{x^B,-x^B\}$ have common complete labelled boundary
data, including the harmonic preparations and their release. Let
$R_{\rm sq}^{\pm}(t,h)$ and $R_{\rm dist}^{\pm}(t,h)$ be their minimax
expected absolute errors for the centered squared distance and distance.
As $(t,h)\to(0,0)$ with $th\ne0$,
$$
 \frac{R_{\rm sq}^{\pm}(t,h)}{h^2|t|}
    =\kappa+O(t^2+\sqrt{|h|}),\qquad
 \frac{R_{\rm dist}^{\pm}(t,h)}{|h|\,|t|}
    =\frac{\kappa}{2\sqrt{g_0}}+O(t^2+\sqrt{|h|}).
$$

These bounds are uniform over the relative sizes of $t$ and $h$.
Over the whole circle, the centered antisymmetric squared-distance
contrast $h^2(F_{x,h}(t)-F_{x,h}(-t))/2$ has minimax error
$\kappa h^2|t|+O(h^2|t|(t^2+\sqrt{|h|}))$.

**Proof.** First sharpen the uniform norm estimate to
$$
 F_{x,h}(t)=g_x(t)+O(|h|)
$$

on any compact center interval in $(-1,1)$ with sufficiently small $h$.
The path that linearly interpolates the preparation parameter, with
the minimizing flux of §25 at each parameter, gives an upper bound
by the average of $g_x$ over the parameter interval. The energy-space
formula $g_x(t)=a_0((I+tT_x)^{-1}\phi_0,\phi_0)/M$ and $\|T_x\|\le1$
give uniform bounds for all fixed orders of derivatives on compact
center intervals. In particular the upper error is $O(h^2)$.

For the lower bound use the thermal length $\ell$ with
$d\ell=\sqrt{\rho_e/c_e}\,dz$, and write $\mu=m\,d\ell$. A probability
flux satisfies $\partial_r m+\partial_\ell J=0$ and the action is
$\int J^2/m\,d\ell\,dr$, since $m=\rho_e u_e/(d\ell/dz)$.
The weak equation with continuous tests is the metric-graph continuity
equation. The action hence bounds the square of the static $W_2$
distance for the thermal path metric $d$, by the converse in Erbar,
Forkert, Maas and Mugnolo, Theorem 3.8(ii). Loops may be subdivided
without changing the metric or the weak equation. The bound survives
the action completion by lower semicontinuity on the compact graph.
[Metric-graph continuity equation, arXiv:2105.05677v2](https://arxiv.org/html/2105.05677v2#S3.Thmtheorem8)

Let $\phi_t$ be the energy-space potential of §25. It is globally
Lipschitz and edgewise $C^{1,1}$ in thermal length with common bounds.
Indeed $c_e(1+tq_x)\partial_z\phi_t$ has derivative $-\rho_e q_x$ and
uniformly bounded $L^2$ norm by coercivity. This bounds its supremum
on each fixed interval. Division by the uniformly positive Lipschitz
coefficient bounds both the size and the Lipschitz constant of
$\partial_z\phi_t$. Let $L$ be a common bound on the thermal
Lipschitz norm and put
$$
 Q(h\phi_t)(y)=\inf_z\left(h\phi_t(z)+d(z,y)^2/2\right).
$$

Any minimizer is at distance at most $2L|h|$ from $y$, by comparing
with $z=y$. At points farther than $2L|h|$ from the vertices, such a
minimizer can be reached in the same open edge. Taylor's inequality
bounds the infimum there by
$$
 Q(h\phi_t)(y)\ \ge\ h\phi_t(y)
      -\tfrac12 h^2|\partial_\ell\phi_t(y)|^2-O(|h|^3).
$$

Indeed on the minimizing interval the linear term plus half the
squared displacement is bounded below by minus half the squared
linear coefficient. On the vertex neighborhoods, the global
Lipschitz bound gives $Q(h\phi_t)(y)\ge h\phi_t(y)-L^2h^2/2$.
These neighborhoods have upper-endpoint probability mass $O(|h|)$
uniformly. Integrating the two bounds gives the same integrated
third-order error as on the open edges. Write
$\mu_\pm=\mu_{x,t\pm h/2}$. For every endpoint coupling the definition
of $Q$ gives the lower bound
$$
 \begin{aligned}
 \tfrac12 W_x^2
 &\ge \int Q(h\phi_t)\,d\mu_+-\int h\phi_t\,d\mu_-\\
 &\ge h^2 g_x(t)-\tfrac12h^2\int|\partial_\ell\phi_t|^2\,d\mu_+
                                  -O(|h|^3)\\
 &=\tfrac12h^2g_x(t)-O(|h|^3).
 \end{aligned}
$$

Here the endpoint measure difference is $h\rho_e q_x\,dz/M$ and
the derivative-squared integral at center $t$ is $g_x(t)$. Its change
from using $\mu_+$ is $O(|h|)$. This proves the sharpened estimate.

For fixed $x,h$, $F_{x,h}$ is a convex function of $t$ because the
endpoint laws are affine and admissible paths can be mixed using the
joint convexity of the perspective action. If $f$ is convex with
$\sup |f-g|\le C|h|$ and $g$ has uniformly bounded second derivative,
every subgradient at an interior center differs from $g'$ there by
$O(\sqrt{|h|})$. Compare the subgradient to the two chord slopes
at spacing $\sqrt{|h|}$ and use Taylor's inequality for the chords
of $g$. Apply this to $F_{x,h}$ and integrate the slope estimate
from $-t$ to $t$. The analytic formula for $g_x$ gives
$$
 \tfrac12(F_{x,h}(t)-F_{x,h}(-t))
     =t g_x'(0)+O(|t|^3+|t|\sqrt{|h|})
$$

uniformly on the fibre. The range of $g_x'(0)$ is $[-\kappa,\kappa]$
by Theorem 25.1. All boundary transcript laws are identical, so
the minimax absolute error is half the range of the target, attained
by its midrange. This proves the contrast claim.

Exchanging the ports and the two leads of the fibre, while fixing
the hubs, is an isometry from the $x$ coefficients to the $-x$
coefficients. It carries $\mu_{x,s}$ to $\mu_{-x,-s}$, since the
tip values defining the harmonic functions change sign. Thus
$F_{-x,h}(t)=F_{x,h}(-t)$. For $x=x^B$ the absolute difference
of the two models' squared distances is consequently twice the
absolute contrast, with $|g_x'(0)|=\kappa$. The two-model midrange
attains half this gap. For distances, divide the squared-distance
gap by the sum of the two distances. That sum is
$|h|(2\sqrt{g_0}+O(t^2+|h|))$ by the uniform estimate and the
cancellation of the linear terms at opposite centers. This yields
the second joint rate. $\square$

## 追加锚（本行以下为增补区）

## 27. A centered cubic term for the original continuum transport

This continuation uses exactly the physical models, harmonic preparations,
thermal path metric and completed conservative action of §§25–26, pinned
to Theory commit `d937110b5b26f4d6ddd52ba0133f210f216e2885`.
The centered preparation parameter here is zero. In particular the endpoint
laws are the actual equilibria prepared from the tips, rather than
independently prescribed constant densities on a surrogate star.

### 27.1. The local marked cell

For positive numbers $m_i$ and numbers $d_i$ with $\sum_i d_i=0$, define
$\mathcal C(m,d)$ as follows. Choose $U_i,V_i\ge0$ satisfying
$$
 V_i-U_i=d_i,\qquad
 T=\sum_i U_i=\sum_i V_i,\qquad U_i+V_i\le T.
$$
For each ordered pair $i\ne j$, choose a nonnegative measure $\pi_{ij}$
on $[0,U_i]\times[0,V_j]$. Its aggregate source marginal on label $i$
is Lebesgue measure on $[0,U_i]$, and its aggregate target marginal on
label $j$ is Lebesgue measure on $[0,V_j]$. Put
$$
 \mathcal C(m,d)=\min_{U,V,\pi}
 \left\{\sum_{i\ne j}\int
       \left(\frac z{m_i}+\frac y{m_j}\right)^2d\pi_{ij}
       -\sum_i\frac{(U_i+V_i)d_i^2}{2m_i^2}\right\}.                 \tag{27.1}
$$
Labels are endpoint half-edges. The two ends of a loop have distinct
labels, including when they are incident to the same vertex. Neither
$\sum m_i=1$ nor a choice of artificial branch lengths is part of
(27.1). For a vertex of degree one the only compatible $d$ is zero and
the cell is defined to be zero.

The displayed conditions on $U,V$ are exactly the feasibility conditions.
Indeed, in the finite bipartite graph with all arcs except $i\to i$, a
singleton source sees all targets except its own. Any set of at least two
source labels sees every target. The fractional Hall inequalities thus
reduce to $U_i\le T-V_i$. A finite feasible flow lifts to interval
couplings, for example by product couplings of proportional submarginals.

The minimum in (27.1) exists. The radial part of the cost is at least
$cT^3$, because each source and target contributes its second moment
$U_i^3/(3m_i^2)$ or $V_i^3/(3m_i^2)$ and the number of labels is fixed.
The subtracted part is bounded in absolute value by a constant times $T$
on bounded sets of $d$ with $m_i$ bounded away from zero. Minimizing cuts
are therefore bounded. On bounded cuts the feasible marginal conditions
are closed under weak convergence of the marked measures, so compactness
and continuity of the cost give attainment.

The function $\mathcal C$ is locally Lipschitz in the zero-sum vector $d$,
uniformly for $m$ in compact positive sets. To change $d$ to $d'$ append
source mass $(-(d'_i-d_i))_+$ beyond the old source cut and target mass
$(d'_i-d_i)_+$ beyond the old target cut. Match only between the two
disjoint sign groups. The added total mass is $\|d'-d\|_1/2$, all radii
remain bounded, and the old marked plan stays feasible. The added radial
cost and the change in the quadratic subtraction are $O(\|d'-d\|_1)$.
Apply this construction in both directions to minimizers. The same bounded
mass-coordinate formulation proves continuity in positive $m$.

Interchanging sources and targets shows $\mathcal C(m,-d)=\mathcal C(m,d)$.
Also $\mathcal C(m,d)\le0$. One way to see this last assertion, including
its normalization, is to take a star of unit thermal branches with
endpoint densities $m_i\pm h d_i/2$. The affine interpolation has flux
$h d_i(1-x)$ and centered action
$h^2\sum_i d_i^2/(3m_i)+O(h^4)$. Its exact static cost decomposes into
outer same-label intervals of mass $r_i$ and inner off-diagonal intervals.
The same-label cost is
$$
 \frac{r_i^3}{3}\left(\frac1{m_i-hd_i/2}
                         -\frac1{m_i+hd_i/2}\right)^2.
$$
Writing $r_i=m_i-h(U_i+V_i)/2$ expands this as
$h^2d_i^2/(3m_i)-h^3(U_i+V_i)d_i^2/(2m_i^2)+O(h^4)$.
The inner cost is $h^3$ times the radial part of (27.1), up to $O(h^4)$.
Its optimal total crossing mass is $O(h)$: comparison with the one-way
cuts bounds $cR^3$ by $Kh^2R+Kh^3$. Thus the compact comparison of minima
is justified, and the affine action upper bound gives $\mathcal C\le0$.
Dividing all densities and tangent masses by $\sum_i m_i$, if necessary,
converts this argument to probability measures; both the action and
static squared cost scale by that common mass.

For completeness, the exact zero criterion for this cell is
$$
 \mathcal C(m,d)=0
 \quad\Longleftrightarrow\quad
 d=0\ \text{or every }d_i\ne0\text{ and all }|d_i|/m_i
       \text{ have the same value}.                              \tag{27.2}
$$
Here is a proof that also explains why stationary arms cannot be omitted.
For one-way cuts $U_i=(-d_i)_+$, $V_i=(d_i)_+$, let
$A=\sum_i(d_i)_+>0$. The increasing radial quantiles $X,Y$ of the two
crossed marginals on $[0,A]$ are convex and vanish at zero, because their
densities are sums of positive constant-density initial intervals and
are nonincreasing. All source and target sign labels differ, so antitone
pairing gives cell value
$$
 2\int_0^A X(u)Y(A-u)\,du
           -\frac12(\|X\|_2^2+\|Y\|_2^2).                        \tag{27.3}
$$
Indeed the subtraction in (27.1) is three halves of the total radial
second moment for these particular cuts. Write $c_X(u)=X(u)/u$ and
$c_Y(u)=Y(u)/u$, both nondecreasing. Cauchy–Schwarz with weight
$u(A-u)$, followed by comparison with weight $u^2$, gives
$$
 \int_0^A X(u)Y(A-u)\,du\le\tfrac12\|X\|_2\|Y\|_2.              \tag{27.4}
$$
To verify the constant and strictness, normalize the first weight by
$A^3/6$ and the second by $A^3/3$. The latter probability law strictly
dominates the former for expectations of nonconstant nondecreasing
functions, since the ratio of their densities is $2u/(A-u)$.
Apply this to $c_X^2,c_Y^2$, reflecting $u$ for the $Y$ term under the
symmetric first weight. Equality in (27.4) requires both quantiles to be
linear, and equality in (27.3) with zero further requires their slopes
to agree. All positive radial intervals must consequently have the same
endpoint $v>0$.

If an arm $k$ is stationary, select a mass $\epsilon$ of the antitone
coupling where both radii lie in $[v/4,3v/4]$, and replace its direct moves
by moves to and from new source and target intervals
$[0,\epsilon/m_k]$ on arm $k$. The new product couplings have the same
net fluxes and legal unequal labels. Per unit selected mass the saving
is at least
$v^2/8-2v\epsilon/m_k-2(\epsilon/m_k)^2>0$ for small $\epsilon$;
the subtraction does not change since $d_k=0$. This is strict improvement.
If no arm is stationary and all active speeds equal $v$, the two sign
groups have equal total baseline density. Folding them onto the two
halves of an interval gives the exact monotone transport cost; label
splitting in proportion to $m_i$ lifts it with the same path lengths.
Its cubic coefficient is zero. This proves (27.2).

### 27.2. The finite-graph expansion and all its optimization variables

**Theorem 27.1.** Let a compact connected finite metric graph have edge
lengths $\ell_e>0$, constant baseline densities $m_e>0$ and Lipschitz
functions $a_e$. Suppose $\sum_e m_e\ell_e=1$ and
$\sum_e\int_0^{\ell_e}a_e=0$, and set
$\mu_t=(m_e+t a_e)\,dx$ on its edges. Use the conservative weak
Kirchhoff action $\int J^2/m\,dx\,dr$ and its lower-semicontinuous
completion. Orient each edge and let $d_{e0},d_{e1}$ range over
$$
 d_{e0}+d_{e1}=I_e:=\int_0^{\ell_e}a_e,\qquad
 \sum_{ev\text{ incident to }v}d_{ev}=0.
$$
Write
$$
 A_e(x)=\int_0^x a_e,\quad J_e(x)=d_{e0}-A_e(x),\quad
 G(d)=\sum_e\int_0^{\ell_e}\frac{J_e(x)^2}{m_e}\,dx.
$$
This feasible affine space is nonempty. The strictly convex coercive
quadratic $G$ has a unique minimizer $d^*$. As $h\to0$,
$$
 W(\mu_{-h/2},\mu_{h/2})^2
   =h^2G(d^*)+|h|^3\sum_v\mathcal C(m_v,d_v^*)+O(h^4).             \tag{27.5}
$$
The remainder is uniform on compact families with fixed topology,
positive lower bounds for edge lengths and densities, upper bounds for
them, and uniform bounds for both $\|a_e\|_\infty$ and
$\operatorname{Lip}(a_e)$. It includes loops with their two endpoint
labels. Subdividing an edge creates a degree-two cell with equal
densities and opposite fluxes, whose value is zero by (27.2).

**Proof.** Nonemptiness follows by assigning an edge's integral load to
its two endpoints and correcting vertex imbalances with the connected
incidence matrix. The remaining freedom consists of divergence-free
cycle currents, including loop currents. The quadratic part is positive
definite on these currents.

First establish a statement for every optimal coupling, rather than only
for one selected sequence. The affine preparation curve with flux $hJ(d^*)$
has centered action $h^2G(d^*)+O(h^4)$, since the odd term in the reciprocal
density integrates to zero. The static optimal cost is at most this
action, by Erbar–Forkert–Maas–Mugnolo, Theorem 3.8(ii). Any sequence of
static optimizers therefore converges to the diagonal coupling of $\mu_0$.
In fact
$$
 \sup\{\operatorname{dist}(x,y):(x,y)\in\operatorname{supp}\pi_h\}
       \longrightarrow0.                                      \tag{27.6}
$$
If not, pass to a subsequence of support pairs converging to distinct
$x,y$. Choose a strict interior point $z$ of a minimizing path from $x$
to $y$. The full support of $\mu_0$ puts $(z,z)$ in the support of the
diagonal limit. For each coupling in a further subsequence there are
support pairs tending to $(z,z)$, by positive mass in its shrinking open
neighborhoods and weak convergence. Pairwise cyclic monotonicity would
then imply
$\operatorname{dist}(x,y)^2\le\operatorname{dist}(x,z)^2+
\operatorname{dist}(z,y)^2$, which is false. The same compactness argument
works for the stated compact model families: identify edges by normalized
coordinates, pass to convergent lengths and densities, and use the
convergence of their path metrics and positive full support.

Take the bound in (27.6) smaller than $\min_e\ell_e/3$. A minimizing path
cannot contain a complete edge between consecutive vertex visits. It
thus either stays in its original interval or crosses one vertex between
distinct half-edges. Such paths are unique at this scale. In particular,
on a loop an across-vertex move between its opposite endpoint
neighborhoods is classified as a vertex crossing, even though its source
and target belong to the same physical edge. It is not classified as a
direct interval move.

The source and target marginals crossing each endpoint are full-density
initial radial intervals. For if $x_1<x_2$ on one half-edge, the first
point stays directly with target radius $y_e$ while the second crosses
to radius $y_j$ on another half-edge, exchanging their targets reduces
the specified squared path lengths by
$2(x_2-x_1)(y_e+y_j)>0$. The actual new shortest distances are at most
these specified lengths, so optimality forbids the pair. Vertex atoms
are absent in the endpoint marginals. Crossings at the other endpoint
have source radii near the far end and cannot interrupt this order.
The transposed argument treats target cuts. These observations apply
unchanged to opposite ends of a loop. Between the two cuts on an edge,
the remaining direct coupling is increasing: a decreasing pair would
improve by the usual quadratic interval swap, again using upper bounds
on the swapped shortest distances. Conversely disjoint endpoint cuts
with equal remaining masses give a physical coupling by increasing
interval matching and feasible vertex marked couplings.

This optimal coupling has an absolutely continuous dynamical lift.
For every ordered crossed half-edge pair its radial support is antitone,
since its cost is $(x+y)^2$. Both its marginals are absolutely continuous
submeasures of the endpoint laws. Except on countably many vertical
segments, carrying no source mass, it is given by a nonincreasing map
$y=T(x)$. At interpolation time $r\in(0,1)$ the signed folded coordinate
is $-(1-r)x+rT(x)$, whose decrease between any two source radii has
magnitude at least $(1-r)$ times their separation. Its inverse on its
image is Lipschitz. Hence a null set has a source-null inverse image,
the interpolated law is absolutely continuous, and a vertex has zero
mass at every such time. Direct increasing interval interpolation has
the corresponding expansion by at least $1-r$. The finite sum of these
path families retains absolute continuity. They follow the actual unique
short graph geodesics. Chain rule along the paths gives the weak equation
against continuous edgewise $C^1$ tests. The barycentric velocity is
measurable, and conditional Jensen bounds its integrated action by the
mean squared path speed, exactly the static cost. Thus static and dynamic
infima agree for these data, even with an edge-density requirement before
completion. The converse from Theorem 3.8(ii) and lower semicontinuity
also apply to the completed action. No vertex storage or interchange
penalty has been added.

We next prove that the cuts are on the $h$ scale, without assuming it in
the expansion. Let $b^-_{ev},b^+_{ev}$ be their source and target masses,
$R=\sum b^-_{ev}=\sum b^+_{ev}$ and $d^h_{ev}=b^+_{ev}-b^-_{ev}$.
Equation (27.6) gives $R=o(1)$. The vertex sums of $d^h$ vanish and
$d^h_{e0}+d^h_{e1}=hI_e$. For a direct pair $(x,y)$ put
$s=y-x$ and $z=(x+y)/2$. Exact equality of the mass coordinates gives
$$
 m_es+\tfrac h2(A_e(x)+A_e(y))=d^h_{e0}.
$$
Consequently $s=O(R+h)$ and, for $H_e(z)=d^h_{e0}-hA_e(z)$,
$$
 m_es=H_e(z)+O(hs^2).                                           \tag{27.7}
$$
This uses the Lipschitz derivative of $A_e$. If $p=m_e-ha_e(x)/2$ and
$q=m_e+ha_e(y)/2$, the transported mass density in $z$ is exactly
$$
 \frac{2pq}{p+q}
  =\frac{p+q}{2}-\frac{(p-q)^2}{2(p+q)}
  =m_e+O(h|s|+h^2).                                            \tag{27.8}
$$
In particular it is the harmonic mean, rather than either endpoint
density. Factoring (27.7) by $s$ only when $s\ne0$ gives
$s^2=(H_e/m_e)^2(1+O(h(R+h)))$; the zero case has $H_e=0$ as well.
The omitted midpoint intervals have length $O(R)$. Since
$\sup H_e^2\le K(\int H_e^2/m_e+h^2)$, integration yields the lower
bound
$$
 \text{direct cost}\ge(1-K(R+h))E_h-KRh^2,
 \qquad E_h=\sum_e\int H_e^2/m_e\ge h^2G(d^*).
$$
For example, the supremum estimate follows by writing $H_e$ as a
constant minus the uniformly bounded primitive $hA_e$ and using the
positive lower edge length. The crossed cost is at least $cR^3$: a radial
submeasure of density at most $M_0$ and mass $b$ has second moment at
least $b^3/(3M_0^2)$, and $(x+y)^2\ge x^2+y^2$. Comparing with the sharp
leading upper bound, and using $R=o(1)$, gives
$$
 cR^3\le Kh^2R+Kh^3.
$$
Thus $R=O(h)$, uniformly on the indicated compact families.

For $h>0$ write $b^-=hU$, $b^+=hV$ and $d=V-U$. These variables are now
bounded, and $d$ is a feasible tangent flux. Conversely every bounded
feasible set of cuts and marked plans gives disjoint physical end
intervals for sufficiently small $h$. Equations (27.7)–(27.8) improve to
$$
 s=hJ_e(z)/m_e+O(h^3),\qquad \frac{2pq}{p+q}=m_e+O(h^2).
$$
The left omitted midpoint interval has length
$h(U_{e0}+V_{e0})/(2m_e)+O(h^2)$, by inversion of the two endpoint
cumulative densities. At the right end use $J_e(\ell_e)=-d_{e1}$.
It follows, uniformly on bounded cuts, that
$$
 \text{direct cost}=h^2G(d)
      -h^3\sum_{ev}\frac{(U_{ev}+V_{ev})d_{ev}^2}{2m_e^2}+O(h^4).
$$
A crossed source mass coordinate $hz$ has radius
$hz/m_e+O(h^2)$, and likewise for targets. The crossed cost is therefore
$h^3$ times the radial part of (27.1), up to $O(h^4)$, uniformly over
bounded cuts and their marked couplings. This establishes a comparison
of minima with uniform errors, not an assumption that optimizers vary
smoothly with $h$.

Use the cell minimizers at $d^*$ for the upper bound. For the lower bound
let $d$ be the flux of any optimal cuts. Strict quadratic minimization
and the previously proved local Lipschitz estimate give
$$
 \begin{split}
 \text{cost}\ge{}&h^2G(d^*)+h^3\sum_v\mathcal C(m_v,d_v^*)\\
 &+c_0h^2\|d-d^*\|^2-Kh^3\|d-d^*\|-O(h^4).
 \end{split}
$$
Completing the square bounds the last line from below by $-O(h^4)$.
If there is no cycle freedom, no such term is needed. This explicitly
optimizes the cycle variables; replacing them using mere convergence
would not have justified an $O(h^4)$ remainder. Endpoint reversal gives
the $|h|^3$ expression. This proves (27.5). $\square$

### 27.3. A compact continuous certificate problem, with relays

For a fixed vertex put $v_i=d_i/m_i$ and $V=\max_i|v_i|$. An equivalent
linear problem minimizes
$$
 \sum_{i\ne j}\int k_{ij}(x,y)\,d\eta_{ij},\qquad
 k_{ij}(x,y)=(x+y)^2-\tfrac12(v_i^2+v_j^2),                       \tag{27.9}
$$
over off-diagonal marked couplings whose aggregate source and target
marginals on label $i$ are each bounded by $m_i\,dx$, and whose target
mass minus source mass is $d_i$. No one-way restriction is imposed.
Indeed an initial interval plan is feasible for this problem. Conversely,
compress each source and target marginal radially toward zero, at full
density $m_i$, preserving its mass and label. Its radii only decrease,
so its squared radial cost cannot increase, while the subtracted term
stays fixed. The result is a plan for (27.1). Both infima agree.

**Lemma 27.2 (Radius cutoff).** There is a minimizer of (27.9) supported
on $[0,3V/2]$ on every ray.

**Proof.** If $V=0$, the empty plan minimizes. Otherwise start from an
attained initial-interval minimizer and let $r$ be its largest source or
target radius. Transpose if necessary so this is a source radius on
label $i$. Its target interval has radius at least $r-V$. If $r>3V/2$,
select equal small masses of outgoing moves near source radius $r$ and
incoming moves near that target interval's outer radius. These sets of
moves are disjoint since $i\to i$ is forbidden. Pair the selected moves
$i\to j$ and $k\to i$ by a product coupling preserving the chosen portions.
Write their radii as $x_i,y_j,x_k,y_i$, with
$x_i\ge r-\epsilon$, $y_i\ge r-V-\epsilon$, and all radii at most $r$.
If $k\ne j$, replace the two moves by $k\to j$. The original cost minus
the replacement is
$$
 x_i^2+y_i^2+2(x_i-x_k)y_j+2x_ky_i-v_i^2
       \ge(r-\epsilon)^2-2\epsilon r-V^2>0.
$$
If $k=j$, delete both moves; their cost sum is at least
$(r-\epsilon)^2+(r-V-\epsilon)^2-2V^2>0$.
Choose $\epsilon$ sufficiently small for both inequalities. The edits
preserve every label's net flux and decrease the remaining marginals
pointwise. They are feasible for the relaxed capacity problem. Radial
compression then gives a prefix competitor with still no larger cost,
contradicting minimality. This use of relaxed feasibility is essential:
the edited marginals need not themselves be initial intervals. $\square$

Here is the exact certification scheme used below. Put $R=3V/2$,
$\Delta=R/n$, $x_s=s\Delta$. Choose rational node potentials
$\alpha_{is},\beta_{is}\le0$ and rational prices $\lambda_i$.
Compute the maximum positive violation of all inequalities
$$
 \alpha_{is}+\beta_{jt}+\lambda_j-\lambda_i
             \le k_{ij}(x_s,x_t),\qquad i\ne j.
$$
Subtract it from every source potential. Interpolate both potentials
linearly and subtract $\gamma(x)=(x-x_s)(x_{s+1}-x)$ on each mesh
interval. The bilinear interpolation of $(x+y)^2$ is
$(x+y)^2+\gamma(x)+\gamma(y)$, so the resulting continuous potentials
satisfy the exact dual inequalities and remain nonpositive. Their
capacity integrals are the trapezoid integrals less the source shift
times $R\sum_i m_i$ and less
$R\Delta^2\sum_i m_i/3$ for the two $\gamma$ corrections. Adding
$\sum_i\lambda_i d_i$ gives a lower bound on the true cell minimum.
This is weak duality directly: a nonpositive potential integrated
against a marginal bounded by $m_i\,dx$ is at least its full-capacity
integral. The cutoff lemma is what permits a dual restricted to $[0,R]$.

The primal below uses **consecutive packed intervals**, which is also
the lift actually evaluated by the retained generating code. A literal
Voronoi-interval lift is a different valid construction and has different
second moments; the two must not be conflated. Let nonnegative rational
arcs $w_{isjt}$ have node source and target usages $S_{is},T_{is}$.
Take a common scale $0<\sigma\le1$ so that each scaled usage is at most
$m_i$ times that node's Voronoi-cell length (half-length at the ends).
For the source on label $i$, allocate consecutive intervals of lengths
$\sigma S_{is}/m_i$, starting at zero in increasing $s$ order. Do the
same separately for its target with lengths $\sigma T_{is}/m_i$.
Their endpoints are at most $R$. Lift each scaled arc to the product
of uniform probability measures on its allocated source and target
intervals. Summing arcs gives exactly density $m_i$ on each nonempty
allocated interval. For an interval $[a,b]$, the radial moments are
$$
 \mathbb E X=(a+b)/2,\qquad
 \mathbb E X^2=(a^2+ab+b^2)/3.
$$
Thus every arc's integral of (27.9) is exactly rational.

Let $r_i=d_i-\sigma(\sum_sT_{is}-\sum_sS_{is})$ be the exact residual.
Its sum is zero. Add source intervals $[R,R+(-r_i)/m_i]$ when $r_i<0$
and target intervals $[R,R+r_i/m_i]$ when $r_i>0$. If
$E=\sum_i(r_i)_+>0$, put product-coupled mass $(-r_i)r_j/E$ on each
negative-to-positive residual label pair. Their labels differ, their
densities saturate exactly the added capacities, and their fluxes repair
the residual exactly. These intervals do not overlap the old ones.
This is a feasible continuous primal even if its added radii exceed $R$:
the cutoff is required for the restricted lower bound, whereas an upper
competitor may lie anywhere. All added costs are included, not discarded
as rounding error.

### 27.4. Exact separation within the same physical full-data fibre

**Theorem 27.3.** In the positive continuum fibre of §25, let
$$
 x^B=(4/5,-2/5,-2/5),\qquad x^{A_q}=(44/65,-46/65,2/65).
$$
There are centered cubic coefficients $C_B,C_{A_q}$ for the original
continuum distance such that
$$
 W_x(\mu_{x,-h/2},\mu_{x,h/2})^2
       =g_0h^2+C_x|h|^3+O(h^4),\qquad
 C_B-C_{A_q}\ge\frac{665764243}{10^{12}}>0.                       \tag{27.10}
$$
Both models have the same complete labelled tip heat and DN data,
including all the harmonic preparations and their releases specified in
§25. The thermal ground metric and topology are the same.

**Proof.** The two rational triples have sum zero and squared sum $24/25$.
They therefore belong to the original circle and retain strict physical
positivity. For a unit physical edge of conductivity $c_e$ and capacity
$\rho_e$, put $\ell_e=\sqrt{\rho_e/c_e}$ and $x=\ell_e z$. In thermal
length the endpoint law is
$$
 \mu_{x,t}=m_e(1+tq_x)\,dx,\qquad m_e=c_e\ell_e/M,
 \quad M=11/2.
$$
The physical flux is unchanged by this coordinate transformation; its
action becomes $\int J^2/[m_e(1+tq_x)]\,dx\,dr$. The source is
$a_e=m_eq_x$, which is affine on each edge and constant on a loop.
Let $\phi_0$ be exactly the Neumann potential of §25. For an oriented
physical edge $u\to w$ its outgoing tangent endpoint fluxes are
$$
 \begin{split}
 d_{eu}&=\frac{c_e}{M}
   [\phi_0(w)-\phi_0(u)+\ell_e^2(2q_u+q_w)/6],\\
 d_{ew}&=\frac{c_e}{M}
   [\phi_0(u)-\phi_0(w)+\ell_e^2(q_u+2q_w)/6].
 \end{split}                                                     \tag{27.11}
$$
Both loop endpoints must be retained in (27.11). The edge equation and
Kirchhoff sums hold exactly. Moreover $J_e/m_e=\partial_x\phi_0$, so its
pairing with every divergence-free cycle current vanishes. These fluxes
are precisely $d^*$, not an arbitrarily chosen solution of the divergence
constraints. Their energy is exactly $g_0$ of §25.

The accompanying standard-library [exact replay](../kron-continuum-27/replay.py)
independently reconstructs
the physical graph, affine harmonic field, polynomial Neumann derivative,
thermal densities and both endpoint fluxes. It verifies the physical
capacity $11/2$, zero preparation mean, harmonic and tangent Kirchhoff
equations, the polynomial edge equation, $g_0$, and the derivative formula
from §25 using exact rationals. The core elimination numerator has entries
$99/25,51/25,99/25$ in both models, as follows also from their common two
moments. The full labelled response and prepared release identities are
then exactly those proved in §25, with no loss of boundary labels or of
the preparation experiment.

Apply Theorem 27.1 and sum the vertex cells. The retained mesh certificate
has $n=190$ and SHA-256
`836b609c60f7e70c9a82295f02f7cef1407a652ae4349c616bd52ba2e45f0c67`.
Its integers are rational inputs with denominator $10^{12}$, regardless
of how they were suggested. The independent replay checks 7,004,352
node inequalities by lossless integer scaling, makes the stated exact
source-potential correction, and evaluates the continuous dual integrals.
It also constructs the packed-interval primal and its exact residual
repair. All decisions use integers and rational numbers; neither a
floating optimum nor a solver success tolerance is a premise.
Outward rounding of the resulting rational bounds gives
$$
 \begin{array}{c|cc}
  &\text{lower bound}&\text{upper bound}\\ \hline
 C_B&-136214031766/10^{12}&-135531021551/10^{12}\\
 C_{A_q}&-137613471695/10^{12}&-136879796009/10^{12}.
 \end{array}
$$
Subtracting the second upper bound from the first lower bound gives
(27.10). The replay additionally checks the fixed manuscript bytes at
the pinned commit when passed `--theory-repo`; its manuscript SHA-256 is
`1d52da54a9d1c242a382cabfa11872e0a8d51b33ae2586ac7711dbce9ac3167c`.
$\square$

**Corollary 27.4.** For all sufficiently small nonzero $h$, these same
two physical models have distinct centered distances at preparation
center zero. Their squared-distance difference is at least
$(665764243/(2\cdot10^{12}))|h|^3$. In particular the zero-center target
is not determined by the common complete boundary data.

More generally let $\operatorname{osc}C$ be the range width of the
continuous coefficient $C_x$ over the original circle. It is positive
by (27.10). Under the common transcript law, with any common conditional
observation noise and adaptive boundary experiments of §25, the minimax
expected absolute errors at center zero satisfy
$$
 R_{\rm sq}(0,h)=\tfrac12\operatorname{osc}C\,|h|^3+O(h^4),\qquad
 R_{\rm dist}(0,h)=\frac{\operatorname{osc}C}{4\sqrt{g_0}}h^2
                                                        +O(|h|^3).
$$
Indeed compactness and the uniform expansion give the target range;
the identical observation law forces half that range by the triangle
inequality, and the constant midrange attains it. Square-root expansion
uses $g_0>0$. This does not assert that the displayed rational designs
are global extrema. The reflected pair $x,-x$ of §26 has equal centered
distances at center zero by its port-exchange isometry; the two models
in (27.10) are different members of the circle.

### 27.5. Uniform joint rates on the whole original fibre

The graph proof also applies to a positive edgewise affine baseline
$b_e(x)$ in place of the constant $m_e$. The endpoint densities in each
vertex cell are then $b_e(v)$, and its tangent quadratic is
$G_b(d)=\sum_e\int J_e^2/b_e$. Here are the required changes, including
the estimates before the cut scale is known. The exact direct mass
equation becomes
$$
 b_e(z)s+\tfrac h2(A_e(x)+A_e(y))=d^h_{e0},\qquad
 z=(x+y)/2,\quad s=y-x,
$$
since the integral of an affine function between $x,y$ is $b_e(z)s$.
Thus $s=O(R+h)$ and $b_e(z)s=H_e(z)+O(hs^2)$. The two endpoint
densities have arithmetic mean $b_e(z)+O(h|s|)$ and difference
$O(|s|+h)$. Their harmonic mean is consequently
$$
 b_e(z)+O(h|s|+(|s|+h)^2).
$$
Initially this gives the same relative $O(R+h)$ lower estimate needed
to prove $R=O(h)$. Afterwards it is $b_e(z)+O(h^2)$, and
$s=hJ_e(z)/b_e(z)+O(h^3)$. Inverse cumulative masses at an endpoint
have radius $hU/b_e(v)+O(h^2)$. The direct omitted intervals and the
crossed kernel therefore give precisely (27.5), with $G_b$ and the
endpoint densities, and a uniform $O(h^4)$ remainder. The flux
optimization and dynamical lift are unchanged. This proves the extension;
it does not rely on an unproved small perturbation of a constant-density
formula.

Apply it to $b_e(x)=m_e(1+tq_x(x))$ and $a_e=m_eq_x$ in §25. These are
edgewise affine with common positivity and regularity bounds for nearby
$t$. Let $C_x(t)$ denote the sum of the vertex cells at their minimizing
tangent fluxes and their actual endpoint baseline densities. The finite
strictly convex quadratic has coefficients smooth in $t$ and a uniformly
invertible Hessian on the cycle space. Thus its minimizer is locally
Lipschitz in $t$, uniformly in the original compact fibre. The cell is
also locally Lipschitz in its positive density parameters: its feasible
set in mass coordinates is independent of those parameters, and its
cost kernel and subtraction are uniformly Lipschitz on bounded cuts.
Hence $C_x(t)=C_x(0)+O(|t|)$ uniformly.

Write $C(x)=C_x(0)$ and $k_x=g_x'(0)=-\kappa\cos(3\vartheta)$.
The reciprocal-resolvent estimate of §25, together with this affine-
baseline extension, proves
$$
 F_{x,h}(t)=g_0+t k_x+|h|C(x)+O((|t|+|h|)^2),                   \tag{27.12}
$$
uniformly as $(t,h)\to(0,0)$ with $h\ne0$. Set
$$
 \mathcal R(t,h)=\operatorname{range}_x\{t k_x+|h|C(x)\}.
$$
The full common observation law and the half-range argument now give
the more precise joint estimates
$$
 \begin{aligned}
 R_{\rm sq}(t,h)&=\frac{h^2}{2}\mathcal R(t,h)
                         +O(h^2(|t|+|h|)^2),\\
 R_{\rm dist}(t,h)&=\frac{|h|}{4\sqrt{g_0}}\mathcal R(t,h)
                         +O(|h|(|t|+|h|)^2).
 \end{aligned}                                                   \tag{27.13}
$$
For the distance formula, expand the square root of (27.12) uniformly
using $g_0>0$; the correction is quadratic in $|t|+|h|$ before taking
the range. This avoids assuming that the same models extremize the
two leading terms.

Port exchange gives $C(-x)=C(x)$ and $k_{-x}=-k_x$. For the pair with
$|k_x|=\kappa$ their values in the braces differ by $2\kappa|t|$.
Also their paired averages are $|h|C(x)$ and lie in the interval of all
values. Therefore
$$
 \max\{2\kappa|t|,\ |h|\operatorname{osc}C\}
 \le\mathcal R(t,h)
 \le2\kappa|t|+|h|\operatorname{osc}C.                            \tag{27.14}
$$
Since $\operatorname{osc}C\ge665764243/10^{12}>0$, this proves matching
orders $h^2(|t|+|h|)$ and $|h|(|t|+|h|)$ on every joint scale, including
$t=0$. If $t/|h|\to c\in\mathbb R$, the exact asymptotic constants in
(27.13) are the respective normalizations of
$\operatorname{range}_x\{c k_x+C(x)\}$. If $|t|/|h|\to\infty$,
(27.14) yields the slope constants of §26. The exact global extremizing
angles of $C$ and of the mixed expression have not been calculated.

### 27.6. Sources and scope

The [retained certificate](../kron-continuum-27/fibre-certificate.input.json)
and [input provenance](../kron-continuum-27/provenance.json) accompany the
portable replay. From this checkout run
`python3 -B docs/develop/kron-continuum-27/replay.py`. It uses only the
Python standard library and those adjacent rational inputs. The optional
`--theory-repo PATH` additionally checks the pinned pre-append manuscript.

The physical fibre, harmonic preparations, common complete labelled
boundary data, Neumann potential and reciprocal-resolvent tangent
formula are inherited from §§25–26 at the fixed Theory revision above.
The local cell and graph localization were developed in the accompanying
`kron-vertex-cusp` proofs. This independent audit checks that construction
and makes explicit the loop classification, midpoint-density identity,
cycle-variable error estimate, relaxed-cutoff justification and the
packed-interval certificate lift used in the retained exact replay. The rational fixture
candidate data were generated on that separate line; this replay does
not run or import its LP solver. The independent centered-expansion
derivation and comparison in `kron-centered-transport` are credited as
parallel work; their comparison output is not an input to (27.10).
The joint-scale argument in §27.5
independently checks the affine-baseline extension and range comparison
of the separate `kron-vertex-cusp/joint-fibre-proof.txt`.

The dynamic/static correspondence is established prior work of Matthias
Erbar, Dominik Forkert, Jan Maas and Delio Mugnolo, *Gradient flow
formulation of diffusion equations in the Wasserstein space over a
metric graph*, arXiv:2105.05677v2, Definition 3.2, Theorem 3.8 and
Corollary 3.18 (DOI 10.3934/nhm.2022023). Their weak formulation uses
continuous edgewise differentiable tests and action $\int|v|^2\,d\mu\,dr$;
for $\mu=m\,dx$ and $J=mv$ this is exactly $\int J^2/m$. Their §4 treats
branching via monotone interval rearrangements and lack of entropy
semiconvexity, rather than the centered expansion (27.5).

Earlier work of J. M. Mazón, J. D. Rossi and J. Toledo, *Optimal Mass
Transport on Metric Graphs*, SIAM J. Optim. 25 (2015), 1609–1632,
DOI 10.1137/140995611, is identified in the Erbar–Forkert–Maas–Mugnolo
introduction as treating the $p=1$ metric-graph problem and approximation
of Kantorovich potentials. Its bibliographic record was checked; no
centered $W_2$ cubic expansion is imported from that work.

Martin Burger, Ina Humpert and Jan-Frederik Pietschmann, *Dynamic optimal
transport on networks*, arXiv:2101.03415v2, is relevant comparison work:
it includes vertex storage and a parameter-dependent interchange cost.
Those extra terms are not substituted for the conservative action here.
The repository search for the exact metric-graph source and the marked
centered-cell formulation, together with the inspected primary metric-
graph paper and bibliographic searches for local cubic expansions, did
not identify an existing theorem providing (27.5) or this fixed-fibre
certificate. This is a bounded source comparison, not a global priority
claim. All analytic steps and the exact finite comparison used above
are supplied explicitly.

## 追加锚（本行以下为增补区）

## 28. Exact stationary relays in the original marked transport cell

This continuation uses the actual cell $\mathcal C(m,d)$ of (27.1), or
its equivalent capacity problem (27.9), at Theory revision
`013239407c694e15684b9d12a7ef6c59b9e9e998`. Labels remain physical
endpoint half-edges; in particular the two ends of a loop are distinct.
The radial coordinate is thermal length. Write $v_i=d_i/m_i$.
The capacity formulation allows every distinct-label arc, with cost
$(x+y)^2-(v_i^2+v_j^2)/2$, aggregate marginal caps $m_i\,dx$ on each
side, and target mass minus source mass $d_i$. Initial-interval
compression, attainment and feasibility are those of §§27.1 and 27.3.

### 28.1. Aggregation and the balanced-speed value

**Lemma 28.1 (Stationary aggregation).** Any finite collection of
stationary labels, $d_i=0$, can be replaced by one stationary label
whose density is their sum, without changing $\mathcal C$.

Proof. Merge the labels and drop every arc between them. Dropped arcs
have nonnegative cost, the combined stationary flux remains zero, and
the combined marginal cap is the sum of the caps. Conversely lift a
plan for the merged label by assigning each stationary endpoint to
label $i$ with probability $m_i/\sum_{d_j=0}m_j$. Every individual
cap and zero flux hold. No stationary-to-stationary arc is needed in
this lift, and all surviving costs are unchanged. The two inequalities
between infima prove equality. $\square$

**Theorem 28.2 (Closed rational balanced-speed coefficient).** Suppose
$v_i\in\{-V,0,V\}$ with $V>0$ and both active signs present. Let $m>0$
be the total positive density, also the total negative density by
$\sum_i d_i=0$, and let $k\ge0$ be total stationary density divided by
$m$. For arbitrarily many labels in each group,
$$
 \mathcal C(m,d)=-mV^3\frac{k(k+6)}{3(k+4)^2}.                    \tag{28.1}
$$
There is an attaining plan with stationary crossing mass
$mVk/(k+4)$ in each direction.

Proof. Scale radii by $V$ and masses by $mV$. Both active group
densities are then one and speeds are $\pm1$. Put $z=1/(k+4)$,
$a=3z$, and define on $[0,1]$
$$
 f(x)=\begin{cases}
 1-(1+k)x,&0\le x\le z,\\
 4z-x,&z\le x\le a,\\
 (1-x)/(1+k),&a\le x\le1.
 \end{cases}                                                   \tag{28.2}
$$
The seam values are $f(z)=a$, $f(a)=z$; $f(0)=1$, $f(1)=0$.
Thus $f$ is a continuous decreasing involution, including $k=0$.

Use negative labels only as sources and positive labels only as
targets, with aggregate density one on $[0,1]$. Match high negative
radii $x\in[a,1]$ to low radii $f(x)\in[0,z]$, selecting positive
and stationary targets in proportions $1/(1+k)$ and $k/(1+k)$.
The combined low target density is $1+k$. Transpose this matching,
exchanging active signs: low negative and stationary sources go to
high positive targets. Match the middle negative interval $[z,a]$
to its reflection $4z-x$ on the positive side. Each stationary
marginal is exactly $k\,dx$ on $[0,z]$. Split active assignments
among labels proportionally to their densities, and use Lemma 28.1
for stationary labels. The individual fluxes and caps hold. Every
used arc has different labels, since active signs differ and a relay
joins a stationary label to an active label.

For a global dual, put $H'=f$ on $[0,1]$ and
$H(2z)=2z^2$. Differentiation on each piece, the involution and
continuity give
$$
 H(x)+H(f(x))=xf(x).
$$
Indeed on the middle interval
$H(x)=4zx-x^2/2-4z^2$. At the remaining endpoints,
$$
 H(0)=-z+kz^2/2,\quad H(1)=-H(0),\quad
 U(x)=2H(x)+x^2,\quad U(z)=0,\quad
 L=U(1)=1+2z-kz^2\ge1.
$$
Extend $U(x)=L$ and $H(x)=(L-x^2)/2$ for $x\ge1$.
The extension is continuous and concave: its derivative changes from
$f(1)=0$ to $-1$ at $1$, a downward jump. For $0\le x\le1$,
$y\mapsto xy-H(y)$ is minimized at $f(x)$; at $x=0,1$ the same
conclusion follows from the one-sided derivatives. For $x\ge1$ its
minimum occurs at $y=0$, and $H(x)\le H(1)$. Consequently
$$
 H(x)+H(y)\le xy,\qquad U(x)+U(y)\le(x+y)^2
 \quad(x,y\ge0).                                               \tag{28.3}
$$
Also $U$ is increasing on $[0,1]$, since $U'=2(f+x)>0$ there.
Put $u=U-L\le0$, $w=\min(U,0)\le0$ and $\lambda=L-1/2\ge1/2$.
Give negative, positive and stationary labels flux prices
$-\lambda,+\lambda,0$. Their source/target capacity potentials are,
respectively, $(u,0)$, $(0,u)$ and $(w,w)$. The dual convention is
$\alpha_i(x)+\beta_j(y)+\lambda_j-\lambda_i\le k_{ij}(x,y)$.
Here is the full ordered group check, with $-$, $+$ and $0$ denoting
negative, positive and stationary labels. Within-group rows apply
only to distinct physical labels.

| Arc | Dual check |
| --- | --- |
| $-\to+$ | $u(x)+u(y)+2\lambda=U(x)+U(y)-1\le(x+y)^2-1$ |
| $-\to0$ | $u(x)+w(y)+\lambda=U(x)+w(y)-1/2\le(x+y)^2-1/2$ |
| $0\to+$ | $w(x)+u(y)+\lambda=w(x)+U(y)-1/2\le(x+y)^2-1/2$ |
| $+\to-$ | $-2\lambda\le-1\le(x+y)^2-1$ |
| $+\to0$ | $w(y)-\lambda\le-1/2\le(x+y)^2-1/2$ |
| $0\to-$ | $w(x)-\lambda\le-1/2\le(x+y)^2-1/2$ |
| $-\to-$ | $u(x)\le x^2-1\le(x+y)^2-1$ |
| $+\to+$ | $u(y)\le y^2-1\le(x+y)^2-1$ |
| $0\to0$ | $w(x)+w(y)\le0\le(x+y)^2$ |

The relay rows use $w\le U$. For the same-sign rows,
$U(x)\le x^2+L-1$: before $1$ this is $H(x)\le H(1)$;
after $1$ it is $x^2\ge1$. These inequalities cover the unbounded
radial domain and every unused arc. Since $U(z)=0$, the stationary
potential is $U$ on $[0,z]$ and zero beyond. Capacity potentials
vanish outside the saturated marginal intervals. On every used arc,
(28.3) is an equality and the stationary radius is at most $z$.
Integration therefore gives equality of the primal and weak dual
bound; all dual capacity integrals are finite. The normalized primal
value is
$$
 2(k+1)\int_0^z(1-ky)^2\,dy+2z(4z)^2-1
 =-\frac{k(k+6)}{3(k+4)^2}.
$$
The subtraction is exactly one, since only the two unit active
marginals carry a speed penalty. Rescaling proves (28.1). $\square$

**Corollary 28.3 (Actual zero-parameter hub in the harmonic fibre).**
At any hub with $x_i=0$ in the original positive fibre of §25, its
local centered cubic contribution is
$$
 -\frac4{27}\frac1{11}\left(\frac{4075}{3876}\right)^3
 =-\frac{67667921875}{4323622449168}.                            \tag{28.4}
$$

Proof. Keep both design edges and both ends of the hub loop. Each
has conductivity one, thermal length $1/2$ and density
$c_e\ell_e/M_{\rm phys}=1/11$, with $M_{\rm phys}=11/2$.
The original harmonic tuning is $q_a=25/76$, $q_b=-25/76$, $q_i=0$,
$\phi(a)=0$, $\phi(b)=P=-15875/15504$, $\phi(i)=P/2$.
The physical derivative formula of §25, or (27.11), gives outgoing
thermal speeds $-P+q_a/12=4075/3876$ and its negative on the two
design edges; the factor two converts physical to thermal length.
Both loop speeds vanish. Thus $m=1/11$, $k=2$ in (28.1). This is a
local hub value, not the sum over the whole graph. $\square$

### 28.2. Unequal active speeds at high stationary density

**Theorem 28.4 (First stationary-density correction).** Fix finitely
many active labels with $m_i>0$, $d_i\ne0$, $\sum_i d_i=0$, and add
stationary labels of total density $M$. Put
$$
 A=\sum_i(d_i)_+>0,\qquad S=\frac16\sum_i m_i|v_i|^3.
$$
Let $X,Y$ be the increasing unnormalized-mass quantiles on $[0,A]$
of $\sum_{d_i<0}m_i\mathbf1_{[0,|v_i|]}dx$ and
$\sum_{d_i>0}m_i\mathbf1_{[0,|v_i|]}dx$, respectively. With
$I=\int_0^A(A-u)(X(u)+Y(u))\,du$, the actual all-arc optimum satisfies
$$
 \mathcal C(m,d;M)=-S+\frac{2I}{M}+O(M^{-3/2})\quad(M\to\infty).
                                                                    \tag{28.5}
$$
Constants may depend on the fixed active data, including their
nonzero speeds. For all sufficiently large $M$, a fixed $K$ gives
the separate error bounds
$$
 -KM^{-3/2}\le\mathcal C+S-2I/M\le2A^3/(3M^2).                 \tag{28.6}
$$

Proof. Aggregate the stationary labels by Lemma 28.1 and compress
marginals as in §27.3. If an active label has the two cut lengths
$r_i,r_i+|v_i|$, its radial moments minus its speed subtraction are
$$
 \frac{m_i}{3}\{r_i^3+(r_i+|v_i|)^3\}
 -\frac{m_i}{2}(2r_i+|v_i|)v_i^2
 =-\frac{m_i|v_i|^3}{6}
   +m_i\left(\frac23r_i^3+|v_i|r_i^2\right).                    \tag{28.7}
$$
Every remaining term is nonnegative: the product cost $2\int xy$
and the stationary radial moments. Hence $\mathcal C\ge-S$.
For an upper bound use one-way active cuts and route everything
through the stationary label with cut length $A/M$ on both sides.
Antitone matching of each active group to the stationary quantile
$u/M$ has exact cost
$$
 -S+2I/M+2A^3/(3M^2).                                         \tag{28.8}
$$
This plan is feasible for all $M>0$ and lifts to every stationary
label; in particular a minimizing plan has $\mathcal C+S=O(M^{-1})$.
By (28.7), every active $r_i=O(M^{-1/2})$. Thus its active marginal
supports and masses are uniformly bounded for $M\ge1$.

Let $\alpha$ be the mass of all active-to-active arcs and
$D=\sum_{\rm active}m_i$. For $\alpha>0$, the capacity bounds put at
most $\alpha/4$ of that mass at $x\le\alpha/(4D)$ and at most
$\alpha/4$ at $y\le\alpha/(4D)$. At least $\alpha/2$ therefore has
both coordinates larger, so these arcs alone contribute at least
$\alpha^3/(16D^2)$ to $2\int xy$. The bound also holds at $\alpha=0$.

Let $\mu_-^M$ be the active-source marginal of arcs into the
stationary label, and $\mu_+^M$ the active-target marginal of arcs out
of it. In total variation norm (mass of the variation measure), each
differs from its prescribed one-way negative or positive measure by
at most $\alpha+2\sum_i m_i r_i$. Indeed the extra initial strips
account for at most $2\sum_i m_i r_i$, and removing active-to-active
arcs removes $\alpha$ mass. This comparison retains wrong-sign
active strips rather than assuming that those arcs disappear.

For the first partial marginal of mass $T$ and quantile $Q$, the
corresponding stationary target marginal has density at most $M$.
Its increasing quantile is at least $u/M$. The product rearrangement
inequality gives
$$
 M\int xy\ge\int_0^T(T-u)Q(u)\,du.
$$
The same applies to the other relay direction. For a bounded
nonnegative measure $\mu$ of mass $T$ with increasing quantile $Q_\mu$,
$$
 F(\mu):=\int_0^T(T-u)Q_\mu(u)\,du
       =\frac12\int_0^\infty\mu((x,\infty))^2\,dx.             \tag{28.9}
$$
Layer cake integrates $T-u$ over
$T-\mu((x,\infty))<u<T$. Endpoint choices in quantiles do not affect
these integrals. If two measures have support in $[0,B]$ and masses
at most $T_*$, their tail difference is bounded by their total
variation norm, so
$|F(\mu)-F(\nu)|\le BT_*\|\mu-\nu\|_{\rm TV}$.
Consequently the two relay product costs together are bounded below
by $2I/M-K(\alpha+\sum_i r_i)/M$.

Keep separately the nonnegative active excess in (28.7) and the
active-to-active product bound. With fixed $c>0$ this yields
$$
 \mathcal C+S\ge2I/M+c\sum_i r_i^2+c\alpha^3
                  -K(\alpha+\sum_i r_i)/M.                    \tag{28.10}
$$
Completing each square costs $O(M^{-2})$.
For $\alpha\ge0$, the minimum of $c\alpha^3-K\alpha/M$ is
$-2K^{3/2}M^{-3/2}/(3\sqrt{3c})$. Equations (28.8) and (28.10)
prove both sides of (28.6), hence (28.5). No finite-$M$ suppression
of other arc types or balanced-speed assumption is used. $\square$

### 28.3. Antecedents, attribution and verification scope

The capacity equivalence, original thermal normalization, harmonic
potential, endpoint fluxes and graph-level centered expansion are
reused from §§25–27 at the pin above. In particular §27.1 already
proves strict negativity in the presence of a stationary arm and the
balanced active zero criterion without stationary arms. The new
content here is the exact rational value and its all-arc continuous
dual, its actual $x_i=0$ hub specialization, and the unequal-speed
large-stationary-density correction with the two error bounds.
A bounded search of current Theory manuscripts for stationary relay
and marked cubic formulations found no other supplier for these
formulas; this is repository-derived continuation, not a global
literature priority claim. The dynamic/static correspondence remains
the prior work and exact scope cited in §27.6.

The ordinary proof was supplied by the separate `kron/proof.txt`
research line. The `delivery-kron` line independently audited all
ordered group arcs, endpoint transitions, capacities, physical tuning,
the total-variation tail functional and both error estimates, and
prepared this append and the [compact exact replay](../kron-stationary-relay-28/replay.py).
Run `python3 -B docs/develop/kron-stationary-relay-28/replay.py` with
SymPy installed. It checks symbolic rational identities for arbitrary
$k$, the integrated primal/dual equality, exact original hub tuning,
the tail identity on a nonuniform measure, and the algebra of the
error minimization. The continuum inequalities and measure arguments
are the ordinary proofs above; replay sampling and numerical
exploration are not proof premises. No Lean verification, coverage
or freezing is claimed. Scoped formalization remains pending at
[request #1155](https://github.com/the-omega-institute/trureturing-requests/issues/1155).

## 追加锚（本行以下为增补区）

## 29. Unequal sign speeds and the exact criterion for direct routing

Use the original marked cell (27.1), equivalently (27.9), at Theory
revision `bc8bd5de3ba576c754c124339ae9de36fec9c7a2`. There are finitely many
physical half-edge labels, each of positive thermal density $m_i$,
with $\sum_i d_i=0$. Every distinct-label arc is allowed. Write
$v_i=d_i/m_i$. No normalization of $\sum_i m_i$ is imposed.

### 29.1. Exact unequal-speed cell and all its optimizers

**Theorem 29.1 (One speed per active sign).** Suppose the negative speeds
are all $-p$ and the positive speeds all $q$, with $p,q>0$. Let $a,b>0$
be their respective total densities, $k\ge0$ the total stationary density,
and $A=ap=bq$. Set
$$
 s=(\sqrt a+\sqrt b)^2,\qquad z=\frac A{k+s}.
$$
Then the unrestricted marked optimum is
$$
 \mathcal C=-\frac{A^3}{6}(a^{-2}+b^{-2})
       +\frac{A^3\{k(a+b)+s^2\}}{3ab(k+s)^2}.                 \tag{29.1}
$$
Every optimizer uses only negative-to-positive arcs, negative-to-stationary
arcs and stationary-to-positive arcs. Negative source marginals have
density $m_i$ on $[0,p]$, positive target marginals on $[0,q]$, and both
stationary marginals on $[0,z]$. Their aggregate radial pairing is unique.
Each relay direction carries mass $kz$. Freedom in assigning physical
labels is precisely that consistent with these individual marginals and
the radial pairing. In particular, if $k=0$, every optimizer is direct and
$$
                 \mathcal C=-\frac A6(p-q)^2.                 \tag{29.2}
$$

Proof. Stationary aggregation is Lemma 28.1. Put
$$
 X=\frac{A-(b+k)z}{a},\qquad Y=\frac{A-(a+k)z}{b}.
$$
Then $z<X<p$, $z<Y<q$, and
$(X-z)(Y-z)=4z^2$. The decreasing map between the aggregate source and
target radial laws is
$$
 f(x)=\begin{cases}
 (A-(a+k)x)/b,&0\le x\le z,\\
 (A-kz-ax)/b,&z\le x\le X,\\
 (A-ax)/(b+k),&X\le x\le p.
 \end{cases}                                                \tag{29.3}
$$
Its source law is $(a\mathbf1_{[0,p]}+k\mathbf1_{[0,z]})dx$ and
target law $(b\mathbf1_{[0,q]}+k\mathbf1_{[0,z]})dy$; the pushforward
identity follows by differentiating each affine piece. The seam values
are $f(z)=Y$, $f(X)=z$, $f(0)=q$ and $f(p)=0$. No pair has both radii
in $[0,z]$ except on null sets, so splitting each low mixture by density
uses no stationary-to-stationary arc. Splitting each active group by
density gives the required individual fluxes and capacities.

Here is a dual on the entire unbounded radial domain. Choose $h'=f$ on
$[0,p]$ with $h(z)=-z^2/2$, and define
$j(y)=yf^{-1}(y)-h(f^{-1}(y))$ on $[0,q]$. Thus $j'=f^{-1}$, both
functions are strictly concave, and $h(x)+j(f(x))=xf(x)$. Integration
on the middle interval gives $2j(z)+z^2=4z^2-(X-z)(Y-z)=0$.
Set $U=2h+x^2$, $W=2j+y^2$. They are strictly increasing on the active
intervals, with $U(z)=W(z)=0$. Extend $U$ and $W$ constantly beyond
$p$ and $q$, respectively, and extend $h=(U(p)-x^2)/2$,
$j=(W(q)-y^2)/2$ there. These extensions remain concave: the derivative
jumps from zero to $-p$ or $-q$ at the outer endpoint.

For $0\le x\le p$, the minimum of $xy-j(y)$ is at $y=f(x)$.
For $x>p$, it is at $y=0$ and $h(x)<h(p)=-j(0)$. This also proves
the endpoint cases and gives
$$
 F(x,y):=(x+y)^2-U(x)-W(y)\ge0\quad(x,y\ge0),                 \tag{29.4}
$$
with equality exactly on the graph of (29.3). Write $h_p=h(p)$,
$j_q=j(q)$. Direct integration gives the strictly positive numbers
$$
 h_p=\frac{A^2(k+3a+4\sqrt{ab}+b)}{2a(k+s)^2},\qquad
 j_q=\frac{A^2(k+a+4\sqrt{ab}+3b)}{2b(k+s)^2}.                 \tag{29.5}
$$
Give the negative, positive and stationary labels prices
$-\Lambda_-,+\Lambda_+,0$, where
$\Lambda_-=2h_p+p^2/2$, $\Lambda_+=2j_q+q^2/2$. Their source and
target capacity potentials are respectively
$(U-U(p),0)$, $(0,W-W(q))$ and $(c_s,c_t)$, where
$c_s(x)=\min(U(x),0)$ and $c_t(y)=\min(W(y),0)$. All are nonpositive.
In the convention
$\alpha_i(x)+\beta_j(y)+\lambda_j-\lambda_i\le
(x+y)^2-(v_i^2+v_j^2)/2$, all ordered group slacks are as follows.
Within-group rows concern distinct physical labels only.

| Arc | Nonnegative dual slack |
| --- | --- |
| $-\to+$ | $F$ |
| $-\to0$ | $F+W(y)-c_t(y)$ |
| $0\to+$ | $F+U(x)-c_s(x)$ |
| $+\to-$ | $(x+y)^2+2h_p+2j_q$ |
| $+\to0$ | $(x+y)^2+2j_q-c_t(y)$ |
| $0\to-$ | $(x+y)^2+2h_p-c_s(x)$ |
| $-\to-$ | $2(h_p-h(x))+2xy+y^2$ |
| $+\to+$ | $2(j_q-j(y))+2xy+x^2$ |
| $0\to0$ | $(x+y)^2-c_s(x)-c_t(y)$ |

The last six rows exclude all their arcs from every optimizer: the
reverse rows are strictly positive, same-sign slack can vanish only
at an outer endpoint paired with zero, and stationary-only slack is
positive (including at $(0,0)$, where both clipping potentials are
negative). The capacity bounds exclude atoms at the exceptional points.
On a forward relay, zero slack further requires the stationary radius
to be at most $z$. The strictly negative capacity potentials force
saturation below $p,q,z$, respectively; zero arc slack excludes any
extra tail. Equality in (29.4) then fixes the radial pairing. This proves
the assertions about every optimizer, including $k=0$.

The constructed plan saturates every nonzero capacity potential and
uses only zero-slack arcs, so its objective equals the finite weak-dual
bound. Its radial objective before speed subtraction is
$$
 \begin{aligned}
 &(a+k)\int_0^z[q+x(1-(a+k)/b)]^2\,dx\\
 &+(b+k)\int_0^z[p+y(1-(b+k)/a)]^2\,dy\\
 &+a\int_z^X[(A-kz)/b+x(1-a/b)]^2\,dx.
 \end{aligned}                                               \tag{29.6}
$$
Subtract $A(p^2+q^2)/2$. Substitution of $X,z$ and the elementary
quadratic integral gives (29.1); setting $a=u^2,b=w^2,A=1$ reduces
its algebra to rational identities, and cubic radius scaling restores
$A^3$. When $k=0$, $f(x)=q-ax/b$ and (29.1) reduces to (29.2).
When $a=b$, (29.1) is precisely (28.1), with its stationary-density
ratio $k/a$. Its large-$k$ correction is
$A^3(a^{-1}+b^{-1})/(3k)$, agreeing with (28.5). $\square$

### 29.2. The full criterion, without speed restrictions

**Theorem 29.2 (Direct optimality if and only if).** A direct sign plan
uses only arcs from $d_i<0$ to $d_j>0$. If $d\ne0$, its restricted
minimum equals $\mathcal C(m,d)$ if and only if there are no stationary
labels and the speeds $|d_i|/m_i$ are constant separately within each
sign. The two sign speeds may differ. In that case every full optimizer
is direct. In every other nonzero case every full optimizer carries
positive mass on non-direct arcs. If $d=0$, the empty plan is optimal.

Proof. Direct cuts are fixed: their active intervals are
$[0,|d_i|/m_i]$. The aggregate negative and positive laws have positive
piecewise constant densities throughout the interiors of their supports.
Their antitone quantile matching is a continuous strictly decreasing
map $f$ between the closed supports. It uniquely minimizes the mixed
term $2\int xy$; the second moments and speed subtraction are fixed.
It lifts to physical labels by their densities at the given radius.

Suppose negative labels $i,k$ have speeds $v_i>v_k\ge0$, where the
case $v_k=0$ also permits a stationary label. Choose $I=[L,R]$ of
positive length inside $(v_k,v_i)$, away from the endpoints of the
total negative support. Then $c=\min f(I)>0$; put $D=\max f(I)$
and $\eta=L-v_k>0$. Remove mass $\epsilon$ from label $i$ on $I$
in a direct optimizer, as a constant fraction of that portion.
Replace a removed pair $(i,x)\to(j,y)$ by
$(i,x)\to(k,t)$ and $(k,u)\to(j,y)$, with independent uniforms
$$
 t\in[0,\delta],\qquad u\in[v_k,v_k+\delta],\qquad
 \delta=\epsilon/m_k.
$$
Use the removed source and target marginals exactly. At $k$, the target
prefix is new and the source prefix is extended from $[0,v_k]$ to
$[0,v_k+\delta]$. At every other label the original marginal is
preserved. Thus this is feasible for (27.1) itself; all arcs have
different labels. No compression is needed.

The cost change per removed pair, including all speed penalties, is
$$
 (x+t)^2+(u+y)^2-(x+y)^2-v_k^2.
$$
Writing $t=\delta s$, $u=v_k+\delta r$ with $r,s\in[0,1]$, this is
$$
 2(v_k-x)y+2\delta\{xs+(v_k+y)r\}+\delta^2(s^2+r^2).
$$
Choose $\delta>0$ no larger than
$$
 \min\left(1,\frac{\eta c}{2(R+v_k+D+1)},
                 \frac{m_i|I|}{2m_k}\right).
$$
The expression is then at most $-\eta c<0$, and the selected fraction
is at most $1/2$. Hence the total cost decreases by at least
$\epsilon\eta c$. This works for every positive density $m_k$,
however small, and arbitrary fixed speeds. Transposing treats unequal
positive speeds. If any label is stationary, take any active negative
label and an interior $I\subset(0,v_i)$ in the same construction.
These cases exhaust failure of the stated conditions. Conversely,
Theorem 29.1 at $k=0$ proves sufficiency and the assertion about all
optimizers. Attainment of the full cell from §27.1 and strict comparison
with the direct minimum give the remaining assertion. For $d=0$ all
costs are nonnegative. $\square$

The zero-value criterion (27.2) is different: unequal sign speeds can
give a strictly negative value while every optimizer remains direct.

### 29.3. Consequence for the actual harmonic preparations

**Corollary 29.3 (Every original hub requires non-direct cell traffic).**
At preparation center zero, every hub of every model in the original
positive circle of §25 has a strict gap between the direct restricted
cell value and its true value. Every optimizer of its marked cell
uses non-direct arcs.

Proof. For hub parameter $r=x_i\in[-4/5,4/5]$, retain the two design
edges and both physical endpoint labels of its loop. The thermal
densities are $(1+r)/11,(1-r)/11,1/11,1/11$. Substituting the actual
harmonic field and Neumann potential of §25 in (27.11) gives the signed
outgoing speeds
$$
 H-Br,\quad -H-Br,\quad \frac{25r}{304},\quad\frac{25r}{304},
 \qquad H=\frac{4075}{3876},\quad B=\frac{925}{816}.             \tag{29.7}
$$
The design speeds have opposite signs. At $r=0$ both loop labels
are stationary. At $r\ne0$ they have the sign of $r$ and are slower
than the design speed of that sign, since
$$
 H-(B+25/304)|r|\ge\frac{305}{3876}>0.
$$
Theorem 29.2 applies. At $r=0$ the exact cell value is the local
number (28.4). At nonzero $r$, (29.1) does not apply, since one sign
has two distinct speeds. Through Theorem 27.1 these are the actual
local contributions to the centered continuum cubic coefficient of
the prescribed harmonic preparations. The graph, ground metric,
boundary observations and action remain exactly those of §§25–27;
no auxiliary star preparation is substituted. $\square$

### 29.4. A finite gap with no stationary label

**Proposition 29.4 (A decisive three-ray witness).** For three unit-density
labels and $d=(-1,1-e,e)$, $0<e\le1/20$, the direct restricted minimum
exceeds the full marked minimum by at least $151/12000$.

Proof. The exact balanced-relay plan at $(-1,1,0)$ has value $-7/75$
by Theorem 28.2, with both third-label cuts of length $1/5$.
Re-evaluating its speed penalties at $(-1,1-e,e)$ changes its cost
by $e-7e^2/10$. Append a source prefix $[0,e]$ on label two and
extend the third target prefix by $[1/5,1/5+e]$. Couple these new
intervals by normalized products of uniforms. The prefixes, distinct
labels and desired net fluxes hold exactly. The new radial cost is
at most $e(1/5+2e)^2$, and its speed subtraction is nonpositive. Thus
$$
 \mathcal C\le-7/75+e+e(1/5+2e)^2\le-233/6000.
$$
For direct routing, compression fixes the negative law to density one
on $[0,1]$. The positive aggregate quantile is $Y(u)=u/2$ for
$u\le2e$, and $Y(u)=u-e$ thereafter. Antitone matching minimizes its
radial cost, and $x+Y(1-x)\ge1-e$. Hence
$$
 \mathcal C_{\rm direct}\ge(1-e)^2-
       \frac{1+(1-e)^3+e^3}{2}
       =-\frac{e+e^2}{2}\ge-\frac{21}{800}.
$$
The two bounds differ by $151/12000$. All three speeds are nonzero.
This unit-density fixture is an abstract marked cell; the original
harmonic hubs have the physical densities and speeds of (29.7). $\square$

### 29.5. Attribution, comparison and replay

The cell, capacity equivalence, attainment, thermal normalization,
harmonic preparations and graph-level expansion are inherited from
§§25–27. Section 28 already supplies stationary aggregation, the
balanced-speed formula, its zero-parameter hub specialization and the
general large-stationary-density expansion. The additional results
here are the unequal sign-speed formula at every finite stationary
density, its full optimizer classification, the direct-optimality
criterion for arbitrary finite tangent data, and (29.7)'s consequence
throughout the actual harmonic fibre.

The ordinary proofs originated on the separate `kron/unequal-proof.txt`
and `kron/one-way-criterion.txt` research line. This independent audit
rederived their arc slacks, integrated primal and dual, endpoint case
and prefix-preserving insertion, and derived the uniform actual-hub
speed separation. The independent [exact replay](../kron-exact-cell-29/replay.py) imports none of
that line's replay or solver output. It also solves the physical
Dirichlet and Neumann linear systems in three original fibre models,
including a zero-parameter hub, and checks the tangent energy.

The primary dynamic/static metric-graph correspondence remains the
prior work of Erbar, Forkert, Maas and Mugnolo, arXiv:2105.05677v2,
Theorem 3.8 and Corollary 3.18. Their §4 and Lemma 4.2 treat branching
and monotone rearrangements in an entropy nonconvexity example. Those
facts and classical rearrangement are not claimed as new. A bounded
comparison of the pinned §§25–28, current Theory manuscripts and that
primary paper found no supplier of (29.1) or Theorem 29.2. This is a
repository-derived continuation, without a global priority assertion.
The cubic expansion and common full boundary-data law are reused,
not newly proved here. Run
`python3 -B docs/develop/kron-exact-cell-29/replay.py` with SymPy installed.
The optional `--theory-repo PATH` also verifies the immutable manuscript
pin above. The 131 exact checks include all ordered arc slack identities,
primal/dual integrals, the zero-stationary endpoint, insertion algebra,
the three-ray witness and a separate physical graph reconstruction.
The continuum and measure inequalities are the ordinary proofs above.
Scoped formalization remains pending at
[request #1155](https://github.com/the-omega-institute/trureturing-requests/issues/1155). No global extremizing angle, complete unequal
speed finite-density formula, finite-separation route classification,
Lean verification, coverage or freezing is claimed.

## 追加锚（本行以下为增补区）
