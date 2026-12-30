# General actual quaternionic relative gap versus incident near-constant masses

The preceding explicit minimal-anchor shape cap used a fixed large gap and absolute near-constant profile error. The same physical phase stability argument yields a global inequality at every anchor of any actual quaternionic MU quartet, irrespective of intrinsic minimum. This is a necessary geometric constraint, not full quaternionic quartet exclusion.

## 1. Uniform physical estimate

Put A in coordinate gauge, C in standard quaternionic Fourier gauge, using the actual four-frame construction. Write B,D respectively as diagonal unit quaternion rows α_i+β_i J,γ_i+δ_i J times F. Let x_i=|α_i|², y_i=|γ_i|², x,y their respective means; complementary squares are 1−x_i,1−y_i. Suppose the actual relative B-D first-component squared magnitudes h_i=|f_i|², f_i=conj(α_i)γ_i+β_i conj(δ_i), are three distinct values. Let g>0 be their smallest pairwise gap; since all three h_i∈[0,1], g≤1/2 and their range is at least 2g. Let ε=max_i{|x_i−x|,|y_i−y|}. Then the actual Fourier constraints imply
                              ε>g^6/10^6.          (1)

Assume conversely ε≤g^6/10^6. If ε=0, all four actual component magnitudes are constant, and the preceding boundary-inclusive exact two-term cubic closure theorem already excludes the three distinct relative masses (even if a component vanishes). Hence assume ε>0 for every strict proportional error estimate below. The literal first-mass baseline is B(x_i,y_i)=x_i y_i+(1−x_i)(1−y_i), with any two baseline values differing by at most 4ε. The absolute interference term is at most 2√(x_i(1−x_i)y_i(1−y_i)). If any of x,1−x,y,1−y is ≤g²/16, its corresponding every-row squared magnitude is ≤g²/16+ε≤g²/8. Because the other pair has product ≤1/4, the interference magnitude is ≤g/√8<g/2. The actual first-mass range is then <g+4ε≤2g, contradiction. Thus all four means m>g²/16. Every actual component is nonzero, as ε<m.

Normalize any actual complex component row to unit phases u_i. Its actual separate cyclic closure has adjacent unit ratios L_i=conj(u_i)u_(i+1) with product one and weighted sum zero. The positive coefficient magnitudes |a_i a_(i+1)| lie within ε of m. Exactly as in the preceding quantitative phase theorem,
 |Σ L_i|≤3ε/m<48ε/g²=δ.
Their monic cubic gives |L_i³−1|≤2δ<1/8. Nearest cubic roots ζ_i thus satisfy |L_i−ζ_i|≤2δ (first a nearest distance <1/2 from the product factorization, then the other two distances exceed one). Ideal phases relative the zeroth entry are the products χ_i of at most two ζ's, within 4δ of the actual normalized phases. Set ideal component a'_i=√m u_0 χ_i. The ideal error is bounded by
 |a_i−a'_i|≤ε/√m+4δ<4ε/g+192ε/g²<200ε/g²,
since g≤1/2. All four ideal rows have exact complementary constant norms, and actual and ideal relative first components f_i,f'_i have modulus≤1. Their differences are <800ε/g², so squared masses differ by <1600ε/g². Because 3200ε/g²<g (using ε≤g^6/10^6,g≤1/2), the ideal squared masses remain three distinct values.

The exact cubic phase two-term autocorrelation lemma then applies to f'_i=A ξ_i+B ψ_i, both |A|,|B|>g²/16, all phases μ3 and all three interference ratios distinct. In the linear case the autocorrelation magnitude is ≥3|B|²√3/2>2(g²/16)²=g^4/128; in a nonzero quadratic case it is 3|A B|>g^4/128. But the actual f has zero cyclic autocorrelation by literal quaternionic MU. Differencing the three actual and ideal adjacent products yields
 |cross(f',f')|<4800ε/g²≤(4800/10^6) g^4<g^4/128,
contradiction. This proves (1) uniformly, with no minimum-shape assumption and no assumed support margin.

## 2. Actual intrinsic anchor shape separation

For any actual all-independent quaternionic MU quartet, write its four intrinsic shapes C_A,C_B,C_C,C_D as in the established transported moment theorem. On each face ACB and ACD, actual centered variances are proportional to the anchor shapes: v_A/C_A=v_C/C_C, with common positive face-specific scale. The variance of three actual squared masses in [0,1] is ≤3/4<1 (since Σ x_i²≤Σ x_i=3m, so Σ(x_i−m)²≤3m(1−m)≤3/4). Thus on both faces the squared-magnitude deviations from the mean at anchor A are ≤√v_A≤√(C_A/C_C). Applying (1) to the actual third face ABD gives
               g^12 < 10^12 C_A/C_C.
If h>0 is the literal normalized discriminant scale of that face, its centered cubic discriminant is h³=(∏_{i<j}|h_i−h_j|)^2. Each of the three gaps≤1 and at least one equals g, so h³≤g². Hence
                        C_C/C_A < 10^12 / h^18.       (2)
This restricts the actual fourth anchor shape in terms of the independent third-face discriminant and any chosen anchor inside it. It applies to every choice of distinct A,B,C,D in an actual all-independent quartet, not merely minimal or equal-shape cases. It also shows a necessary degeneration of the opposite face if an anchor shape ratio becomes arbitrarily large. No converse, global boundedness of all nonminimal shapes, or unrestricted MUB6 claim follows.
