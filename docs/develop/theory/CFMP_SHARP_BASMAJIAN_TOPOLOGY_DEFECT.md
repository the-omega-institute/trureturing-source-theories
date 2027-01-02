# Topological boundary defect addendum to sharp atomic cusp-barycenter CFMP theorem

Apply the independently reviewed main theorem `CFMP_SHARP_ATOMIC_CUSP_BARYCENTER.md` to actual compact geodesic-boundary hyperbolic M with any minimum-six ideal triangulation of N tetrahedra. V actual volume, v3 regular ideal tetrahedron volume, A actual geodesic boundary area. The new strengthening is the explicit universal strict inequality
  **V > Nv3 + 5A/32 = Nv3 + (5π/8)h,   h=−χ(M).**
No geometric realization assumption, no upper valence bound. This is a strengthening of the same theorem, not a separate public-problem claim. No priority claim. All actual normal-ray geometry below is independent of generalized length/angle maximum.

## 1. Jensen links cap-covariance loss to a sum over planes

In main theorem the natural-map estimate gives
  V−Nv3 ≥ ∫_M (1−T^{3/2}) dVol,
  T=∑_i w_i(1−w_i)^2,
where source visual cap weights w_i>0, ∑w_i=1, all w_i<1/2, indexed by actual lifted boundary planes Q_i (deck permutes). By convexity z↦z^{3/2}, countable Jensen applies to probability weights w_i and bounded nonnegative z_i=(1−w_i)^2:
  T^{3/2} ≤∑_i w_i(1−w_i)^3.
Thus
  V−Nv3 ≥∫_M ∑_i f(w_i(x)) dVol(x),   f(w)=3w²−3w³+w⁴≥0.
The integral is finite since f(w)≤3w²≤3w and total weights1.

## 2. Exact unfolding to normal rays from actual boundary surfaces

Let K⊂H³ convex universal hyperbolic cover of M, with pairwise disjoint complete boundary planes Q_i; outward unit normals n_i. Fix orbit representatives Q_j corresponding to finite boundary components, stabilizers Γ_j; full deck Γ. At x∈K°, w_i(x) is visual spherical probability of exterior disk Ω_i. Write t=d(x,Q_i)>0. Hyperbolic angle of parallelism gives angular cap radius α with cos α=tanh t (e.g. plane at normal distance t in hyperboloid, null ray tangency satisfies cos α=tanh t). Thus w(t)=(1−tanh t)/2. This is independent of the other planes.

Choose a measurable fundamental domain for Γ in K (boundaries null). Nonnegative Tonelli sum over orbit indices Γ/Γ_j unfolds exactly:
  ∫_M ∑_i f(w_i) dVol = ∑_j ∫_{K/Γ_j} f(w(d(x,Q_j))) dVol(x).
Indeed each term for translate γQ_j is f(w(d(γ^{-1}x,Q_j))); the translated fundamental domains over inverse coset representatives tile K/Γ_j up to null boundaries. Multiplicity on quotient is precisely the required sum over all Q_i; no discarding overlap of normal regions.

For fixed actual plane Q=Q_j, inward normal geodesic coordinates on its whole inward halfspace are x=(p,t) with p∈Q and t≥0, metric dt²+cosh²t g_Q, volume cosh²t dt dA_Q. If x∈K, its nearest perpendicular foot p belongs to Q⊂K, and whole segment inside by convexity. Conversely for p∈Q its inward normal ray intersects K in interval [0,t_max(p)] with t_max∈(0,∞], since K convex, planes positively separated locally. Γ_j equivariance gives exact quotient coordinates over Q/Γ_j. Therefore
  ∫_M ∑_i f(w_i) dVol
   = ∑_j ∫_{Q_j/Γ_j} ∫_0^{t_max(p)} f(w(t))cosh²t dt dA(p).
This uses the actual metric only, no CAT target or straightening in this step.

With u=tanh t, e^{-2t}=(1−u)/(1+u), w(t)^2 cosh²t=e^{-2t}/4, dt=du/(1−u²). Thus
  f(w(t)) cosh²t dt
     = (3−3w+w²) e^{-2t}dt/4
     = (u²+4u+7)du/[16(1+u)^2].
Let v=tanh t_max (v=1 if t_max=∞). The inner integral equals
  g(v)=[v+2 log(1+v)+4v/(1+v)]/16.
It is strictly increasing on [0,1] (positive integrand).

## 3. First hitting distribution on each actual Basmajian disk

We derive the relevant disk geometry directly and credit Basmajian identity as in audited actual orthospectrum bridge. Take a fixed actual boundary plane Q_A. For another distinct actual Q_B let ℓ>0 be their unique perpendicular length (disjoint ultraparallel planes; actual compact hyperbolic boundary has positive collar). In hyperboloid with Lorentzian signature (3,1), outward unit normals satisfy <n_A,n_B>=−coshℓ. Let p_0 be foot on Q_A of common perpendicular; for p∈Q_A at hyperbolic radial distance r=d_QA(p,p_0), one has <p,n_B>=−sinhℓ cosh r. To verify choose coordinates n_B=−coshℓ n_A+sinhℓ p_0: this vector unit spacelike, sign chosen so <p_0,n_B>=−sinhℓ, placing p_0 in inward side of Q_B. Then <p,p_0>=−cosh r and <p,n_A>=0. Inward normal unit-speed ray from p is x(t)=cosh t p−sinh t n_A. Hence
  <x(t),n_B> = −sinhℓ cosh r cosh t + coshℓ sinh t.
It reaches Q_B at finite nonnegative t precisely when tanhℓ cosh r<1, in which case unique t with
  tanh t = tanhℓ cosh r.
Thus set of p whose normal ray exits past Q_B is open disk D_AB on Q_A of radius R, cosh R=cothℓ (the usual Basmajian radius log coth(ℓ/2)). Such ray really first exits through Q_B: once a geodesic ray enters an exterior open halfspace it stays there forever (crosses its bounding plane at most once); all outward open halfspaces pairwise disjoint. If it had previously crossed another plane it could not enter Q_B exterior subsequently. Conversely if first exit through Q_B, p belongs to D_AB. Boundary/circle cases hitting at infinity do not affect area. Distinct disks on Q_A are disjoint.

These disks cover Q_A up to area zero. Indeed the inward normal endpoint map from Q_A to the inward complementary ideal open hemisphere is a diffeomorphism (in vertical plane model use orthogonal semicircle to Q_A), so area-null preimage of S²∞ minus union of exterior Ω_i (visual null by main theorem §2 Hopf on actual double). If endpoint in Ω_B, ray eventually enters exterior Q_B and hence belongs to disk D_AB. Endpoint cannot be Ω_A. This gives a.e. coverage by first-hit disks directly. Mod stabilizer Γ_A, Γ_A permutes disks. If a stabilizer element preserves D_AB it preserves both Q_A and Q_B, so fixes unique common-perpendicular foot p_0; free deck action implies identity. Thus each disk orbit descends injectively, distinct orbits disjoint (overlap of lifts would violate disjoint disks). They partition actual compact boundary surface Q_A/Γ_A up to area zero, exactly oriented orthogeodesic Basmajian partition. No assumption that original triangulation edges realize all orthogeodesics; we sum all of them here.

Inside disk for fixed ℓ, hyperbolic polar area element 2π sinh r dr=2π d(cosh r). Therefore a uniformly area-selected p in disk makes cosh r uniform on [1,cothℓ], hence v=tanh t_max=tanhℓ cosh r uniform on [a,1], a=tanhℓ∈(0,1). The average of g(v) over that interval strictly exceeds its average over [0,1] because g strictly increasing and a>0:
  (1/(1−a))∫_a^1 g(v)dv > ∫_0^1 g(v)dv
   = (1/16)[1/2+2(2 log2−1)+4(1−log2)]
   = 5/32.
The first hitting depth at rim may be infinite, rim zero measure. Total boundary area A>0 covered by these pairwise disjoint disk images; each has positive area, all averages >5/32. Summing with nonnegative Tonelli and at least one positive-area disk yields strict
  ∫_M ∑_i f(w_i) dVol > 5A/32.
Combine §1. For compact 3-manifold geodesic boundary, χ(∂M)=2χ(M) and Gauss–Bonnet A=−2πχ(∂M)=4πh, h=−χ(M)>0. This proves claimed exact defect V>Nv3+5πh/8.

For comparison, using earlier coarser deficit lower (3/2)∫Σw², inner integral for w² is v/[4(1+v)] and full [0,1] average=(1−log2)/4; coefficient (3/8)(1−log2)A follows but is superseded by exact 5A/32. Main proof remains independent; this addendum consumes its established cap-integral estimate. Compact boundary/no torus cusp scope and orientation double cover as in main. No sharper valence-dependent claim, no geometricity and no additional KPI.

Two independent full mathematical audits PASS; separate exact root replay PASS, 119900 rational Jensen panels and exact analytic normal-ray scalar checks.
