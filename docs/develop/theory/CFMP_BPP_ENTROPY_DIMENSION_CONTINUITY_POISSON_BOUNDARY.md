# Entropy, harmonic-dimension continuity, and geometric Poisson boundary for hyperbolic Poisson–Delaunay walks

## 0. Scope and exact donors

For every d≥2, λ∈(0,∞), consider the actual homogeneous Poisson–Delaunay 1-skeleton in curvature −1 real H^d, one-point Palm at o and degree-biased for stationary simple random walk X. Write h(λ) for asymptotic quenched random-walk endpoint entropy and L(λ)>0 for canonical ambient speed; these are deterministic by CLP arXiv:1710.00733. Then:
(A) The actual ambient endpoint Ξ∈∂H^d realizes the full Poisson boundary (in fact generates the quenched tail sigma field modulo null sets); its law is nonatomic and full support. This follows from conditional entropy and is valid in all d. In d=2 the geometric identification already follows from AHNR/Hutchcroft–Peres and is credited, not a first-solve claim.
(B) h(λ) equals the one-step boundary KL entropy
    J(λ)=E_{Q_λ}[(1/D_o) Σ_{v~o} D_KL(μ_v||μ_o)],
where μ_x is the actual quenched ambient exit law from x, and Q_λ degree-biased Palm. In particular λ↦h(λ) is continuous on (0,∞).
(C) By Sakamoto's exact-dimensionality theorem for these walks, their quenched harmonic Hausdorff dimension dim μ_o=h(λ)/L(λ) (ambient visual metric) is continuous for all λ>0,d≥2.

These are coherent companions to the exact BPP graph+ambient speed continuity clause, not a separate count of the BPP conjecture, and do not prove strict monotonicity of speed or dimension, sharp high-density lower rates, or a stationary CP alignment. Prior primary sources:
- CLP arXiv:1710.00733 Thm4/5, Cor3, Lemma12/§12 give actual marked midpoint-gauge stationarity, deterministic speeds/entropy and boundary convergence. Low-density speed→1 prior.
- Paquette arXiv:1707.00308 Prop4.1 (literal embedded Delaunay graph of Poisson nuclei in nonpositively curved nonamenable simply connected symmetric space) gives for t large P(B_G(o,R) not⊂B_H(o,tR))≤exp(−R e^{δt}) and as a consequence quenched graph-ball size exponential in R. It applies directly to H^d and any fixed λ>0; Cor1.10 positive speed.
- Sakamoto, *Dimension formula for harmonic measures in invariant random graphs on Gromov hyperbolic spaces*, E.T.D.S., Theorem6.17 (https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/dimension-formula-for-harmonic-measures-in-invariant-random-graphs-on-gromov-hyperbolic-spaces/B236EFBE107BD0625ABEB8E98AD914EC) explicitly covers the actual Poisson–Delaunay graph in real H^d for all d≥2, exact dimension h/l. Definitions2.4,2.14 specify quasi-metric exp(−Gromov product), the ordinary ambient visual chord metric up to constant in real H^d, and ambient speed. This dimension formula itself is credited, not new. Recent arXiv:2610.40067 singularity all intensities is also prior. General entropy criterion for random walks is classic Kaimanovich; we supply explicit conditioned stationary chain argument, not a claim of a new entropy criterion in general.
- In d=2 AHNR1501.04677 plus H-P1508.03923v2 Thm1.3 and canonical BPP convergence give Poisson boundary. A bounded primary search for explicit all-dimensional canonical Poisson–Delaunay geometric Poisson boundary and λ-continuity of h/dimension found prior exact-dimensionality and low-density dimension drop, not these exact conclusions. Fresh org code/PR searches for “Poisson Delaunay entropy continuity”, “Poisson Delaunay dimension continuity” and “Poisson Delaunay geometric Poisson boundary higher dimensions” found only protected high-intensity source CFMP_BPP_HIGH_INTENSITY_SPEED.md at 1b65442ef42d6d91d48f62defca2ceda51d3fa5f and unrelated arithmetic holographic RT fragments; PR matches only current #2172 high-intensity endpoint, not entropy continuity or d≥3 Poisson identification. This is bounded repository and literature priority evidence, not exhaustive global proof. No global first-solve KPI claimed for this structural extension.
- Exact current local donor: `jan03-bpp-speed-continuity-proof.md` final SHA256 04549e2338e68b3f42a3711ebc0c1aa70bc33ecfda112f67c283da9326d5d4c9 gives uniform compact-intensity degree/step bounds, robust local Delaunay topology, weak continuity of actual boundary marked law and continuity of L,s. `jan03-bpp-high-intensity-speed-proof.md` final SHA256 de8079f8dcf8863ca4dba4dd015e33c9c406033f1f86dfb0340faa0893c75669 gives exact one-step KL chain identity J≤h, and high-density bounds. These reuse the actual stationary graph law, not iid increment substitution.

## 1. Full boundary support and stationary conditioned forward law

Nonatomicity for every d was proved in the continuity donor §1 using stationary maximum atom argument and impossibility of an equivariant unique ideal boundary point of unrooted homogeneous PPP. Full support can also be checked directly now. By irreducibility, μ_x are all equivalent and have the same nonempty closed support S(E)⊂∂H^d, independently of chosen root, a measurable isometry-equivariant set of the unrooted Poisson configuration. Palm assertions transfer to all unrooted nuclei by Mecke and a countable compact cover. If this random closed set were proper with positive probability, some deterministic b in a countable dense subset of ∂H^d would have positive chance p of lying outside S(E). Choose an isometry one-parameter boost g_t with repeller b and attractor a≠b. On b∉S(E), compactness gives positive distance to b and g_t S converges into every neighborhood of a uniformly as t→∞. Isometry invariance and Fatou give P(S⊂closed B(a,ε))≥p for every ε>0. Let ε↓0: P(S={a})≥p. Rotations move a to arbitrarily many distinct points, all with equal probability, contradiction. Therefore S=∂H^d almost surely.

Let the stationary genuine two-sided walk under Q_λ be as in CLP17 Thm4, with midpoint isometries g_v exchanging o,v and gauge compositions G_n as in the continuity donor. Condition on the ACTUAL FUTURE ambient limit Ξ=ξ, not the independent-backward-mark model used to obtain weak continuity. The conditional law of the forward walk given (E,ξ) is genuinely Markov with
    p^ξ(x,y)=p(x,y) · dμ_y/dμ_x(ξ).                         (1.1)
For fixed E all μ_x are equivalent by connectedness/first-step equation. Choose simultaneous RN density versions for the countably many x and edges; for μ_o-a.e. ξ the first-step identity gives Σ_y p^ξ(x,y)=1 for every x. For a finite path, joint Markov cylinder probability multiplied by μ_{last}(dξ) gives exactly the product of (1.1) after dividing by μ_o(dξ), verifying the actual regular conditional path law. Thus no assumption that future mark is independent of the step.

Under the unconditional marked law ν_λ(dE,dξ)=Q_λ(dE)μ_o^E(dξ), the rooted conditioned pair (G_n E,G_n Ξ) is stationary along this forward p^ξ walk. That is immediate from CLP actual two-sided marked shift (E,(X_j))↦(g_{X_1}E,(g_{X_1}X_{j+1})) because geometric future endpoint of shifted path is g_{X_1} Ξ. The conditional step law is (1.1); we are NOT using the mark-independent kernel K of the backward-mark uniqueness argument here. Root/mark recentering is exactly the same gauge and the conditioned transition probabilities transform equivariantly. This checks the required stationarity for the entropy argument.

## 2. Conditional endpoint entropy rate zero by actual ambient ray tracking

Fix λ. Let γ_ξ be the unit-speed ambient geodesic ray from o to ξ, and q_n(ξ)=γ_ξ(Ln) (L=L(λ)>0 deterministic). We first prove
    d_H(X_n,q_n(Ξ))/n →0 almost surely.                     (2.1)
Since ambient r_n=d_H(o,X_n) satisfies r_n/n→L and the stationary integrable step sizes l_n=d_H(X_n,X_{n+1}) satisfy l_n/n→0 (tail summation and Borel–Cantelli), the hyperbolic cosine-law angular estimate from continuity §4 gives angular step θ_n≤C exp[l_n/2−(r_n+r_{n+1})/2]≤C exp[−(L−ε)n] for all sufficiently large n, for any fixed ε>0 less than L. Summing gives visual angle between X_n direction and Ξ ≤ C_ε exp[−(L−ε)n]. Compare X_n to the point on γ_Ξ at radius r_n. For equal radial distances, cosine law gives
    cosh d_H(X_n,γ_Ξ(r_n))=1+2 sinh²(r_n) sin²(angle/2)
                           ≤1+C_ε exp(4ε n)
for large n using r_n≤(L+ε)n. Thus d_H(X_n,γ_Ξ(r_n))≤4ε n+O_ε(1) (since arcosh u≤log(2u)). The additional radial difference |r_n−Ln|=o(n). Let ε↓0 rationally to prove (2.1). This is actual ambient sublinear tracking, using no graph quasi-isometry.

We next need a quenched uniform count of vertices in all possible approximate ray neighborhoods, not just a pointwise count for deterministic ξ. For fixed ε>0 and C>L, cover ambient B(o,Cn) by a deterministic maximal 1-separated net, cardinal≤C' exp(C'n). Every ball B(z,ε n) with z in this B(o,Cn) is contained in B(z_i,ε n+1) for some net point. The Poisson count in each enlarged ball has mean≤C_λ exp((d−1)ε n), plus possibly the fixed Palm root. A Chernoff bound for threshold exp(d ε n) gives probability at most exp(−c_ε n exp(d ε n)) for all large n: ratio of threshold to mean grows as exp(ε n) and the standard tail P(N≥M)≤(e mean/M)^M is sufficient. Union bound over the exponential-size net is summable over n. Borel–Cantelli therefore establishes for almost every Palm environment, then also under degree bias,
    sup_{z∈B(o,Cn)} |E∩B(z,ε n)| ≤ exp(d ε n)              (2.2)
for all sufficiently large n. Including the extra root can be handled by threshold minus1 in the tail, with the same summability. Use a countable sequence of positive rational ε to ensure simultaneous bounds.

Paquette1707.00308 Prop4.1 applies because H^d is simply connected, nonpositively curved, nonamenable symmetric space and G is the actual embedded Delaunay graph of the homogeneous PPP. It proves an exponential tail on graph ball not contained in ambient B(o,t n) for t sufficiently large, and an exponential upper bound on graph-ball cardinality. Thus for almost every fixed E (ordinary Palm hence degree bias) the support S_n(E) of X_n lies in the graph ball B_G(o,n) and
    log |S_n(E)| ≤ C_E n                                    (2.3)
for all large n, with a finite environment-dependent constant. We only use the almost-sure bound and do not assume its constant integrable, nor uniform graph quasi-isometry.

For a good fixed E, define the ray-approximation set A_n(ξ)=S_n(E)∩B_H(q_n(ξ),ε n). By (2.2) its cardinality is ≤exp(d ε n) uniformly in ξ for large n. By (2.1), under quenched ordinary walk from o the probability p_bad(E)=P(X_n∉A_n(Ξ)|E)→0. Conditional on E,Ξ=ξ, use the elementary binary partition entropy bound: if p_bad(ξ) is the conditional failure probability, then
    H(X_n|E,Ξ=ξ)≤log2+(1−p_bad(ξ)) log max(1,|A_n(ξ)|)
                           +p_bad(ξ) log |S_n(E)|.
Average over ξ with μ_o^E. Writing C_n(E)=E_{ξ~μ_o}[H(X_n|E,Ξ=ξ)], we get for large n
    C_n(E)/n≤log2/n+d ε +p_bad(E) C_E.
Hence limsup≤d ε for every rational ε>0, so C_n(E)/n→0 almost surely.

We require annealed expectation C_n=E_{Q_λ} C_n(E), not only quenched conclusion. For each E,
    0≤C_n(E)≤H(X_n|E)
        ≤H(X_0,...,X_n|E)
        =E[Σ_{j=0}^{n−1} log D(X_j)|E].
The last equality uses the actual uniform-neighbor SRW and chain rule, root fixed. Jensen twice yields
    E_{Q_λ}[(C_n(E)/n)²]
      ≤ E_{Q_λ}[(n^-1 Σ_j log D(X_j))²]
      ≤ E_{Q_λ}[log² D(o)] <∞,
using stationary degrees and finite Palm degree moments from our high-density/continuity donors. Thus the normalized conditional entropies are uniformly integrable. Dominated-by-UI convergence gives
    C_n/n →0.                                               (2.4)
The same upper square bound holds for H(X_n|E)/n. No averaging of the possibly nonintegrable random C_E from (2.3) is used.

## 3. Exact conditional-tail triviality and geometric Poisson identification

We give the entropy criterion argument explicitly for the stationary conditioned Markov network, to avoid importing a group-specific theorem into quenched random graphs.

Under the actual conditioned forward pair law of §1, for fixed k≥1 and n≥k, define the nonnegative mutual information at fixed (E,ξ)
    I_{k,n}(E,ξ)=I^ξ_E((X_0,...,X_k); X_n).
By the Markov property of p^ξ, its algebraic identity is
    I_{k,n}(E,ξ)=H^ξ_E(X_n)−E^ξ_E[H^{ξ}_{E,X_k}(X_{n-k})],
where the second entropy is for the conditioned chain started at X_k on the same physical graph. Recenter by actual G_k; entropy unchanged by vertex bijection and ξ transported. Stationarity of the conditioned pair gives
    E_{ν_λ} I_{k,n}(E,ξ)=C_n−C_{n-k}.                    (3.1)
For fixed k, I_{k,n}(E,ξ) is nonincreasing in n by data processing along the conditioned Markov chain, and finite since the finite prefix has finitely many realizations on the locally finite graph. In particular k=1 gives nonnegative nonincreasing averaged increments C_n−C_{n-1}. Their limit is zero by Cesàro and (2.4), since C_0=0. For k general the difference C_n−C_{n-k} is a sum of k such increments and tends0. Monotone limits of nonnegative I and their vanishing expectations imply I_{k,n}(E,ξ)→0 for almost every pair, for each k, hence simultaneously all k by countability.

Fix such a conditioned environment and direction. For ANY tail event A∈∩_n σ(X_j:j≥n), and any prefix length k, conditional Markov property at n≥k gives the Markov fork prefix→X_n→A. Hence
    I^ξ_E(prefix_k;1_A)≤I_{k,n}(E,ξ)→0.
This proves independence of A from every finite prefix, hence from the full path sigma field (monotone class), of which A is itself a member. Its conditional probability is therefore0 or1. Crucially the conull set above depends only on the countably many k and the MI bounds, not on A; at each such fixed pair the deterministic consequence covers ALL tail events. Tail events defined only modulo null sets can use raw tail versions, or countably many versions for each n transferred to conditional laws. Thus the conditioned tail is trivial.

In a.e. original quenched E, the actual geometric endpoint ξ is a tail-measurable function of paths. For any tail event A, its conditional probability given ξ is 0 or1 for μ_o-a.e. ξ by the preceding simultaneous conditional triviality; thus A is measurable in ξ modulo ordinary quenched null sets. Conversely ξ itself is tail-measurable, so the tail sigma field is generated by Ξ modulo null sets. Since Ξ is invariant under dropping any finite initial path segment in physical coordinates, it also generates the invariant sigma field, i.e. the Poisson boundary. In particular every bounded harmonic function of the actual quenched graph is an integral over this geometric exit law. This is an all-dimensional identification; d=2 already follows from prior planar results. We count it as part of this companion geometry/entropy theorem, not an unrelated extra public-open KPI.

## 4. Exact boundary entropy formula and continuity

The Markov boundary information identity from the high-density donor is
    E I(X_n;Ξ|E) = n J(λ),
where J=E_{Q_λ}[(1/D_o)Σ_{v~o}D_KL(μ_v||μ_o)]; it also follows directly by telescoping the RN derivative product in (1.1) along a finite path with future mark and taking expectations by marked forward stationarity. One-step logarithms integrable since dμ_y/dμ_x between reciprocal degree bounds for adjacent x,y, and stationary log degrees integrable. Then the entropy chain rule gives
    H_n(λ) := E H(X_n|E) = n J(λ)+C_n.
By definition h=lim H_n/n (stationary subadditivity, or CLP L1 entropy limit) and (2.4), so
    h(λ)=J(λ).                                                (4.1)
This exact equality already follows before invoking Poisson identification.

For upper semicontinuity, each H_n(λ) is continuous. Under the a.s. stable rooted finite n-ball topology of the continuity donor §2, the conditional endpoint probability vector and entropy at fixed n are locally unchanged (up to the matched vertices) and finite. The degree-biased environment laws Q_λ weakly continuous. On any compact intensity interval I, the conditional entropy's second moment is bounded uniformly by
    E[H(X_n|E)²]≤n² sup_{λ∈I} E_{Q_λ} log²D(o)<∞
via exactly the Jensen/chain-rule estimate in §2; finite uniform Palm D² yields the stationary log² bound (D log² D≤C D² for integer D≥1). Hence uniform integrability and weak convergence imply H_n continuous. Since H_n subadditive under rooted stationarity, h=inf_{n≥1}H_n/n is upper semicontinuous.

For lower semicontinuity, define two probability laws on the Polish marked oriented-edge space (E,v,ξ):
    M^0_λ = Q_λ(dE) · [uniform v~o] · μ_o^E(dξ),
    M^1_λ = Q_λ(dE) · [uniform v~o] · μ_v^E(dξ).
Here M^0 uses backward mark (or an independent-from-edge μ_o sample); M^1 the future mark conditional on first step v. They share the same environment/edge marginal. The actual midpoint reversal
    T(E,v,ξ) = (g_v E, v, g_v ξ)
is involutive. By CLP Prop3 marked edge reversibility and covariance of physical exit laws (old o maps to v), T_*M^0_λ=M^1_λ. KL chain disintegration gives
    D_KL(M^1_λ || M^0_λ)=E_{Q_λ}[(1/D_o)Σ_{v~o} D_KL(μ_v||μ_o)]
                         =J(λ)=h(λ).                    (4.2)
All measures and directions live in the same canonical gauge across λ; no comparison of differently normalized CP charts.

The continuity donor §3 proves weak continuity of ν_λ=Q_λ μ_o. Sampling a uniform actual neighbor is stable at good configurations, so M^0_λ weak continuous. T is continuous in all coordinates (midpoint symmetry depends continuously on v, its action on locally finite configurations and ideal sphere is continuous), so M^1_λ weak continuous as well. Relative entropy is jointly lower semicontinuous for weak convergence of probability measures on Polish spaces, by variational formula
    D(P||Q)=sup_{f bounded continuous}[∫f dP−log∫exp(f)dQ].
Applying to (4.2), h is lower semicontinuous. The two semicontinuities yield continuity of h on λ>0.

## 5. Exact dimensionality corollary

Sakamoto Theorem6.17 explicitly treats this very Poisson–Delaunay walk for every d≥2, all homogeneous intensities (G-invariant measure m_X, whose positive scalar is intensity), with deterministic entropy and ambient speed and exact dimensional exit measure. Definition2.4 uses quasi-metric ρ(ξ,η)=exp(−(ξ|η)_o); in curvature −1 H^d this equals sin(half visual angle), i.e. a fixed multiple of spherical chord length. Thus its exact dimension is precisely the standard visual Hausdorff dimension h/L, not graph-speed ratio h/s. Our proof gives h continuous and the prior continuity theorem establishes L continuous with L>0 (Paquette/CLP). Therefore harmonic dimension λ↦h(λ)/L(λ) is continuous on all (0,∞), with exact dimensionality and prior dimension formula properly credited.

No monotonic dimension claim follows; singularity of harmonic measure at all λ is known separately and does not by itself imply strict dimension drop. No limiting high-density dimension, sharp entropy lower rate, or strict speed monotonicity is asserted.
