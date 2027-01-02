# Four scalar atoms suffice in the noncommutative branch of the Bhardwaj–Zalar quartic involution moment theorem

## Scope and prior
This sharpens the already established Bhardwaj–Zalar Conjecture 1 proof (arXiv:2001.11614v1 §4; protected source #2205/replay #4839), specifically its §6 actual residual moments. Every represented tracial degree-four real symmetric matrix sequence with Y²=I and nonzero noncommuting datum g=(β_X²−β_XYXY)/4>0 admits exactly one noncommuting 2×2 atom and at most FOUR scalar atoms, at most two for each sign of Y. Rank-six sequences in the original conjecture necessarily have g>0, so this replaces the earlier bound of six scalars by four. This is a new one-parameter refinement of §6, strengthening the same previously resolved conjecture. We do not assert an optimal universal count or a sharpening in the commuting case g=0.

## 1. Exact elementary two-point fourth-moment minimum
Let (r0,r1,r2,r3) be the first four moments of an actual finite nonnegative scalar measure μ. If r0=0 all moments vanish, so its only possible fourth moment is zero, represented by the zero measure. If r0>0 but r0 r2−r1²=0, the nonnegative variance identity forces the support to the single point x=r1/r0, and every fourth moment is necessarily r0 x⁴.

Otherwise the leading Hankel G=[[r0,r1],[r1,r2]] is positive definite. Let v=(r2,r3)^T, (a0,b0)^T=G^{-1}v, and L=v^T G^{-1}v. For any representing scalar measure the order-three Hankel PSD condition gives fourth moment ≥L by Schur complement. This lower bound is attained with at most two atoms. An explicit elementary construction: let m=r1/r0, variance V=r2/r0−m²>0 and p(z)=z²−b0 z−a0. The defining G(a0,b0)=v implies a0+b0 m=r2/r0. Then p(m)=−V<0, so p has two distinct real roots x_-<m<x_+. Define masses q_-=r0(x_+−m)/(x_+−x_-), q_+=r0(m−x_-)/(x_+−x_-), strictly positive. Their zeroth and first moments are r0,r1 by construction. Both roots obey x²=a0+b0 x, yielding second and third moments a0 r0+b0 r1=r2 and a0 r1+b0 r2=r3. The fourth is a0 r2+b0 r3=L exactly. Thus L is the actual minimum among scalar measures, nonnegative; its attainability is not an assumption that arbitrary singular Hankels represent measures.

This is equivalent to the rank-two Gram selfadjoint extension in the original proof §5, but the above gives the two roots and weights directly.

## 2. Move only the positive half-weight of the actual 2×2 atom
By the already proved theorem obtain a genuine finite representation with one noncommuting atom X_*=[[a,b_*],[b_*,c]], Y_*=diag(1,−1), probability mass 2w_*>0, and scalar residual measures μ_+*, μ_-* for Y=±1. Then b_*²=g/w_* with g>0 as in the exact original cyclic word formulas. Keep a,c,g fixed and for any w∈(0,w_*] choose the new actual pair with b=√(g/w)>0, probability 2w. Let δ=w_*−w≥0. Its first four residual moments (degrees 0..3) must be those of μ_+(w)=μ_+*+δ δ_a and μ_-(w)=μ_-*+δ δ_c. These are genuine nonnegative measures: change the pair density by δ on each sign and replace the corresponding lower pure moments by scalar mass at the respective diagonal entries. Let L_±(w) be the scalar minima of §1 for these four moments. Each L is nonnegative.

For completeness, exact preservation of all words of degree≤4 except X⁴ follows from the original nine canonical classes and Y²=1. The pure moment terms change by exactly w−w_* times (1,a,a²,a³) or (1,c,c²,c³), canceled by δ mass. Noncommuting corrections through degree3 depend only on g,a,c, not w: X² has +2g, XYXY has −2g, X³ has +3g(a+c), X³Y has +g(a−c); the other classes have no coupling. Thus this move imposes precisely the indicated first-four-moment residual requirements. The pair contribution to X⁴ is
  w(a⁴+c⁴)+4g(a²+ac+c²)+2g²/w.
So the total available scalar fourth moment is
  R_tot(w)=β_X⁴−w(a⁴+c⁴)−4g(a²+ac+c²)−2g²/w.
(This R_tot is the actual total residual fourth moment, not the surplus adjustment R in the original §3.)

At w=w_*, the known scalar measures realize this fourth sum, hence R_tot(w_*)≥L_+(w_*)+L_-(w_*).

## 3. Continuity, including all possible singular endpoints
If μ_±* already has two distinct positive-weight support points, the first 2×2 Hankel is PD at w_* and remains PD after adding δ mass; its entries depend continuously on w, so L=v^T G^{-1}v is continuous for 0<w≤w_*.

If μ_±* has only one support point (or is zero), μ_±(w) remains supported on at most two points for EVERY w≤w_*. If its leading block is PD, its actual Hankel has rank exactly two, hence its fourth moment equals the Schur complement minimum L; alternatively its two-point support gives the unique monic quadratic vanishing there and the equality by integration of its square. If its leading block is singular, the fourth moment is forced as in §1. Hence throughout this whole closed endpoint situation
  L_+(w)=∫ x⁴ dμ_+*+δ a⁴
and analogous for minus. This covers deterministic→two distinct points, deterministic→same point, zero→single point, and w=w_* zero. Each is plainly continuous. No inverse of a singular 2×2 block has been taken and no unsupported limiting atoms are used.

Therefore D(w)=R_tot(w)−L_+(w)−L_-(w) is continuous on (0,w_*], with D(w_*)≥0. Since g>0 the negative pole −2g²/w dominates all bounded pair terms as w↓0, and L_±≥0, so D(w)<0 for all sufficiently small positive w. The intermediate value theorem on a closed interval [ε,w_*] with D(ε)<0 gives some strictly positive w0≤w_* with D(w0)=0. Endpoint w0=w_* allowed. No limiting pair b=infinity or zero mass is involved.

## 4. Construct the improved representation
At w0, choose for each scalar sign the actual minimizer of §1 with ≤2 atoms; their first four moments are exactly the required residuals and their fourth sum equals R_tot(w0) by the zero equation. Thus all degree≤4 cyclic word moments agree with the given represented sequence, including β_XYXY and β_X⁴. Every new Y is ±1 or diag(1,−1), so every literal word also agrees using the actual involution reductions. The zeroth moments of scalar signs have increased by δ each while pair weight decreases by 2δ; hence all nonnegative weights sum exactly1. Drop any zero scalar weights, pair weight 2w0 strictly positive and b>0. The pair is real symmetric and noncommuting. This is at most four scalars plus exactly one size-two atom.

For rank-six M₂, a single 2×2 atom contributes moment Gram rank at most 4 because the actual real word matrices lie in a four-dimensional full 2×2 matrix vector space. Each scalar atom adds rank at most1 by rank subadditivity. Hence rank6 needs at least two scalar atoms. We prove the universal upper count four but do not establish whether three or four can be necessary, or whether the lower count two always suffices.

## 5. Exact replay
Six independently constructed normalized input representations and exact chosen balancing points: both PD residuals w*:1/8→w0:1/16, g²3/224, supports2+2; deterministic switching w*:1/8→1/16, g²587/3008,2+2; deterministic unchanged w*:1/8→1/16,g²3/448,1+2; zero-to-point w*:1/4→1/8,g²197/774,1+2; two-point endpoint w*=w0=1/8,g²1/7,2+2; pure endpoint w*=w0=1/2,g²1/7,0+0. The replay chooses rational g² from exact slack for interior cases, checks the balance equation exactly, derives both minimal fourth moments and explicit two-point roots/weights via exact radicals and positive variance/mean-root interval, tests singular endpoint continuity (three decreasing rational δ values for each deterministic/zero branch), and independently evaluates all 31 literal words through degree4 on each original/new representation via actual 2×2 trace-preserving similarity avoiding a radical offdiagonal. EXIT0, 186 exact all-word trace identities; no floats, optimizer or numerical approximation. The IVT and explicit scalar construction prove universal result, not inference from replay.

This is a written proof with exact arithmetic replay, not an end-to-end native Lean formalization.
