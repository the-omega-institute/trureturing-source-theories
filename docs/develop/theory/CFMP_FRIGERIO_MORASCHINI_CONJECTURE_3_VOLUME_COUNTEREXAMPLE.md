# Counterexample to Frigerio–Moraschini maximal-volume Conjecture 3

## Published problem and precise result

Roberto Frigerio and Marco Moraschini, *On volumes of hyperideal tetrahedra with constrained edge lengths*, arXiv:1801.05326v3 (11 Apr 2019), https://arxiv.org/pdf/1801.05326v3 , p.4 Conjecture 3, asks whether the regular compact truncated hyperbolic tetrahedron with length ℓ maximizes volume among all genuine compact truncated tetrahedra with every original edge length ≥ℓ, for every ℓ>0. Their Theorem 1 proves a small-ℓ region. We now disprove the full conjecture by a genuine asymptotic family, using actual Schläfli volume variation. This is not an inference from the earlier failure of their mean-angle or orbit-hull conjectures (4.1 and 4.2).

**Theorem.** Fix any s∈(0,2]. For every sufficiently large real t, let Δ(t,s) be the compact hyperideal tetrahedron with the three original edges emanating from one vertex of length arcosh t, and the three edges of the opposite triangle of length arcosh(s t²). Then all six lengths are at least ℓ=arcosh t, while

    vol Δ(t,s) > vol Δ_reg(ℓ).

In particular one may fix s=1 and take every sufficiently large integer t. This is a strictly negative answer at the original universal quantifiers; no equality exception, degenerate tetrahedron or relaxed feasible space is used for the final comparison. The proof below supplies a nonzero strict limiting gap and hence existence of genuine finite counterexamples. A numerically suggested small integer is not used or claimed as an exact finite certificate.

## 1. Realization and angles

Recall the exact star tetrahedron formulas proved directly from Luo–Yang's actual six-length raw cosine (arXiv:1404.5365, equation (4.7), Proposition 4.4), and matching the protected `OriginalCosineDeterminantInterface.lean` blob5313a9497d36d1cd06d045384b201594656a0f55. For cosh star length t>1 and cosh opposite-triangle length u>1, the three star dihedral angles are α(t,u), and the three opposite-triangle dihedral angles are β(t,u), with

    cos α=(u+t²)/(u+2t²−1),
    cos² β=t²(u+1)/[(u−1+2t²)(2u−1)],   cos β>0.

Indeed the two substitutions of the original numerator/denominator simplify as in the earlier 4.1 proof: star denominator factors both (u+1)(u+2t²−1), numerator (u+1)(u+t²); triangle factors (u+1)(u−1+2t²), (u+1)²(2u−1), numerator t(u+1)². Both cosines lie strictly in (0,1): for the second, denominator minus numerator of its square is (u−1)(2u−1+3t²)>0. Hence all six raw cosines lie in (−1,1), and Proposition 4.4 gives precisely a genuine compact truncated tetrahedron, without clamping or flatness. The determinant of the length Gram matrix is additionally (1+u)²(1−2u−3t²)<0.

For u=s t² and ε=t⁻² the actual formulas are

    cos α_t(s)=(s+1)/(s+2−ε),
    cos² β_t(s)=(s+ε)/[(s+2−ε)(2s−ε)].

For each fixed s>0 these converge to two angles α_0(s),β_0(s) in (0,π/2):

    cos α_0(s)=(s+1)/(s+2),
    cos β_0(s)=1/sqrt[2(s+2)].

They satisfy α_0+2β_0=π, because sin(α_0/2)=sqrt[(1−cos α_0)/2]=cos β_0>0; both relevant angles are acute. Moreover α_0<π/3 for s>0. As s decreases to zero, both α_0 and β_0 tend to π/3.

## 2. Volume continuity, including the genuine regular ideal limit

Let O be the convex open angle chart of genuine compact truncated tetrahedra in Frigerio–Moraschini §1.1: all six angles positive, each of the four incident triple sums <π. Their Theorem 2.4 (Rivin) states that volume in this chart extends continuously to the closure of O. This is the only boundary volume theorem used here; there is no assumption that the inverse length chart extends there.

Write V_t(s)=vol Δ(t,s) for t large enough that s t²>1. The angle tuples converge, so by this continuous extension V_t(s) converges to a definite number V_0(s), namely extended volume at (α_0,α_0,α_0,β_0,β_0,β_0) with the first three entries on the star. This limiting angle vector is in the closure of O because it is a limit of actual ordinary angle tuples (and has equality at exactly the three outer vertex sums). The map s↦V_0(s) is continuous on (0,∞) and extends continuously at s=0 to the common regular ideal angle tuple, all six π/3. Call that value V_*; no identification with a numerical volume constant is required.

Let W_t denote volume of the genuine *regular* compact truncated tetrahedron of cosh edge t. Its dihedral angle θ(t) satisfies cos θ(t)=t/(2t−1) by the original raw formula, hence θ(t)→π/3 as t→∞. By the same continuous extension **W_t→V_***, while V_0(s)→V_* as s↓0. Thus comparison can be made entirely using the actual shared angle-chart limit even without any separate ideal-volume formula.

## 3. Uniform Schläfli derivative and cancellation of diverging lengths

For fixed t>1 and s with u=s t²>1 the entire star family is ordinary. It is a smooth one-parameter family (FM §1.1, positive length chart). Denote L_t=arcosh t and L_u(s)=arcosh(s t²). The genuine hyperbolic Schläfli differential, FM equation (6), gives

    V'_t(s)=−(3/2)[L_t α'_t(s)+L_u(s) β'_t(s)]
           =−(3/2)[L_t(α'_t(s)+2β'_t(s))
                        +(L_u(s)−2L_t)β'_t(s)].       (1)

The factor 3 is literal multiplicity of each angle class. In particular it is **not** valid to pass to either divergent length summand separately.

Fix any compact interval [a,b]⊂(0,∞). The displayed positive raw formulas for α_t, β_t are real analytic jointly in s, ε near [a,b]×{0}: their denominators stay nonzero, their cosines and squared cosines stay in a compact subset of (0,1), and the positive square-root and arccos branches are analytic there. Thus by the mean-value bound for the ε derivative of their s derivatives, uniformly on [a,b],

    α'_t = α'_0+O(t⁻²),
    β'_t = β'_0+O(t⁻²),
    α'_t+2β'_t = O(t⁻²),

where the last uses the exact identity α_0+2β_0=π. This is not merely pointwise convergence of angles.

Explicitly L_t=log t+log(1+sqrt(1−t⁻²))=O(log t). On [a,b],

    L_u(s)−2L_t
       = log s + log(1+sqrt(1−s⁻² t⁻⁴))
                    −2 log(1+sqrt(1−t⁻²))
       → log(s/2)

uniformly. Consequently the first term in (1) tends to zero uniformly (O(t⁻² log t)); the second converges uniformly. We obtain the exact derivative limit

    V'_t(s) → F(s)=−(3/2) log(s/2) β'_0(s)
                   =(3/4) log(s/2) α'_0(s).          (2)

For every fixed a,b, the fundamental theorem of calculus for the genuine finite tetrahedra gives V_t(b)−V_t(a)=∫_a^b V'_t(s) ds. The values converge by §2 and the integrands converge uniformly by §3, giving

    V_0(b)−V_0(a)=∫_a^b F(s) ds.

This justifies the boundary volume derivative without assuming a Schläfli formula for an ideal or partially ideal limiting tetrahedron.

## 4. Strict limiting gap and actual finite counterexamples

By differentiating cos α_0=(s+1)/(s+2),

    α'_0(s)=−1/[(s+2)² sin α_0(s)]<0.

On 0<s<2, log(s/2)<0. Therefore F(s)>0 on (0,2) and V_0 is strictly increasing there. By continuity at zero, V_0(s)≥V_* for each s>0 up to 2; strict monotonicity actually yields

    V_0(s)>V_0(s/2)≥V_*,   0<s≤2.

This proves the strictly positive limiting volume gap without any numerical quadrature or special-function evaluation. Fix s=1, for example. From §2, V_t(1)−W_t→V_0(1)−V_*>0. Thus there is a finite threshold t₀ such that for every t>max(t₀,1) the genuine tetrahedron Δ(t,1) of lengths (arcosh t)^3,(arcosh t²)^3 has strictly larger volume than W_t; all six lengths are at least arcosh t by monotonicity of arcosh. The same argument works for any fixed 0<s≤2 and large t≥1/s.

This is a full counterexample to Frigerio–Moraschini Conjecture 3. It leaves the authors' proven small-ℓ theorem intact, and says nothing about the actual global maximum when ℓ is large.

## 5. Quantitative gap (optional exact analytic lower bound)

One can explicitly lower bound the positive limiting gap without quadrature. For s in [1/2,1], −log(s/2)≥log 2>1/2 (integral of 1/x from 1 to 2). Also −α'_0(s)=1/[(s+2)² sin α_0(s)]>1/9 since s+2≤3 and sin α_0<1. Hence F(s)> (3/4)(1/2)(1/9)=1/24 on this interval. Integrating over its length gives

    V_0(1)−V_0(1/2)>1/48,

and V_0(1/2)≥V_*. Thus lim_{t→∞}[V_t(1)−W_t]>1/48. Every sufficiently large integer t therefore yields a strict genuinely positive counterexample with positive limiting margin. No explicit finite threshold is inferred from this alone.

## 6. Sources and exact evidence scope

- Original question, genuine chart, Schläfli and boundary volume continuity: Frigerio–Moraschini arXiv:1801.05326v3, Conjecture 3, §1.1, equation (6), Theorem 2.4.
- Actual length realization: Luo–Yang arXiv:1404.5365, equation (4.7) and Proposition 4.4. Our earlier FM 4.1/4.2 result and actual protected cosine interface supply the same verified two-slot formulas, not any volume inequality.
- Current targeted searches for title, authors, Conjecture 3, constrained-edge-length hyperideal tetrahedron volume and newer solution found the original small-length theorem and related work, not a prior full solution; a public problem index still lists the conjecture as open. This is an attribution search, not absolute priority proof.

The companion exact replay checks symbolic rational simplifications of the two cosine formulas on a finite grid, the derivative-limit sign algebra, and exact lower-margin arithmetic. It is supportive of the analytic proof, not numerical evidence for a particular finite integer t or a substitute for the uniform derivative limit. No formal Lean volume claim.
