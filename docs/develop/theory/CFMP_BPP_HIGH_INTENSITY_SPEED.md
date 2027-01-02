# High-intensity speed on the actual hyperbolic Poisson–Delaunay graph (BPP speed endpoint)

## 0. Precise theorem, prior work, and remaining question

For every d≥2 let P_λ be an isometry-invariant Poisson point process of intensity λ relative to hyperbolic volume in real H^d of curvature −1. Root its actual Delaunay 1-skeleton by Palm at o, and degree-bias the root law for simple random walk X. Let L_λ and s_λ denote respectively ambient hyperbolic and graph-distance speeds of X. Then for λ≥1
    L_λ ≤ C_d λ^(−2/d),       s_λ ≤ C'_d λ^(−1/d).             (0.1)
In particular s_λ→0 at high intensity. This settles the high-intensity endpoint, quantitatively, of the speed question in Benjamini–Paquette–Pfeffer arXiv:1409.4312 (BPP) §1 Discussion/Open questions, for the actual Poisson–Delaunay graph, not a surrogate random lattice or weighted diffusion. For d=2, the advertised bounds are O(λ^-1) and O(λ^-1/2). Strict monotonic decrease and continuity of s_λ on (0,∞) are not established; no full BPP speed conjecture or separate open KPI asserted unless independently screened.

Prior public results explicitly credited:
- BPP arXiv:1409.4312 §1 proposed deterministic graph speed, continuous strictly decreasing, limits s(0+)=1 and s(∞−)=0. Their d=2 anchored expansion and positive speed are earlier.
- Carrasco–Lessa–Paquette (CLP) arXiv:1710.00733 Thm4/5, Cor3, Thm6 and Cor5 prove degree-biased distance stationarity, ergodicity/determinism, low-intensity ambient asymptotic and low-intensity graph speed→1. None are claimed new. Their positive-speed ray convergence Lemma12/§12 and discrete entropy facts are donors.
- Paquette arXiv:1707.00308 (Distributional lattices on Riemannian symmetric spaces, primary theorem Cor1.10) proves positive ambient and graph speeds for actual Poisson–Delaunay graph in all dimensions of real hyperbolic space. Benjamini–Krauz–Paquette arXiv:2008.01063 proves higher-dimensional anchored expansion, not new. Recent arXiv:2610.40067 reports singular harmonic exit measure for all intensities (different question).
- Gouëzel–Mathéus–Maucourant arXiv:1209.3378 proves stronger entropy-vs-drift inequalities for symmetric iid walks on countable groups; our reversible rooted-environment argument is in the same spirit, not claim of originality for classical group inequality. Carrasco–Piaggio–Lessa 2016 Lemma5.1 gives graph speed²/2≤entropy, also proved directly below.
- A bounded primary-literature search for high-density graph speed/ambient speed rate in actual hyperbolic Poisson–Delaunay graphs found the known low-density asymptotics, not this bound. The qualitative high-density limit alone also follows from upper semicontinuity under suitable stationary local convergence to Euclidean Delaunay and zero limit speed, so the substantive result here is the uniform quantitative rate with explicit probabilistic mechanism, not a priority claim merely for the easy endpoint.

Repository-first: current protected geometry work has AHNR first-moment, exact CP boundary convergence, P8.5 compactification, actual CFMP polyhedral patterns and P8.2 Martin quotient. Fresh organization code searches across trureturing, trureturing-source-theories, trureturing-books and trureturing-research for “Poisson Delaunay high intensity speed”, “BPP_HIGH_INTENSITY” and “Poisson Delaunay speed” returned no hits (default-branch search). Organization PR search for “BPP high intensity” and “high-density Delaunay” returned none; “Poisson-Delaunay speed” returned only current #2169 conformal/polyhedral first-moment boundary companion, which explicitly does not claim a speed estimate. This is a bounded negative priority screen (not proof of absence from every branch). This theorem works directly with the physical hyperbolic embedding, which is appropriate to P8.5 speed comparison; it is not an additional CFMP geometry closure or a proof of stationary CP alignment.

## 1. A general reversible boundary entropy–drift estimate

Let a reversible stationary rooted embedded network in H^d have a genuine two-sided Markov walk with conditionally independent future/past given the rooted marked environment E. Edges carry the literal ambient distances; let r=d_H(X_0,X_1), with E r²<∞. Assume the ambient trajectory from every vertex converges to ∂H^d in both time directions (automatic in our positive-speed Poisson–Delaunay application; see below), ambient speed L is deterministic and exists in L1, and for every s>d−1 the partition function
    Z_s(E,o)=Σ_{v∈V} exp(−s d_H(o,v))
has E log Z_s<∞. Assume also E log d_G(o)<∞ under stationary degree-biased law for simple random walk, ensuring integrability of the neighbor likelihoods; alternatively the corresponding finite first-step entropy suffices. Let μ_v be the actual quenched ambient exit measure from v (need not be nonatomic or realize full Poisson boundary).

Define Busemann increments with sign
    f_{o,v}(ξ)=lim_{z→ξ}[d_H(v,z)−d_H(o,z)].
They satisfy f_{v,o}=−f_{o,v} and |f_{o,v}|≤r. In H^d the limit exists as z tends to boundary; it is intrinsic and isometry-equivariant. Let ξ^- be the backward walk's ambient limit. By stationarity of ambient distances, writing A_n=E d_H(X_0,X_n),
    A_{n+1}−A_n=E[d_H(X_{-n},X_1)−d_H(X_{-n},X_0)].
The integrand tends to f_{o,X_1}(ξ^-) and is bounded by r, hence dominated convergence and Cesàro yield
    L=E[∫f_{o,v} dμ_o],                                  (1.1)
where v=X_1. In the conditional two-sided Markov walk, past and future independent given E,o; negative-time transition kernel is the same simple walk by reversibility, so conditional on E and v the backward endpoint has law μ_o. Reversal of the oriented marked edge (recentered by common isometry if using rooted frames) and antisymmetry of f then give exactly
    2L=E[∫ f_{o,v}(ξ) (dμ_o−dμ_v)(ξ)].                  (1.2)
No assumption that ξ^- independent of rooted geometry, or of the local angular directions; only conditional independence of past from next edge given environment.

Let TV denote total variation sup over measurable sets, so |∫ f(dμ_o−dμ_v)|≤2r TV. Write D(μ||ν) for KL divergence. Pinsker TV²≤D/2 and Cauchy–Schwarz give
    L²≤ E[r²] J/2,     J=E[D(μ_o||μ_v)]=E[D(μ_v||μ_o)].  (1.3)
The last equality is oriented-edge reversal. This is also valid for L=0 trivially. The possible random environment and unbounded local degrees are retained, not replaced by an iid increment model.

Let H_n=E[H(X_n|E,o)] be annealed expectation of quenched endpoint entropy, with H denoting discrete Shannon entropy in nats. Chain rule and rooted stationarity make H_n subadditive; E first-step log degree finite ensures H_n≤n H_1. Write h=lim H_n/n=inf H_n/n.

For each fixed environment the first-step equation μ_x=Σ_y P(x,y)μ_y and irreducibility imply mutual absolute continuity of all μ_x. For neighbors x,y, dμ_y/dμ_x≤1/P(x,y) and ≥P(y,x), so its log is bounded by the log degrees at the two endpoints. Let Ξ be the actual future ambient limit of X. Given full path to time j+1, its conditional law is μ_{X_{j+1}}. Along each finite path the RN derivatives telescope μ_o-a.e.:
    log(dμ_{X_n}/dμ_o)(Ξ)
       =Σ_{j=0}^{n-1} log(dμ_{X_{j+1}}/dμ_{X_j})(Ξ).
This is legitimate at Ξ by equivalence of the measures and conditional law given each finite path. Every summand integrable under annealed law by the neighbor log-degree bound and stationarity. Taking expectations, each term has mean J by conditional future law and stationary oriented edges. Thus
    nJ = E[I(X_n; Ξ | E,o)] ≤ H_n,                     (1.4)
where I is mutual information (if interpreted as the conditional random variable before averaging, the outer expectation is as written). This proves J≤h using only that geometric exit is a Markov boundary factor; no theorem identifying full Poisson boundary or additional measure regularity required.

For fixed s>d−1 use Gibbs comparison on the actual embedded vertex set:
    H(X_n|E,o) ≤ s E[d_H(o,X_n)|E,o]+log Z_s(E,o).        (1.5)
Indeed relative entropy to probabilities e^{-s d_H(o,v)}/Z_s is nonnegative (support of X_n finite since graph locally finite), so the inequality is exact. Divide annealed expectation by n, use L1 drift and finite E log Z_s, then s↓d−1:
    h≤(d−1)L.                                          (1.6)
Combining with (1.3), either L=0 or division by L yields the general quantitative small-step bound
    L≤(d−1) E[r²]/2,       h≤(d−1)^2 E[r²]/2.             (1.7)

Finally for discrete graph distance, the standard reversible Carne–Varopoulos inequality
    p_n(o,w)≤2 sqrt(d_G(w)/d_G(o)) exp(−d_G(o,w)^2/(2n))
gives
    H_n/n≥E[d_G(o,X_n)^2/(2n²)]−log2/n:
the annealed expected log degree difference is exactly0 under stationarity. Since d_G(o,X_n)/n≤1 and converges almost surely to deterministic graph speed s_G, dominated convergence gives h≥s_G²/2 (cf. Carrasco–Piaggio–Lessa 2016 Lemma5.1). Consequently
    s_G ≤ (d−1) sqrt(E[r²]).                             (1.8)
The estimate is for actual graph-distance speed, not a comparison assuming bounded edge lengths or quasi-isometry.

## 2. Actual Palm Delaunay neighbor estimate, uniformly at large intensity

We now bound annealed degree-biased second moment of r on the genuine hyperbolic Poisson–Delaunay graph without assuming local limit interchange.

For fixed o,x∈H^d with r=d_H(o,x)>0, consider the two-point Palm process P_λ∪{o,x}, with P_λ an independent PPP. If o,x are Delaunay adjacent, there is a geodesic ball B(c,R) with both points on its boundary and no points of P_λ in the open interior: a common Voronoi facet provides a center equidistant to the two nuclei and no nearer point (choose a finite facet point). Necessarily R≥r/2. Along the geodesic from o to c choose y at t=r/4 from o. Then B(y,t)⊂B(c,R), since d(c,y)=R−t and the triangle inequality for the open ball gives distance<R. In particular B(y,t) is empty of P_λ. Note unlike the intersection-of-all-balls bound used for low intensity in CLP, this uses existence of an empty ball in an unknown direction and then a finite net; it works at small r without any additive radius loss.

Choose a maximal t/2-separated finite net y_i on sphere S(o,t). It covers the sphere within t/2, and the radius-t/4 balls centered at net points have disjoint interiors, contained in B(o,5t/4). Thus the net size N≤V_d(5t/4)/V_d(t/4), where V_d is hyperbolic ball volume. Some net point satisfies d(y_i,y)≤t/2, so open B(y_i,t/2)⊂B(y,t) is empty. Union bound using deterministic nets (can choose arbitrarily, no graph/equivariant dependence required in this Palm estimate) gives
    P_λ(o~x) ≤ [V_d(5r/16)/V_d(r/16)] exp(−λ V_d(r/8)).   (2.1)
This is a bound for actual Delaunay adjacency, valid for every r and every λ.

For V_d(R)=|S^{d−1}| ∫_0^R sinh(u)^{d−1} du, standard inequalities sinh u≥u and sinh u≤C u for u≤1 imply constants c,C depending only d such that for r≤1,
    V_d(r/8)≥c r^d,       V_d(5r/16)/V_d(r/16)≤C,
while for r≥1 the ratio ≤C exp(Cr) (denominator≥V_d(1/16)>0, numerator exponential) and V_d(r/8)≥c r^d still. Hence
    P_λ(o~x)≤ C exp(−cλ r^d), 0<r≤1,
    P_λ(o~x)≤ C exp(Cr−cλ r^d), r≥1.                      (2.2)
For any fixed k≥0, Campbell–Mecke under one-point Palm gives
    E[Σ_{x~o} d_H(o,x)^k]
      = λ |S^{d−1}| ∫_0^∞ r^k sinh(r)^{d−1} P_λ(o~x_r) dr.   (2.3)
For λ≥1, on r≤1 use (2.2) and sinh r≤C r:
    λ ∫_0^1 r^{d+k−1} exp(−cλ r^d) dr ≤ C_{d,k} λ^(−k/d),
by substitution u=λ^(1/d)r and integrating to ∞.
For r≥1 use sinh r≤e^r and split the exponent:
    λ∫_1^∞ r^k exp(C' r−cλr^d) dr
      ≤ λ exp(−cλ/2) ∫_1^∞ r^k exp(C'r−c r^d/2) dr.
The remaining integral is finite since d≥2, and prefactor is O_{d,k}(λ^-k/d) for λ≥1. Combining,
    E[Σ_{x~o} d_H(o,x)^k]≤C_{d,k} λ^(−k/d).               (2.4)
With k=2 divide by E deg(o)≥1 (connected infinite Delaunay graph) to degree-bias:
    E_stationary[r²] ≤ C_d λ^(−2/d).                      (2.5)
This normalization is exactly E_stationary[r²]=E_Palm[Σ_{x~o}r(x)^2]/E_Palm deg(o), since conditional next vertex uniform under SRW. No hidden independence between degree and edge length.

## 3. All integrability, stationarity, and boundary hypotheses for Poisson–Delaunay

The argument of §2 also bounds the maximum neighbor distance R_o in one-point Palm: on event R_o≥r there is an empty ball B(y,r/4) for some y on S(o,r/4), by the identical geometric construction, so the same deterministic net gives P(R_o≥r) bounded by (2.1). In particular for integer m≥1, the probability tail is ≤C exp(Cm−cλ m^d).

D=deg(o) is bounded by the number N_m of P_λ points in B(o,m) whenever R_o≤m. For each fixed λ>0, Poisson moments at B(o,m) grow at most exponentially in m. Splitting into events R_o∈[j,j+1), Cauchy–Schwarz gives
    E D² ≤ Σ_{j≥0} (E N_{j+1}^4)^{1/2} P(R_o≥j)^{1/2}<∞,
since d≥2 and the stated tail eventually overwhelms any exponential. Thus E_stationary log D finite, and more moments if needed. This argument also justifies finite expected degree for every λ from k=0 version extended with constants depending on λ if λ<1.

For s>d−1 the unweighted Palm Z_s=1+Σ_{x∈P_λ} e^{-s d_H(o,x)} has finite first and second moments by the standard Poisson integral moment formula (volume grows e^{(d−1)r}); hence E_stationary log Z_s≤ E_Palm[D Z_s]/E_Palm D <∞ by Cauchy–Schwarz. This checks the precise Gibbs entropy assumption.

The actual marked Palm network is reversible after degree bias (BPP Prop1.5 d2; CLP17 PartII in arbitrary dimensions). Two-sided marked stationary law can be constructed by drawing past and future independently conditional on rooted environment, with isometry-equivariant recentering; reversibility ensures both directions use the same simple random walk. CLP17 Thm5/Cor3 gives ergodicity and deterministic speeds. Finite first ambient moment from (2.5) and Kingman's theorem give convergence of normalized ambient distance in L1 (CLP17, or subadditive ergodic theorem for nonnegative stationary integrable distance increments); graph-distance bounded by n similarly. Positive speed for each fixed λ>0 in H^d is established by Paquette distributional-lattice Cor1.10 and cited by CLP17 §7; if L=0 the inequality already trivial but ambient convergence is known in this setting. Actual forward boundary convergence follows from positive ambient speed and integrable step length by CLP17 Lemma12/§12: step length divided by n→0 via stationary integrability and Borel–Cantelli; in H^d the angular increment of each pair of points at distances at least (L−ε)n from o and mutual separation o(n) is exponentially small by hyperbolic cosine law, so angular directions converge while distances→∞. Negative-time convergence follows by reversibility. Root-probability conull events transfer to all graph starts by countable irreducibility and equivalence of degree bias/Palm. Thus all assumptions in §1 hold with the literal actual ambient boundary law, no unproven regularity.

Insert (2.5) in (1.7)–(1.8) to obtain (0.1), as claimed. This completes quantitative high-intensity endpoint for every d≥2. It also proves h_λ=O_d(λ^-2/d) for quenched walk endpoint entropy rate. Does not assert matching lower rates, monotonicity, finite positive-density continuity, any limiting diffusivity, nor equivalence of CP and canonical speeds.
