# Exact full-dimensional nonminimal interior shape chamber exclusion

Extend the protected minimal-anchor phase/Gram obstruction #1884 to a true four-dimensional chamber with every anchor strictly nonminimal, not a zero-skew slice or a limiting compactness argument. All cubic-character branches and all sixteen coherent skew-sign assignments are covered by exact rational interval certification and the exact face shape quartic. This is an obstruction for actual independent quaternionic MU quartets in H³; no unrestricted quaternionic quartet or complex MUB6 conclusion is asserted.

## 1. Explicit ordered, nonminimal shape box

Let c0=2^(1/3), q0∈[21/20−10^(-10),21/20+10^(-10)], r1∈[1/10−10^(-10),1/10+10^(-10)], r2∈[1/5−10^(-10),1/5+10^(-10)], and r3∈[1−10^(-10),1+10^(-10)]. Prescribe the four shape constants at anchors A,B,C,D:
 C_A=c0 q0,
 C_B=c0(1+sqrt(3) r1),
 C_C=c0(1+sqrt(3) r2),
 C_D=c0(1+sqrt(3) r3).
The companion verifier checks strict C_A>c0 and strict increasing order of all four throughout the box. The smallest shape is centered five percent ABOVE the minimal shape; all centered skew magnitudes are nonzero. The four intervals vary independently, so this is full-dimensional in the intrinsic four-shape parameter space.

## 2. Exhaust all physical face scale branches

For each of the three faces containing anchor A, the exact shape-only realization theorem of the preceding tranche gives the necessary and sufficient physical scale condition P(R)=0 with R>8Cmax/3, and at most two admissible roots. We certify opposite strict quartic signs at the endpoints of two disjoint brackets on each of the three faces, uniformly over the entire prescribed shape box. The six rational bracket centers are:
 ABC: 7.901217527522 and 9.032248998538;
 ABD: 12.615619860642 and 18.967129508787;
 ACD: 13.911438394853 and 27.673336111170.
Each bracket uses fixed rational halfwidth 10^(-6). Every lower endpoint exceeds the corresponding physical lower bound throughout the box. Opposite signs give at least one real root in each bracket by continuity; the exact prior two-root theorem shows these are the ONLY possible physical roots, one per bracket. In particular each of these three individual face shape triples really does admit actual independent quaternionic MU triples with both scales by the established shape realization theorem. We do not need to assume the fourth face realizes or to inspect its roots.

For a face with shape constants C_i let h=(72WR−96U)/(128+27R³), v_i=h C_i, μ_i^+=sqrt(h³(C_i³/2−1)/27)>0, and
 E_i=4h²C_i²/3−Rh²C_i+Wh−3R²h²/8,
 k_i^+=E_i/(12 μ_i^+).
These are its actual possible moment data for positive skew. For each root bracket the verifier determines the strict sign d0 of the smallest-anchor complementary Heron difference
 d0=−k_A^+(1+(k_A^+)²−2v_A)/2−4μ_A^+.
The two brackets on each face have different signs (− and +). By the actual shape-only skew-sign product theorem, the product of the three coherent anchor skew signs of this face must equal sign d0 (the two larger anchors satisfy strict opposite mean/skew signs). Thus, for any global assignment of the four skew signs, EXACTLY ONE of the two root brackets on each anchor-containing face can contain its actual parameter. This excludes no possibilities by an unverified root-choice convention.

## 3. Exact profiles and polynomial adjacent triangles without square-root branch ambiguity

For each of the six physical root brackets the certificate encloses the three centered real roots for the smallest anchor, with its skew provisionally positive, by pairwise disjoint cubic brackets of fixed rational halfwidth 10^(-6); each pair of endpoints has opposite strict cubic signs for the actual cubic Z³−(v_A/2)Z−μ_A^+. (The explicit rational centers are in the verifier.) If the actual skew sign at A is negative, take the negatives of these roots in reversed order. This is exactly the cubic with opposite centered product, not an approximation. The signed mean of each anchor is ε_i k_i^+. Adding the actual mean m_A=(1+k_A)/2 to the ordered centered roots gives enclosures of the three actual component masses of every face. The verifier checks full positivity below one for those profiles. All face profiles are sorted in their common literal increasing row order justified by actual coherent positive signed-discriminant orientation from #1639.

We use a polynomial form of the uncorrected adjacent-product triangles in the exact phase cube invariant #1884, avoiding an additional square-root sign computation. For one such anchor profile x_i, put y_i=x_(i+1)x_(i+2), u_i=(1−x_(i+1))(1−x_(i+2)); choose uncorrected triangles L,N with L0=sqrt(y0)>0,N0=sqrt(u0)>0. Actual cyclic anchor coefficient transport gives desired mode norm differences Δα=(k_other2−k_other1)/2 and Δβ=(k_other2+k_other1)/2. The literal norm identity gives Δα=(2sqrt(3)/3) Im(conj L0 L1), and similarly for N. Therefore
 2 L0 L1=(y2−y0−y1)+i sqrt(3) Δα=:J,
 2 N0 N1=(u2−u0−u1)+i sqrt(3) Δβ=:K.
The common positive scaled adjacent products P_i'=4 L0 N0 L_i N_i are exactly
 P0'=4 y0 u0,
 P1'=J K,
 P2'=(-2 y0−J)(-2 u0−K),
using closure L0+L1+L2=0 and N0+N1+N2=0. These formulas apply with either signed triangle orientation, including degenerate triangles. Replacing each face's raw product array L_i N_i by P_i' multiplies its whole array by a positive scalar; the relative array R_i and weighted sum Q=Σw_iR_i are then multiplied by the same positive scalar, and Im(conj(ΠR_i)Q³) changes only by its positive sixth power. Thus its sign and vanishing are unchanged. We may evaluate this polynomial scaled invariant directly.

## 4. Exhaustive exact sign obstruction

For each of the sixteen coherent signs (ε_A,ε_B,ε_C,ε_D), select the unique allowed root interval per anchor-containing face as in Section2, and evaluate its ordered physical component profile and two other anchor signed means as in Section3. Apply the exact #1884 relative mass invariant with R_i=conj(P_i'^(ABC)) P_i'^(ABD), and target ACD row offsets w_i=k_ACD,i−k_ABC,i k_ABD,i. Here k_face,i=2x_face,i−1 are literal row offsets, distinguished from their means above. A necessary condition for any relative character and phase is
                   Im(conj(ΠR_i)(Σ w_i R_i)^3)=0.
The companion standard-library outward rational interval evaluation proves the imaginary interval strictly disjoint from zero in EACH of the sixteen choices, uniformly over the entire shape box and all physical root intervals. In lexicographic sign order with negative before positive, the certified signs are:
                   + − + + − − + − + + − − + + − −.
These signs are for the scaled polynomial invariant, whose sign is exactly that of the original.

Thus no actual independent quaternionic MU quartet can have any shape quadruple within this full nonminimal box. The obstruction covers all three actual face gauges, both root branches at each face via the exact sign selection, every coherent global skew assignment and every cube-character branch via the invariant theorem. It does not assume all feasible quartets have small or large discriminant or any global symmetry. The box is an explicit interior continuous exclusion, not an assertion of generic nonexistence throughout the possible four-shape domain.

The verifier uses exact Fraction interval endpoints in units of 10^(-30), outward rounding after each operation, integer square roots and integer cube-root bracketing. Opposite polynomial and cubic signs are required before accepting the proposed rational brackets; no sampled approximations are used as proof. Exact source-theory dependencies are #1639, #1647, #1873, #1874 and the subsequent exact shape-only realization and character-free phase invariant tranches, including #1884. The prior native cube invariant proves the algebraic necessary phase gate for literal actual component arrays; the present interval chamber and full quaternionic frame interpretation are written/exact replay.
