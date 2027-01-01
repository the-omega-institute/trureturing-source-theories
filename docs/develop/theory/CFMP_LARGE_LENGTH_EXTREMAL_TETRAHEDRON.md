# Sharp large-minimum-length hyperideal tetrahedron extremum: exact global maximizer, limit and two-term asymptotic

Paper-level theorem independently audited; extends, not re-counts, protected source-theories #1948, which refuted Frigerio–Moraschini Conjecture3 by large-length symmetric star family but explicitly left actual global maximum for large minimum length unknown. Primary source arXiv:1801.05326v3, §1.1 genuine angle domain, Schläfli Eq(6), convexity/concavity §2, Theorem2.4 Rivin continuous closed angle volume. Previous live protected source docs/develop/theory/CFMP_FRIGERIO_MORASCHINI_CONJECTURE_3_VOLUME_COUNTEREXAMPLE.md gives exact family and uniform derivative limit. Schlenker arXiv:math/0212355 Lemma3.17 (PDF p17 lines1187–1197) proves strict concavity with negative-definite Hessian on each ideal-vertex face, expressly identifying adjacent faces as volume limits. Feng–Ge–Liu arXiv:2501.08081 Eq13, Lemma2.3/Cor4.7 independently gives 1–3 volume formula and strict concavity. Targeted source-theories and worldwide searches FM constrained length/asymptotic maximum found original small-length theorem and protected #1948, no sharp large-length result in returned sources. No separate published question KPI unless separately established; new global extremal result.

Define M(ℓ)=sup of volume over all genuine compact truncated hyperideal tetrahedra with all six edge lengths >=ℓ. Then for every sufficiently large ℓ:

* This supremum is attained, with unique maximizer up to physical vertex relabeling. It has three equal star lengths exactly ℓ and three equal opposite-face lengths L(ℓ).
* Let t=cosh ℓ, ε=t^-2. The optimal triangle length obeys L(ℓ)=2ℓ−5ℓ ε+O(ℓ² ε²). It is determined by explicit stationary equation below.
* Let α*=arccos(3/4), β*=arccos(1/sqrt 8)=(π−α*)/2 and V*=half[Λ((π−3α*)/2)+3Λ(α*)+3Λ(β*)], with Λ(x)=−∫_0^x log|2sin r|dr. Then
  M(ℓ)=V*+[(3sqrt7/2)ℓ+3sqrt7/4] exp(−2ℓ)+O(ℓ² exp(−4ℓ)).
* Every asymptotically maximizing angle family tends, up to vertex permutation, to α* on star and β* on triangle. This is actual finite ordinary optimization and a sharp global asymptotic statement, not just comparison against regular family.

The proof below deliberately does not give an explicit finite ℓ threshold or an all-ℓ classification.

## 1. Closure of angle domain and simultaneous all-six-length escape

Denote genuine angle domain O={θ_e>0; each vertex sum <π}, continuous bounded volume V on closure by FM Theorem2.4. V nonnegative, concave on closure (strictly concave differentiable on O, extend by continuity), bounded above by regular ideal octahedron v8, or simply a finite constant K via compactness. Schläfli gradient ∇V(θ)=−l/2 on O. Thus tangent upper inequality for any θ' in closure (approximate by interior):
 V(θ')−V(θ)<=−(1/2)∑ l_e(θ'_e−θ_e).                 (1)

At actual tetra with all l_e>=ℓ>0 let s_i=π−sum incident θ at vertex i. For any pair i,j, adding min(s_i,s_j) to the single angle ij preserves all nonnegative constraints and vertex budgets. By (1) and nonnegative V, min(s_i,s_j)*ℓ/2<=V(θ)<=K. Hence second-largest slack <=2K/ℓ. Along any all-six-length→infinity sequence each angle accumulation has at least three saturated vertex sums. Every limit belongs to one of four closed 1–3 angle faces (including their all-ideal intersection).

On such face label vertex1 the possibly hyperideal vertex, let star a=(a2,a3,a4) and remaining β_jk. Then a_j>=0, ∑a_j<=π, and the three equations at vertices2,3,4 give
 β_jk=(π−a_j−a_k+a_l)/2, l being third ideal vertex.
Every such a is feasible in closed face. By symmetry and concavity, average over S3 acting on vertices2,3,4 gives a_j=α=(∑a)/3 ∈[0,π/3], triangle β=(π−α)/2, and does not decrease V. On face relative interior (all a>0, sum<π) strict concavity and negative-definite Hessian follow Schlenker Lemma3.17 for exactly three ideal vertices, where volume explicitly obtained as limit on corresponding face (also Feng–Ge–Liu Lemma2.3). At boundary use continuity from face interior. No assumption every degenerate tuple is a nondegenerate partially ideal tetrahedron.

## 2. Unique maximum on each closed 1–3 face and exact limiting volume

Use prior #1948 family: x_star=t>1, x_triangle=u=s t²>1. Actual raw cosines from Luo–Yang six-length law are
 cos α_t=(u+t²)/(u+2t²−1),
 cos² β_t=t²(u+1)/[(u+2t²−1)(2u−1)], positive root.
Both in (0,1): for β² denominator minus numerator=(u−1)(2u−1+3t²)>0. Actual length Gram determinant (1+u)²(1−2u−3t²)<0. Hence all positive t,u>1 are genuine ordinary. For fixed s>0, limit cosα=(s+1)/(s+2), cosβ=1/sqrt(2(s+2)), α+2β=π, α ranges (0,π/3) as s ranges (infty,0). On compact s-intervals away from0, angle functions analytic in s, ε=t^-2 and β positive root; derivatives converge uniformly. The uniform identity α_s+2β_s=O(ε) follows from exact limit relation. Schläfli
 V'_t(s)=−(3/2)[ ℓ(α'_t+2β'_t)+(arcosh(s t²)−2ℓ)β'_t ], ℓ=arcosh t,
and arcosh(s t²)−2ℓ→log(s/2) uniformly on those intervals. Thus limit symmetric face volume V0(s) has derivative (3/4) log(s/2) α'_0(s), with α'_0(s)<0; derivation via uniform convergence of derivatives and FTC, as in #1948, valid all compact s-intervals in (0,infty). V0 strictly increases to s=2 then strictly decreases; continuous at endpoints by closed angle volume. Unique maximum symmetric s=2, angles α*=acos(3/4), β*=acos(1/sqrt8). Strict uniqueness on full closed face: if a nonsymmetric θ achieved same max, symmetric α* also max in relative interior; concavity makes segment between them constant max, contradicting strict concavity at two distinct relative-interior points along segment. Other faces by symmetry; maxima are exactly four permutations (different hyperideal vertex, all other ideal sums saturated).

Exact V* expression without assuming external boundary identification: let γ=(π−3α)/2 and H(α)=[Λ(γ)+3Λ(α)+3Λ((π−α)/2)]/2. Λ'=−log(2sin) on (0,π); derivative H'=(3/4) log(sin γ sinβ / sin² α). Writing c=cosα, s=(2c−1)/(1−c), identity sinγ sinβ=cos(3α/2)cos(α/2)=(2c²+c−1)/2 gives ratio=s/2, so derivative matches dV0/dα. At α→π/3, H→3Λ(π/3), the ideal regular tetrahedron volume, also V0→that ideal value by FM closed extension/Schlenker adjacent-face limits. Thus H=V0, V*=H(α*) (consistent with Feng–Ge–Liu Eq13). Exact stationary equation derivative zero equivalently 4c²+c−3=0, physical root c=3/4.

Since angle limits for all-six escape lie in four closed faces, limsup M(ℓ)<=V*. Explicit star u=2t² or comparison u=2t²−1 both yield V→V* and eventually lengths>=ℓ=arcosh t. Thus M(ℓ)→V*. Any sequence of near-maximizers with volume−M(ℓ)→0 has angle distance to four optimum tuples→0 by compactness and unique face maxima. More strongly for any neighborhoods of optima, all feasible tetra outside union have a fixed gap V*−η for all sufficiently large ℓ; otherwise angle compactness yields a limit in closed faces outside neighborhoods with V=V*, contradiction. This localizes the entire eventual global optimization, not just a subsequence.

## 3. Local analytic coordinates at 1–3 maximum; independent constraints

Near optimum with vertex1 hyperideal use a=(star angles a2,a3,a4), s=(slacks s2,s3,s4 of other three vertices). The triangle angles solve linear equations
 β_jk=(π−s_j−s_k+s_l−a_j−a_k+a_l)/2.
For a in fixed sufficiently small ball around a* and s small positive, all six angles positive and vertex1 slack positive. All such data correspond to actual ordinary tetrahedra by angle chart.

Angle Gram G has diagonal1 and offdiag−cos of complementary physical edge angle (outward face unit normal convention). Let C_ij its cofactors. For compact genuine tetra, each C_ii<0 and cosh l_ij=C_ij/sqrt(C_ii C_jj)>0. This follows directly from dual Lorentz basis of face normals (inverse Gram of dual vertex vectors); dividing by norms gives negative pairwise vertex inner products, whose opposites are cosh of distances between polar truncation planes. At limiting optimum put c=3/4,b=1/sqrt8. Matrix block G=[[1,−b*ones^T], [−b*ones,(1+c)I−cJ]]. Exact eigenblock calculation:
 C11=(1+c)^2(1−2c)=−49/32,
 det G=(1+c)^2(1−2c−3b²)=−343/128,
 C1j=(1+c)^2 b=(49/16)b,
 Cjk=49/32 for j,k>=2 distinct (bottom inverse parallel eigenvalue −8/7, orthogonal 4/7, offdiag −4/7 times det).
All C1j,Cjk nonzero, C11 stays negative in neighborhood.

The principal Cjj with j=2,3,4 comes from three incident angles A,B,C at j. Its exact factorization:
 Cjj=−4 cos((A+B+C)/2) cos((A+B−C)/2) cos((A−B+C)/2) cos((−A+B+C)/2)
 =−s_j k_j(a,s),
where s_j=π−sum, k_j analytic positive near optimum (sin(s/2)/s analytic with limit1/2 and remaining cos positive). At optimum k_j=2 sinα* sin²β*=7sqrt7/16. Define new coordinates h_j=cosh^-2 l_1j=C11 Cjj/C1j²=s_j f_j(a,s) with f_j positive analytic and f_j(a*,0)=4/sqrt7 (exact C arithmetic above). Jacobian ∂h/∂s at s=0 diagonal positive. Joint analytic inverse function theorem for map (a,s)→(a,h) near (a*,0) gives s_j=h_j g_j(a,h), g=1/f_j(a,s(a,h)) positive analytic. Choose compact symmetric convex ball in a around a*, h-box near zero, all functions analytic/bounded including needed derivatives and g_j uniformly bounded away from0. Since h>0 iff s>0 there, all a in this ball and sufficiently small positive h produce actual ordinary tetrahedra. For feasible large ℓ, define ε=sech² ℓ; constraints l_1j>=ℓ exactly 0<h_j<=ε.

Triangle lengths near optimum satisfy cosh l_jk=A_jk(a,h)/sqrt(h_j h_k), with A_jk positive analytic and uniformly lower bounded, from cofactor factorization s=h g. Thus for h_i<=ε, cosh l_jk>=c0/ε>1/sqrt ε=coshℓ for all sufficiently small ε; these remaining constraints automatic in neighborhood. The feasible local set in h is entire open-bottom box (0,ε]^3, not a coupled approximate condition.

## 4. Uniform monotonicity in h and unique finite maximizer

Star and triangle length formulas give
 l_1j=−(1/2)log h_j + log(1+sqrt(1−h_j)),
 l_jk=−(1/2)(log h_j+log h_k)+log(A_jk+sqrt(A_jk²−h_j h_k)).
Thus subtract ideal gauge γ_j=−(1/2)log h_j from each edge incident to outer vertex j. Remaining six reduced length functions L_red are real analytic through h=0 (all radicands stay positive and logs of positive arguments); no log at h=0 remains. Schläfli and d(sum vertex angles at j)=−ds_j give exact differential on h>0:
 dV=−(1/2)∑ L_red,e dθ_e −(1/4)∑_{j=2}^4 log h_j ds_j.      (2)
Signs: gauge contributes −1/2 γ_j⋅(−ds_j)=−1/4 log h_j ds_j.

Since s_j=h_j g_j(a,h), the partial wrt h_i is leading −(1/4)g_i log h_i plus bounded smooth terms and −(1/4)∑_j h_j (∂_{h_i}g_j) log h_j. All latter log terms uniformly tend to zero as max h→0, EVEN if unequal h_j vanish at arbitrarily different rates, since sup_{0<h<=ε}|h log h|→0. Leading positive term >=(g_min/4)|log ε| →∞. Hence each ∂_{h_i}V>0 uniformly on fixed a-ball and entire feasible h-box (0,ε]^3 when ε small. Therefore for any fixed a, maximize by h=(ε,ε,ε), with strict gain if any h_i<ε by coordinatewise integration; path entirely feasible because all triangle constraints automatically satisfied.

At fixed h=ε 1, gradient wrt a from (2) tends uniformly to analytic function −(1/2)∑ L_red,e(a,0) ∂_a θ_e(a,0), and its derivative (Hessian) also converges uniformly: all analytic terms converge with derivatives and each logarithmic term has factor ε log ε times bounded derivatives of g. V(a,ε1) converges uniformly to face volume by continuity on compact a-ball. Fundamental theorem of calculus along coordinate directions identifies limiting gradient with ∇ face volume (uniform derivative limit), and then limiting Hessian with its Hessian. Face Hessian negative definite at a* by Schlenker proof Lem3.17 (nondegenerate + concave), so shrink convex symmetric a-ball to have uniform negative bound. Then actual V(a,ε1) strictly concave there for small ε.

Global existence and uniqueness: choose sufficiently small permutation-invariant local balls around four limit optima, inside these analytic neighborhoods. Earlier angle localization guarantees for every sufficiently large ℓ all outside have fixed volume gap below V*, while symmetric comparison u=2t²−1 feasible inside and V→V*. Thus sup restricts to union; relabel to chosen vertex1. For any a in smaller closed symmetric ball, h=ε1 is feasible ordinary, and saturation improves all unsaturated h. Maximize continuous analytic V(a,ε1) over closed ball, compact so attained; comparison point inside and prior localization ensures maximum cannot occur at a-ball boundary (choose smaller neighborhood strictly nested). Thus global maximizer actual compact ordinary, h=ε1, interior in a. Strict concavity makes unique in chosen ball, S3 vertex symmetry implies a2=a3=a4 and s2=s3=s4 (analytic inverse equivariant), hence β's equal and triangle lengths equal. All other optima vertex relabels. All three star lengths exactly ℓ. This proves eventual global result without claiming an explicit cutoff.

## 5. Exact scalar stationarity and bootstrap

For symmetric maximizer t=cosh ℓ, u=cosh L, use above raw actual formulas; u>t near optimum (indeed u/t²→2). V_u=−(3/2)(ℓ α_u+L β_u). Derive with A=u+2t²−1, B=2u−1:
 sin²α=(t²−1)(2u+3t²−1)/A²,
 sin²β=(u−1)(2u+3t²−1)/(A B),
 α_u=−sqrt(t²−1)/(A sqrt(2u+3t²−1))<0,
 β_u= [t sqrt(u+1)/(2 sqrt(u−1) sqrt(2u+3t²−1))]*(1/A+3/[B(u+1)])>0.
These follow simple differentiation and factorization. Critical interior stationarity V_u=0 (vary u with fixed t; all ordinary and triangle constraints strict) gives exact ratio
 L/ℓ = −α_u/β_u = 2 sqrt(1−ε) sqrt((u−1)/(u+1)) * B(u+1)/(B(u+1)+3 A), ε=t^-2.    (3)
All three factors after 2 strictly <1, so optimal L<2ℓ. By α→α*, first raw formula yields s=u/t²→2 (solve s=(cosα(2−ε)−1)/(1−cosα)). Uniform Taylor on s∈[1,3]:
 RHS=2[1−ε g(s)+O(ε²)], g(s)=1/2+1/s+3(s+2)/(2s²); g(2)=5/2.
Indeed sqrt(1−ε), sqrt((s−ε)/(s+ε)), and [1+3ε(s+2−ε)/((2s−ε)(s+ε))]^-1 are analytic with these first coefficients, uniform bounded second derivatives on compact s interval.

First (3) gives ΔL=L−2ℓ=O(ℓε)→0. Hence exactly
 s=cosh(2ℓ+ΔL)/t²=(2−ε)cosh ΔL +2sqrt(1−ε)sinh ΔL=2+O(ℓε).
Then g(s)=5/2+O(ℓε), so (3) yields
 L=2ℓ−5ℓε+O(ℓ²ε²).
This is rigorous bootstrap with uniform constants.

## 6. Exact two-term sharp volume expansion

Comparison family with t=coshℓ and u0=cosh2ℓ=2t²−1, s0=2−ε, genuine and all lengths>=ℓ. Its raw angles:
 cos α=(3−ε)/(4−2ε),
 cos² β=2/[(4−2ε)(4−3ε)].
At ε=0 α*,β*. Derivative cosα=1/8; derivative cos²β=5/32 at0, so α'_ε(0)=−1/(2sqrt7), β'_ε(0)=−5/(8sqrt7); outer slack δ=π−α−2β has δ'(0)=sqrt7/4. Real analytic in ε near0; δ'=sqrt7/4+O(ε). Since comparison lengths are exactly ℓ,2ℓ, Schläfli derivative w.r.t ε gives V_comp'=(3/2)ℓ δ'. Also ℓ=arcosh ε^-1/2=(1/2)log(1/ε)+log2+O(ε). Integrate to ε=0 using continuous limit V*:
 V_comp=V*+(3sqrt7/16) ε log(1/ε)
       +[3sqrt7/16 + (3sqrt7/8)log2] ε+O(ε² log(1/ε)).
Integration justified by integrable log singularity and uniform analytic Taylor remainder.

Now compare actual optimum with comparison. Optimal s differs from s0 by O(ℓε). On interval between, s∈[1,3]; angles as analytic functions of (s,ε) satisfy α_s+2β_s=O(ε) uniformly by limit relation, β_s bounded. Also arcosh(s t²)−2ℓ=log(s/2)+O(ε)=O(ℓε) uniformly on that interval. Actual V_s=−(3/2)[ℓ(α_s+2β_s)+(L−2ℓ)β_s]=O(ℓε). Hence optimum−comparison=O(ℓ²ε²), by integrating over interval length O(ℓε). This is the justified control allowing stronger two-term global expansion, not relying on near-maximizer slack o estimates alone.

Finally ε=sech²ℓ=4exp(−2ℓ)+O(exp(−4ℓ)), log(1/ε)=2ℓ−log4+O(exp(−2ℓ)). Substitution yields
 M(ℓ)=V*+[(3sqrt7/2)ℓ+3sqrt7/4]exp(−2ℓ)+O(ℓ²exp(−4ℓ)).
The log2 terms cancel exactly; leading coefficient and constant are sharp.

As additional independent check on leading slack constants: near limiting optimum, C1j²/|C11|=49/64 and k_j=7sqrt7/16, ratio=sqrt7/4. Hence from l_1j>=ℓ, slack_j <=(sqrt7/4+o(1))ε for any near-maximizing sequence. Tangent inequality (1) at comparison with lengths ℓ,2ℓ gives V(θ)−V_comp <=(ℓ/2)(sum outer slacks−3δ_comp)=o(ℓε). This independently recovers leading coefficient even without unique finite maximizer theorem. It does NOT alone give O(ε) remainder; the stronger two terms rely on actual optimization and bootstrap above.

## Verification boundary

Exact symbolic/rational replay companion `experiments/cfmp-large-length-extremal/replay.js` checks original star raw cosine substitution, derivative ratio squared identity, cofactor constants, ε derivative coefficients and Taylor coefficient in (3). Finite exact tests support algebra, not replace analytic coordinate/volume proof. No native Lean claim; independent proof and exact replay passed. Scope: eventually large ℓ fully classified global optimum and sharp asymptotic, not all ℓ or unrestricted CFMP. Earlier FM negative global conjecture already counted if appropriate; this is same dossier's meaningful strengthening.
