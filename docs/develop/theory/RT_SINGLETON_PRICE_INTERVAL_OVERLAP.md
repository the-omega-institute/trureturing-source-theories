# Actual reciprocal singleton axes must have negative price-interval overlap

Dec31 2026. Preregister dec31-rt-singleton-price-interval-overlap-prereg.md. Source-first protected #1752 RT_THREE_LEVEL_EXPLICIT_T_GAP.md; #1724 all-singleton for exact three levels; #1599 RT_RECIPROCAL_ANTIPODAL_AXIS_EXTREMAL_RIGIDITY.md actual side-axis balance and covariance; #1524 actual corrected L,N route moments. New exact finite-t structural inequality, valid even arbitrary radius levels under singleton and pair-only conditions. No full RT or three-level exclusion.

## Statement

Consider genuine finite optimum restricted to positive-price labels with M≥t>0,t<1,C_ij=√(M_ij M_ji),G=C−J PSD, no double-active distinct pair, a positive-price zero o and every nonzero atom containing o has exactly two antipodal features. Assume every nonzero signed ray is singleton with reciprocal antipodal partner (so each axis exactly two labels). Actual pair-only side balance #1599 says both signs of an axis lie on same strict W-side of o, W=π/n. For axes above W_o put transformed weight g_i=n_i, transformed price w_i=W_i; for axes below use g_i=π_i,w_i=1/W_i (when proving inequality fix one transformation uniformly for ALL labels). Then the pair lies above transformed zero price w_o. On each studied axis orient e_a as unit direction of the label of larger transformed price w_{a+}≥w_{a−}; their normalized features v_{a+}=r_{a+}e_a,v_{a−}=−r_{a−}e_a, r_{a+}r_{a−}=1; both weights balance g_{a+}r_{a+}=g_{a−}r_{a−}=:m_a>0. Define interval I_a=[w_{a−},w_{a+}].

If axis a has any nonorthogonal distinct axis anywhere in row, then there exists another axis b ON SAME SIDE of o with strictly positive overlap length |I_a∩I_b|>0 and e_a·e_b<0. In particular no price-tied reciprocal axis with any nonorthogonal neighbor. In rank2 with m≥3 distinct axes every axis has a neighbor, hence no ties and each occupied side of every pair-only zero has ≥2 axes. If every positive-price zero obeys pair-only and m≥3, every nonzero axis is entirely above all zero prices or entirely below all zero prices (no axis in an intermediate zero-price interval). This applies to actual three-level remaining rows by #1724/#1599. In addition explicit weighted covariance/interval-width inequality below gives quantitative obstruction. No sufficient feasibility assertion.

## 1. Exact transformed moment baseline

Write normalized v_i=wfeature_i/√δ (here use v for vector, w for transformed scalar price), δ=1−t. Then G_ij=δ v_i·v_j, C_ij=1+δ v_i·v_j. Actual pair floor C≥t ⇒ v_i·v_j≥−1. Own moment L_ii=k n_i π_i d_i with d_i=min(n_i,k)/k∈(0,1]. For distinct active strict C>t, corrected actual #1524 moment
 L_ij=(k/t)n_i n_j C_ij min(W_i,W_j).
For floor C=t, L_ij≤k n_i n_j min(W_i,W_j). These follow from actual unique active direction by strict W order and saturation; L symmetric and PSD, and G L=0 from positive atom balance. Under transform (g,w)=(n,W) baseline exact as written, while under (π,1/W) use identity
 n_i n_j min(W_i,W_j)=π_i π_j min(1/W_i,1/W_j),
 n_i π_i=g_i² w_i.
Hence in either transform
 L_ii=k g_i² w_i d_i,
 L_ij=(k/t)g_i g_j C_ij min(w_i,w_j)−E_ij, i≠j,
with E_ij≥0, zero unless C_ij=t. This uses literal actual moments, not a conjectural dual relaxation.

## 2. Pair contribution nonnegative by actual PSD

Fix one studied axis a, abbreviate +,− labels, r=r_+,s=r_−, e=e_a, m=m_a. Other axes may be on either side and arbitrary radii. Let
 z_i=e·v_i, μ_i=min(w_i,w_-), Δ_i=min(w_i,w_+)−μ_i≥0,
 l=L_{+−}/(k g_+ g_−).
The column difference d=L_{:, +}/g_+−L_{:,−}/g_− has Σ_i v_i d_i=0 from actual atom balance (notation d_i here vector component only; continue to write own fractions d_+,d_-). Dot with e. Two own-label terms sum exactly
 k m [w_+ d_+ + w_- d_- −2 l]
because g_+r=g_-s=m and z_+=r,z_−=−s. PSD Cauchy gives l²≤w_+w_- d_+ d_-, so bracket≥(√(w_+d_+)−√(w_-d_-))²≥0. Crucially no full Schmidt assumption and not requiring floor pair saturation.

## 3. Cross terms and exact interval overlap

For i outside a, the projected difference from baseline is
 (k/t) g_i z_i [ μ_i(C_{i+}−C_{i−}) + Δ_i C_{i+}]
 = (k/t)[ δ(r+s)g_i μ_i z_i² + δ r g_i Δ_i z_i² + g_i Δ_i z_i].
The floor deficits contribute
 z_i[-E_{i+}/g_+ + E_{i−}/g_-]≥0:
 if E_{i+}>0 then r z_i=−1 so z_i<0, if E_{i−}>0 then −s z_i=−1 so z_i>0. Both terms are nonnegative separately. No omission of floors or their sign reversal.

For outside axis b on opposite side, both transformed w_i<w_o≤w_- (strict), hence Δ_i=0. Zeros have z_i=0. For b on same side, balance g_{b+}r_{b+}=g_{b−}r_{b−}=m_b and directions ±e_b. Its first-order contribution exactly
 Σ_{i on b} g_i Δ_i z_i =m_b(e_a·e_b)(Δ_{b+}−Δ_{b−})
 =m_b(e_a·e_b)|I_a∩I_b|.
Last equality holds because Δ_i equals length I_a∩(−∞,w_i], so difference of cumulative lengths at w_{b+},w_{b−} equals interval intersection length; endpoints/ties harmless.

Summing exact dot equation and scaling by t/k yields equality
 -Σ_{b≠a same side} m_b(e_a·e_b)|I_a∩I_b|
 = δ(r+s)Σ_{i∉a} g_i μ_i z_i² + δ r Σ_{i∉a}g_i Δ_i z_i²
   +t m [w_+d_+ + w_-d_- −2 l]
   +(t/k)Σ_{i∉a} z_i[-E_{i+}/g_+ + E_{i−}/g_-].
In particular RHS is all nonnegative, and strictly positive if any nonorthogonal distinct axis (its labels have g,μ>0, z≠0). This proves negative-overlap witness, including if other neighbor only across zero side (RHS positive yet no same-side witnesses impossible). A tied own interval I length0 yields contradiction with any nonorthogonal axis. No assumption other axis prices distinct or absence cross-floor; all actual strict/floor cases accounted.

## 4. Global width inequality in each studied side

Multiply by m_a and sum over all axes a on a fixed studied side S, using same global transformation. The left side is
 -Σ_{a≠b∈S} m_a m_b (e_a·e_b)|I_a∩I_b|
 = Σ_{a∈S}m_a² |I_a| − ∫ ||Σ_{a∈S} m_a e_a 1_{I_a}(x)||² dx
 ≤ Σ m_a² |I_a|.
This is just Gram PSD of overlap lengths (finite integrals of indicator step functions). Dropping other nonnegative terms gives width budget
 Σ_{a∈S} m_a² |I_a|
 ≥ δ Σ_{a∈S} m_a(r_{a+}+r_{a−}) Σ_{i∉a} g_i min(w_i,w_{a−}) (e_a·v_i)².
One may retain the stronger exact equality including squared integral and all terms of Section3. For common w_min=min transformed positive prices in full row, restricting inner sum to other studied axes gives further lower bound
 δ w_min Σ_{a≠b∈S} m_a m_b (r_{a+}+r_{a−})(r_{b+}+r_{b−})(e_a·e_b)².
Indeed Σ_{i on b}g_i(e_a·v_i)²=m_b(r_{b+}+r_{b−})(e_a·e_b)². Thus total weighted width controls all angular squared overlaps; it cannot be arbitrarily narrow relative to δ, mass, prices on a fixed finite carrier. Negative-overlap graph and width are necessary, not sufficient. Unlike earlier extremal covariance bound #1599, this uses column difference at every reciprocal axis (not one exposed source), and exact interval overlap.

## 5. Consequences for rank2 and multiple zeros

In plane with m≥3 distinct axes, any given axis has nonorthogonal distinct neighbor: otherwise all others equal its single perpendicular axis, impossible. Thus every reciprocal pair strictly different prices, and each side's negative-overlap graph has no isolated vertex (so occupied side ≥2 axes). If multiple positive-price zeros and every one pair-only, each axis lies wholly on one strict side of each such zero by #1599. Suppose axis lies between two zero prices. Relative to lower zero both its signs above ⇒ n-weight balance; relative to higher zero both below ⇒ π-weight balance. Thus n_+ r_+=n_-r_- and π_+r_+=π_-r_- imply W_+=W_-, contradict tied reciprocal obstruction. So no nonzero axis between any two zero prices; all nonzero W strictly above maximum positive-price zero W or below minimum. If just one zero trivial interval statement. In actual rank-two CP-gap context every positive-price zero pair-only by earlier full-zero-simplex equality exclusion. The resulting exact global separation holds throughout finite remaining three-level class, no need near-unit or bounded sizes.

No assertion every reciprocal row with overlap passes physical gates, CP equality, or no gap at all. Companion exact controls verify first-order interval identity, full column-difference identity and sign (synthetic moment panels satisfying literal baseline, not claimed optimal unless GL=0), aggregate Gram-overlap integral, and tied/multiple-zero implications.
