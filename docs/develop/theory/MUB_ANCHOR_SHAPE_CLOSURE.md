# Global anchor-shape closure and exclusion of three equally spaced anchors

Use actual pure quaternionic H³ all-independent MU quartet, with the canonical coherent positive-τ labeling and strict profile order from #1639. We derive a finite exact global gate purely on the three edge profiles at a single anchor, and a complete symmetric-shape exclusion: at most two of its four anchor shape parameters can have equally spaced profiles. No common physical complex lift assumed; no unrestricted MUB6 assertion. Prior actual #1647 face inverse plus the new unique reconstruction and trivial projective quaternionic family-stabilizer theorem supply the global symmetry consequence.

## 1. Other-anchor shape moments from a single profile

For a literal independent triple at anchor A, write its ordered component-square profile x=(x0,x1,x2) with x_i in (0,1) distinct. Put m=mean x, k=2m−1, v=sum(x_i−m)^2>0, μ=product(x_i−m), δ=|V(x)|>0. The cubic discriminant of these real centered roots gives δ²=v³/2−27μ². Define intrinsic shape constant C_A=v/δ^(2/3), with C_A≥2^(1/3), equality iff μ=0, i.e. the distinct ordered centered roots are (−s,0,s).

Use exact Fourier coefficients A,B,C,D of #1639 (not basis labels for the following coefficient formulas), and squared moduli a,b,c,d. The differences Δα=a−c, Δβ=b−d obey
 Δα²=m^4−m² v+4m μ−v²/12,
 Δβ²=(1−m)^4−(1−m)² v−4(1−m)μ−v²/12.
Indeed L_i=A ω^i+C ω^(−i) are zero-sum complex triangle side vectors, with squared magnitudes y_i=x_(i+1)x_(i+2). Its doubled area magnitude is |Im(L0 conjugate(L1))|=(sqrt3/2)|a−c| (the mixed terms are real). Thus Heron's polynomial 16 area²=2 sum_(i<j)y_i y_j−sum y_i²=4 S1 S3−S2² where S1=sum x=3m,S2=sum pair x=3m²−v/2,S3=product x=m³−mv/2+μ. Since 16 area²=3Δα², expansion gives the stated formula. Complement profile yields second identity, including degenerate L/M triangles.

By actual anchor inversion, the other two mean offsets are k_B=Δβ−Δα,k_C=Δα+Δβ. Norm identity from #1639 gives
 v_i=(3/2)(1−2T0+k_i²), T0=(1+k²)/2−v/3.
Therefore unordered other-anchor variances satisfy exact sum and squared difference
 v_B+v_C=3(1−k²)^2/8+(1−3k²)v/2+12k μ−v²/2,
 (v_B−v_C)^2=36 Δα²Δβ².
All quantities on right come solely from the actual single-anchor profile x. These formulas hold also if one or both adjacent-product triangles are degenerate.

Now in an actual all-independent quartet, for fixed anchor A, the three incident edge profiles are affinely proportional with positive orientation, hence share C_A; likewise every anchor i has one common C_i. For each face ABC, ABD, ACD let S_BC,S_BD,S_CD be the above sum normalized by that face's δ^(2/3), and G_BC,G_BD,G_CD its squared difference normalized by δ^(4/3). These are explicit from the three actual profiles at A independently. Then necessarily
 C_B=(S_BC+S_BD−S_CD)/2,
 C_C=(S_BC+S_CD−S_BD)/2,
 C_D=(S_BD+S_CD−S_BC)/2,
 each ≥2^(1/3), and
 (S_BD−S_CD)^2=G_BC,
 (S_BC−S_CD)^2=G_BD,
 (S_BC−S_BD)^2=G_CD.
Thus there are three exact scalar shape-closure equations at a fixed anchor, before choosing any residual quaternionic frame phases. This is a necessary gate, not claimed sufficient for global quartet or physical complex lifts.

## 2. Faces containing two equally spaced anchors

If anchor A is equally spaced, μ=0. Suppose B in same triple also equally spaced, so both have shape constant 2^(1/3). Their δ intrinsic same, hence v_B=v_A=v and k_B²=k². Since k_B² equals (Δβ−Δα)² (sign choices of Δ arbitrary), we have
 [k²−Δα²−Δβ²]^2−4Δα²Δβ²=0.
But direct exact polynomial with μ=0 gives that expression =4v² k²/3. Since v>0, k=0, hence k_B=0 and m=1/2. Then Δα²=Δβ²=Δ²=1/16−v/4−v²/12≥0; k_C²=4Δ² and
 v_C/v=1+6Δ²/v=3/(8v)−1/2−v/2.
This last function is strictly decreasing on v>0 (derivative −3/(8v²)−1/2<0), so a specified third-anchor C_C fixes v uniquely, using C_C/C_A=v_C/v. It thereby fixes δ,τ>0,T0, and absolute k_C. If third anchor also equally spaced, v_C=v, so Δ²=0 and necessarily v=(2sqrt3−3)/2 (unique positive root), all k=0. Thus a face with three equally spaced anchors has a universal moment tuple, and a face with two equally spaced anchors has zero means at both and all remaining moments determined by third shape except the sign of its mean.

## 3. A hypothetical all-independent quartet cannot have three equally spaced anchors

Assume A,B,C equally spaced (D arbitrary). Then ABC has the universal moment tuple from section2, hence is invariant under every permutation of these three basis identities. The three other faces containing D each have two equally spaced anchors and the same third shape C_D. Therefore their v at the equally spaced anchors must be the same unique value by strict monotonicity; their common positive τ, T0, zero means at those two anchors, and absolute k_D are identical. Only the sign of k_D may differ between these faces. Among the three signs at least two coincide (possibly all zero). Swapping the two appropriate identities among A,B,C interchanges these equal-data faces and fixes the remaining face containing D; ABC is unchanged. This nontrivial transposition preserves the entire canonical oriented four-face moment table, with all τ positive. By the new exact unique global reconstruction theorem, identical moment tables imply equivalent actual quaternionic quartets, so this permutation would be an actual quaternionic unitary family symmetry. But the independently reviewed complete projective family-stabilizer theorem forbids any nontrivial symmetry in the all-independent case. Contradiction.

Hence any hypothetical all-independent actual quaternionic quartet has **at most two** anchors with equally spaced incident profiles. This excludes every configuration in this shape class without assuming any common geometric symmetry, no condition on equality of face scales/means beyond those derived, and no numerical approximation. It is not a claim excluding the general asymmetric interior.

Companion exact replay checks both Heron moment expansions, sum/difference formulas, minimal-shape square factor and universal positive root, plus the finite sign-pattern symmetry argument. The proof relies on actual inverse/stabilizer theorems, not the replay alone.
