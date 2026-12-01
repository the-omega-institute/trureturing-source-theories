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
