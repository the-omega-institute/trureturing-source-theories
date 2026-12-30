# Global separation from the complete complex-triple boundary: classification and uniform local rigidity

We strengthen the previous symmetry-free local exclusion near complete complex MU quartets. Any actual quaternionic MUB4 in H³ containing three bases sharing a complex intrinsic structure is a classified 2×2 tilt of a complete complex qutrit MUB4. We prove no sequence of all-independent actual quaternionic MU quartets can accumulate at ANY such quartet, including the maximally mixed tilt (where the first-component phase triangle is degenerate). Thus in compact normalized ray-family space, an all-independent quaternionic quartet, if it exists, is uniformly separated from the entire complex-triple locus. This is not an unrestricted MUB6 or global quaternionic quartet exclusion.

## 1. Exact complex-triple classification and common-tilt canonical family

Normalize the three complex MU bases as I,Diag(a^0)F,Diag(c^0)F, with a^0=(1,ω,ω), c^0=conj(a^0), remaining complex fourth F. This is standard exact qutrit Hadamard dephasing and cyclic unit-ratio classification (given self-contained at end of preceding local proof). A quaternion unit ray x=u+vJ in the remaining fourth actual basis has associated complex density uu*+vv*, trace1, rank≤2. Its complex projective overlaps with each of the three complex bases are the quaternionic squared overlaps: |<z,x>|²=|<z,u>|²+|<z,v>|² for complex z. Thus that density minus I/3 is orthogonal to all three centered complex Cartans. Since the complete four complex MUB centered Cartans are pairwise orthogonal dimension2 and exhaust Herm0(C³) dimension8, the remaining density is diagonal in F coordinates. Its rank≤2 means the actual quaternion vector has support on at most two F coordinate rows (diagonal value is |u_l|²+|v_l|²). Conversely any unit quaternion ray with that density diagonal in F is MU to the other three.

For the three actual quaternionic orthogonal columns of the fourth basis in F coordinates, two support sets cannot intersect in exactly one index, since their inner product would then be one nonzero product in a division ring. Therefore non-singleton supports either are disjoint or coincide; in dimension3 any two size2 sets intersect, so only one size2 support possible. A non-singleton column needs a second in same 2-plane (unitarity, full row rank), and third column singleton complement; otherwise all singleton. Permute F ray coordinates by actual complex diagonal character in I anchor (preserves each of the other chirp bases raywise sets up to column shifts) to make singleton index0. The nontrivial 2×2 block after column quaternion phases has first column (s,t J z) with s,t>0,s²+t²=1, z complex unit: make first entry positive real, and offdiagonal complex density zero forces other entry pure transverse. Its orthogonal second column can be taken (t J z,s), and exchanging columns makes s≥t (or equivalent phase gauge to restore form). A common complex scalar conjugation (fixes all complex basis rays) rotates J z to J. The block is now [[s,tJ],[tJ,s]], quaternion unitary. It is exactly the ray basis S F with S=s+tJ in original I coordinates: F* S F=sI+t P J, P reversal of Fourier labels (fixes index0 and swaps1,2); the singleton's extra factor s+tJ is its right ray phase. Thus every nontrivial complex-triple quartet is equivalent to I,F,S' Diag(a^0)F,S' Diag(c^0)F after the common left unitary S^-1 and relabeling F/S F, where S'=S^-1 (change sign of t by constant conjugation if desired). This is the exact common-tilt family s≥t≥0. All completely complex families t=0 were handled by the preceding full local theorem.

For t>0 choose anchor A=F (the noncomplex member relative to original complex triple) as in prior change-anchor computation; keep original I as reference F* (column reversal gives F). In this chart the common-tilt family becomes exact singleton transverse support, with equal masses ε²=3s²t²∈(0,3/4]. To verify directly, B actual matrix H=s H0+t H1 J where H0=F*diag(a^0)F,H1=F*diag(c^0)F*. Its rows1,2 can have intrinsic axes i: each column's two normalized entries H_1j,H_2j have equal values of conjugate(H_1j)iH_1j and conjugate(H_2j)iH_2j because |H0|²=|H1|²=1/3 and conjugate(H0_1j)H1_1j=conjugate(H0_2j)H1_2j (literal matrices checked in replay). The remaining row0 axis is determined by row0 and row1 in e.g. column0; if normalized quaternion entries q0,q1, axis is (q0 conjugate(q1)) i conjugate(q0 conjugate(q1)). In B their complex components are q0=(s i,−t i), q1=(s k,t bar k) with k=exp(−iπ/6), so q0 conjugate(q1) has transverse coefficient −sqrt3 s t i. Similarly C conjugate chirp has same transverse norm (literal checked). For pair uniqueness, these actual axes indeed extend across all columns: direct quaternion products verify row0 transformed axes identical for columns0,1,2 (companion replay); thus rows1,2 axial and row0 mass ε². Choose intrinsic sign and Fourier gauge continuously from small t; at t<1/sqrt2 first α,γ components repeated rows have opposite chirp phases near ω and barω, and do not cross until maximal endpoint. The singleton phases remain nonzero α0,γ0≥1/2, and their phases can be positively normalized. Thus in this actual chart, the complex-triple family has
 d0=ε>0,b0=ε L0, b1=b2=d1=d2=0,
 α0=γ0=σ=sqrt(1−ε²), α1=α2=A, γ1=γ2=bar A,
 cos θ=−1/(2σ), A=e^{iθ}, L0=−bar A².
Indeed relative first autocorr gives phase L0 by real extremal equality (same calculation in section3 below), and choose phases d0 real by constant conjugation. At t=maximal, ε²=3/4 and A=−1. This exact singleton normal form covers every noncomplex complex-triple quartet up to gauge/labels; no restriction to a small tilt.

## 2. Approaching an arbitrary singleton limit: exact analytic odd phase variables only

Suppose an all-independent actual quartet sequence approaches this singleton with ε→ε_*∈(0,sqrt3/2]. Put d0=ε real,b0=ε L, z=b1/b0,T=d1/d0. Own transverse autocorrelations give b2/b0=w(z),d2/d0=w(T) exactly, w(z)=(-bar z+z²)/(1-|z|²). Let δ=max(|z|,|T|)→0. If δ=0 actual repeated rows forbidden, so δ>0. The limit L→L0=-bar A², A as above. Write z=δ Z,T=δ T0 with max(|Z|,|T0|)=1. Take subsequences as needed.

Let a=α0=sqrt(1−ε²|L|²), c=γ0=sqrt(1−ε²), normalized positive by overall right complex phases. We DO NOT solve both real and imaginary first-component equations for phases near maximal tilt, where the real equation degenerates. Instead let A_t,C_s be unit common mean phases of α1,α2 and γ1,γ2 respectively, and solve only their odd phase differences from own imaginary autocorrelations. At a singleton with repeated α1=α2=A, the derivative of Im corr(α) under odd phase ψ (α1=A e^{iψ}, α2=A e^{-iψ}) is 2−2a Re A=3, uniformly nonzero even at A=-1,a=1/2. Likewise for γ. Thus these odd phases are analytic functions of their magnitudes, positive a,c and mean phases, by implicit-function theorem. They vanish when repeated magnitudes equal, by swap symmetry. Because |w(z)|²−|z|²=O(δ³) with uniform derivative bounds in normalized z variables on bounded sets (exact analytic formula), both odd phase differences are O(δ³) uniformly, including their first derivatives with respect to normalized odd coordinates. This holds while MEAN PHASES remain independent symmetric parameters; own real equations are imposed on actual solutions only.

Let m_t=sqrt(1−ε²|L|² δ²|Z|²), m_s=sqrt(1−ε²δ²|T0|²). Thus α1,α2=m_t A_t+O(δ³), γ1,γ2=m_s C_s+O(δ³), and own REAL autocorrelation of actual solutions gives
 Re(a A_t)=−m_t/2+O(δ³), Re(c C_s)=−m_s/2+O(δ³).
Set signed r_t=Im(a A_t),r_s=Im(c C_s), H=bar A_t C_s. Their squares satisfy
 r_t²=3/4−ε²|L|²+ε²|L|²δ²|Z|²/4+O(δ³),
 r_s²=3/4−ε²+ε²δ²|T0|²/4+O(δ³).
These are all real actual variables even when ρ=0.

## 3. Uniform scaled first relative equation

Relative first complex row is R0=ac+ε² L,
 R1=m_t m_s H+ε² δ² L Z bar T0+O(δ³),
 R2=m_t m_s H+ε² δ² L bar Z T0+O(δ³).
Let m=m_t m_s→1. Since L/H→−1, and Re(R0 bar H)→−1/2 at singleton, its cyclic autocorrelation expands exactly to order δ² as
 corr(R)=m²+2m Re(R0 bar H)−ε²δ²[Re(Z bar T0)+3i Im(Z bar T0)]+o(δ²).
To see cross coefficient, write f1=−Z bar T0,f2=−bar Z T0 in units H, baseline r0=R0 bar H, Re r0=-1/2. Linear correction r0 bar f1+f1+bar f2+bar r0 f2 has real −Re zq and imaginary −3 Im zq for zq=Zbar T0; independent Im r0. All other differences O(δ³). This imaginary expansion is uniform in normalized odd coordinates with first derivatives at fixed symmetric parameters, since analytic odd phase corrections and magnitude differences are O(δ³).

The real part at actual zeros, divided by m, has
 Re(R0 bar H)=m/4+r_t r_s+ε² Re(L bar H)+O(δ³)
because real products of the two first-component singleton factors are m/4+O(δ³). Substitute 2r_t r_s=(r_t+r_s)²−r_t²−r_s² and the preceding squared identities. Since m=1−ε²δ²(|Z|²+|T0|²)/2+o(δ²), |L|→1, the exact limiting identity is
 ε²|L+H|²+(r_t+r_s)²=ε² δ²[|Z|²+|T0|²+Re(Z bar T0)]+o(δ²),
and imaginary gives Im(Z bar T0)→0. Both left terms nonnegative, hence bounded normalized
 η=(L+H)/δ, M=(r_t+r_s)/(εδ).
This control does not assume δ relative to distance from maximal tilt. Take subsequence of bounded values. Write h=η bar H=x+i y and ρ=Im(σ A)≥0 at limit. Difference of preceding squares yields
 (r_t−r_s) ε M = 2ε² x+o(1)
using |L|²−1=−2δ Re(η bar H)+O(δ²). Since r_t−r_s→2ρ, x=(ρ/ε_*)M. Also ρ²+ε_*²=3/4. Thus with U= sqrt3 M/(2ε_*), the mass limit is
 U²+y²=|Z|²+|T0|²+Re(Z bar T0).
This includes maximal endpoint ρ=0, where x=0, with no division by ρ.

## 4. Uniform scaled second relative equation and odd Jacobian

Normalize actual relative transverse component by common unit A_t and factor ε (does not change zero autocorr). Its zeroth row is
 E0=(a−cL)A_t=(a A_t+c C_s)−c δ A_t η=−1+δ D0+O(δ²),
 D0=i ε M−c A_t η,
using Re(a A_t+c C_s)=−(m_t+m_s)/2+O(δ³)=−1+O(δ²).
The other rows are, uniformly with first derivatives at fixed symmetric params,
 E1=δ(T0+Z)−δ² h Z+O(δ³),
 E2=−δ(bar T0+bar Z)+δ²(T0²+Z²+h bar Z)+O(δ³).
Here h=η bar H; the formulas follow from exact ̅α_i d_i−b_i ̅γ_i and own w Taylor. The autocorrelation leading linear terms cancel. At δ² the limiting coefficient is
 2i(k_T bar T0+k_Z bar Z)−2(T0²+T0 Z+Z²),
where k_T=Im D0,k_Z=Im D0−Im h. At limit c A_t η=σ A(η)=σ bar A h=(-1/2−iρ)h. Thus Im D0=ε_* M+y/2+ρ x=(3/(4ε_*)) M+y/2= sqrt3 U/2+y/2. So
 k_T=sqrt3 U/2+y/2, k_Z=sqrt3 U/2−y/2.
This holds at ALL finite ε_*∈(0,sqrt3/2], including maximal.

Since max(|Z|,|T0|)=1 and Im(Z bar T0)=0, their nonzero values are real-collinear. The above equation (zero actual limit) then forces cube of their common phase purely imaginary, as its left imaginary coefficient is real times conjugate common phase and quadratic term has nonzero real factor a²+ab+b². By allowed common row-character gauge (keeps singleton and means, multiplies first small ratio by a cubic root), normalize Z=i A0,T0=i B0 with real A0,B0 not both0. Set S=A0²+A0 B0+B0²>0. Then U²+y²=S and
 (sqrt3/2)(A0+B0)U+(B0−A0)y/2=−S.
The coefficient vector has squared norm S, hence equality in real Cauchy Schwarz forces U=−sqrt3(A0+B0)/2,y=(A0−B0)/2. Consequently k_T=−A0/2−B0,k_Z=−A0−B0/2.

For actual nearby variables use the exact involution coordinates s(z)=Im(z+w(z))/2,o(z)=Re(z−w(z))/2 (local analytic diffeomorphism; row swap fixes s, negates o). Normalize both by δ; for T same. At limit s/δ are A0,B0 and odd o/δ→0. Hold actual symmetric parameters ε,L,A_t,C_s and normalized symmetric coordinates fixed, varying only normalized odd coordinates in a small ball around zero. Own imaginary phase solutions follow analytically as above; own real equations need NOT hold on intermediate points. Both relative imaginary equations still vanish at odd0 exactly by swap conjugation. Their derivatives after scaling first by ε²δ² and second normalized by ε²δ² converge uniformly on a shrinking segment from zero odd variables to the actual odd values, by the displayed uniform C1 expansions (the coefficients h,D0 depend only on fixed symmetric params). For first relative the limiting odd function is nonzero fixed multiple of Im(T0 bar Z); second is Im(2i(k_T barT0+k_Z barZ)−2(T0²+T0Z+Z²)). Their derivative in Re Z,Re T0 at iA0,iB0 has first row (B0,−A0) up to nonzero scalar and second row
 2(k_Z−B0−2A0,k_T−2B0−A0)=−3(2A0+B0,A0+2B0).
Determinant is −6(A0²+A0 B0+B0²) up to nonzero scalar. Therefore uniform convergence gives invertible averaged derivative along this segment for all sufficiently late sequence elements. By fundamental theorem of calculus, exact zero at both ends forces odd variables zero. This proves z=w(z),T=w(T) **exactly**, contradiction to all-independent repeated profile. No singular real-phase IFT at maximal tilt, no assumption about scale ratios; the argument uses only nonzero derivative of own imaginary phase and 2×2 odd derivative.

Thus no all-independent quartet approaches any nontrivial singleton limit of section1. Combined with earlier complete complex-neighborhood proof at t=0, this gives uniform positive separation from the entire complex-triple locus in compact normalized ray-family space (take compactness of that locus and normalized quaternionic unitary basis families; otherwise a convergent subsequence would violate one of local exclusions). It is a necessary global separation for any hypothetical all-independent quaternionic quartet and does not assert its existence or absence elsewhere.

## Structural consequence and actual suppliers

By compactness of normalized quaternionic unitary ray families and local continuity of the intrinsic complex axes, any hypothetical all-independent quartet must have a uniform positive separation from the complex-triple locus for every choice of three bases. This is a qualitative separation (no numerical lower bound is claimed). The intrinsic-axis and repeated-profile dependence facts are used from Robert R. MacGregor, *At most four mutually unbiased bases in quaternionic dimension three*, [v2](https://hexagonmath.org/pdf/2612.01010v2), and the actual [anchor-invariant triple discriminant](MUB_ANCHOR_INVARIANT_TRIPLE_DISCRIMINANT.md). The two preceding local proofs are [nondegenerate tangent rigidity](MUB_COMPLEX_LOCAL_NONDEGENERATE_TANGENT_RIGIDITY.md) and [degenerate closure](MUB_COMPLEX_LOCAL_DEGENERATE_RIGIDITY_CLOSURE.md). No unrestricted dimension-six claim.
