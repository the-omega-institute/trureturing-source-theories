# Full rationalization of width-three rank-two panels with three orthogonal kernel lines

## Theorem
Let M be rational and M_ij=Tr(X_i X_j) for actual real symmetric PSD width-three matrices. Ignore zero factors. Suppose all nonzero singular factors have rank2 and their kernel lines lie in a set of three mutually orthogonal lines (any number of observed panels at each kernel). The full Gram, including arbitrary additional positive-definite panels, admits a finite rational symmetric PSD Gram factorization of width at most48. Moreover in the first-order stressed case, the squares of BOTH positive diagonal entries of EVERY rank-two observed panel in the common orthogonal kernel coordinates are rational, and the offdiagonal Gram within each kernel group is rational. This latter arithmetic conclusion is proved only for a stressed representation. No rational traces are assumed.

This eliminates the entire orthogonal-three-kernel exceptional locus of the new stress alternative (RT_CPSD_KERNEL_STRESS_FOUR_LINES.md), not only the stress-free cases. The actual protected #2260 RT_LOCAL_COMMON_PLANE_RATIONALIZATION.md supplies local anchored extension; #2249 Jordan cubic and calibrated/observed-kernel theorems need other assumptions. Prior targeted primary screening in the stress dossier credited Laurent–Piovesan, Burgdorf et al. rational approximation, Prakash et al. Gram-Lorentz and asymmetric PSD-rank uniqueness; no matching stress-implied rational diagonal-square result found. No separate public open-problem KPI or historical priority claim.

## 1. Reduce to a stressed orthogonal triple
If there is no PSD-kernel stress at this specified representation, the previously proved alternative and strict-PD rational isometric descent gives width≤12. This covers fewer than three kernel lines automatically. Otherwise the three orthogonal groups must all be active, with PSD-kernel weights λ_{g,i}≥0, at least one positive per group, such that the grouped sums A_g of λ-weighted X in group g are diagonal in these common axes, and each shared-axis diagonal agrees in the two groups containing that axis. Explicitly this is exactly the orthogonal-triple stress identity A_g=Σ_{h≠g} C_gh P_h with C_gh=C_hg>0 proved in the stress dossier. The proof below uses these weights, not necessarily rational, and does not assume every label has positive weight.

Index the three kernel groups cyclically by g=0,1,2, and call the axes shared by consecutive groups the three physical coordinate axes. Each group g contains the two axes it shares with groups g−1 and g+1. Relative to the ordered first (incoming/shared with g−1), second (outgoing/shared with g+1) axes, its panel i is
 [[a_g α_{g,i}, c_{g,i}],
  [c_{g,i}, b_g β_{g,i}]]
on its support, where a_g,b_g>0 are the two diagonal entries of a fixed reference panel in group g, all α,β>0, and reference α=β=1. Each is positive definite on its support (rank2). Every diagonal ratio is rational: the inner product with the reference panel in the other group that shares the corresponding axis is the product of those two positive diagonal entries, as no other coordinate or offdiagonal entry is shared. Dividing by the inner product of the two reference panels gives the ratio. Put w_g=b_g a_{g+1}>0 rational, computed by the same reference pair.
Write A=a_g², B=b_g² temporarily in one group, α,β,c as finite column vectors of its label coordinates. The literal within-group rational Gram is
 M_g = A αα^T + B ββ^T + 2 cc^T.       (1)
The stress implies Σ_i λ_{g,i} c_{g,i}=0 and
 b_g lβ_g = a_{g+1} lα_{g+1},          (2)
where lα_g=Σ_i λ_{g,i}α_{g,i}>0, lβ_g=Σ_i λ_{g,i}β_{g,i}>0.
All A,B are positive and satisfy B_g A_{g+1}=w_g².

## 2. Exact classification of one group's norm tradeoff
We show each stressed group is either FIXED (both A,B rational), or its actual values obey B=F(A) with F a rational linear-fractional function, differentiable near the actual point, positive, strictly decreasing, and
 −F'(A)=(lα_g/lβ_g)^2.                (3)

### Independent diagonal ratio vectors.
If α,β are independent and c=0, rationality of A,B follows directly by applying rational dual coordinate vectors to (1). If c is outside span_R{α,β}, choose a rational z orthogonal to α,β with c·z≠0 (the rational complement spans the real complement). Then M_g z=2c(c·z), and
 cc^T=(M_g z)(M_g z)^T/(2 z^T M_g z)
is rational, since z^T M_g z=2(c·z)^2>0. Subtracting 2cc^T in (1) again recovers A and B rational by independent rational dual vectors. These cases are FIXED.

In the remaining case, c=uα+vβ nonzero. The stress cancellation u lα_g+v lβ_g=0 and strict positivity of both l's imply u,v both nonzero, of opposite signs. In the rational independent column basis (α,β), equation (1) recovers the rational symmetric 2×2 coefficient matrix
 K=[[A+2u², 2uv],[2uv,B+2v²]].
Indeed a rational left inverse of [α β] exists. Thus the actual A<K11 and positive B satisfy
 F(x)=K22−K12²/(K11−x),     B=F(A).
Here K12≠0, K11,K22>0 rational. In the interval x<K11 with F(x)>0 this is positive and strictly decreasing. Since K11−A=2u², we have −F'(A)=K12²/(K11−A)^2=v²/u²=(lα_g/lβ_g)^2. This is the claimed tradeoff.

### Dependent diagonal ratio vectors.
Because both have reference component1 and all positive, dependence means α=β. If c is parallel to α then stress gives c=0. Otherwise c lies outside span{α}; use the same rational z argument with α alone to extract rational cc^T. In both cases (1) shows A+B=K>0 rational. Thus F(x)=K−x and (3) holds because lα=lβ. This includes groups with only one observed panel and offdiagonal0.

## 3. Cyclic stress forces rational squared values
If at least one group is FIXED, both its A and B are rational. Follow the oriented cycle with A_{g+1}=w_g²/B_g rational. At each next group its B is already rational if FIXED, or is F(A) rational because the actual denominator nonzero. This proves all six A,B rational.

Otherwise every group has the explicit tradeoff F_g from §2. Set T_g(x)=w_g²/F_g(x). This is a rational Möbius function on an open interval about the actual A_g and A_{g+1}=T_g(A_g). It is strictly increasing and strictly convex: in the affine case
 T'=w_g²/(K−x)^2,   T''=2w_g²/(K−x)^3>0;
in the independent-vector case write D_g(x)=K22(K11−x)−K12²=(K11−x)F(x)>0. Then
 T=w_g²(K11−x)/D_g(x),
 T'=w_g² K12²/D_g(x)^2>0,
 T''=2w_g² K12² K22/D_g(x)^3>0.
All expressions have rational coefficients and denominators nonzero at the actual point. Their composition T=T_2∘T_1∘T_0 is a rational Möbius map with T(A_0)=A_0, differentiable on a common open interval about A_0 (take sufficiently small interval so intermediate arguments stay in their positive domains). It is strictly convex there, since the composition of strictly increasing positive-curvature functions has positive second derivative.

By (3), T'_g(A_g)= (A_{g+1}/B_g)(lα_g/lβ_g)^2. Multiplying (2) cyclically yields (∏B_g/∏A_g)=(∏lα_g/lβ_g)^2. The chain derivative T'(A_0) is exactly1. Write T(x)=(p x+q)/(r x+s) with rational coefficients; its denominator nonzero at A_0 by the Mobius composition (the matrices for the maps each have nonzero determinant and the actual individual denominators nonzero). Strict convexity excludes T being the identity on that interval. The polynomial
 P(x)=x(r x+s)−(p x+q)
has degree≤2, is not identically zero, and P(A_0)=P'(A_0)=0, the derivative identity following by differentiating (r x+s)(x−T(x)) on the interval. Hence P is quadratic with nonzero leading coefficient r; its double root is A_0=−(s−p)/(2r), rational. Therefore every A_g rational via the T_g, and every B_g rational via F_g. This also proves the strong rationality conclusion for all stressed groups, including cases with multiple weights zero. Every actual diagonal entry is a rational positive ratio times a_g or b_g, so its square rational. Equation (1) now gives cc^T rational for each group.

## 4. Local exact rationalization and extension to all PD labels
The three groups give the full singular Gram. For each physical shared axis, the two reference diagonal values d,d'>0 have d²,(d')²,dd' rational. Their ratio d'/d=(dd')/d² is rational positive. Choose a positive rational 4-vector u of exact squared norm d², arbitrarily close to the constant real vector (d/2,…,d/2), by four-square rational point and stereographic sphere density. Assign (d'/d)u to the other reference, and multiply by each panel's rational diagonal ratio. All diagonal Gram components, within each group and across neighbors, are exactly preserved; assigned vectors stay arbitrarily close to the corresponding repeated uniform diagonals. There are precisely three such independent constructions, one per coordinate axis.

For each group's offdiagonal vector c, cc^T is rational rank≤1. If c=0 use zero. Otherwise choose a nonzero component c_j, with c_j² rational positive and ratios c_i/c_j rational. Take a rational 4-vector of exact squared norm c_j² arbitrarily close to (c_j/2,…,c_j/2), using rational sphere density (negative target sign is allowed); assign rational multiples c_i/c_j to all labels. This preserves the entire offdiagonal Gram, including its factor2 in trace. Offdiagonal entries for different kernel groups occur on different physical edges and never overlap.

For each h=1,…,4 assemble these assigned coordinates into a literal rational 3×3 symmetric matrix for each singular label with the same zero kernel axis as before. For sufficiently close rational spheres, its 2×2 support block is strictly PD (the original support is PD and the target here is the block divided by2). Therefore the direct sum of the four copies has width12, PSD, and exact Gram M restricted to singular labels. It is arbitrarily close to diag_4(X_i)/2 in the ORIGINAL kernel coordinates, a common real basis for all labels; no rationality of that actual basis is claimed. This is precisely the local anchored lift required by actual #2260, with D=4, P=I_12, N=12. Since exact Gram preserves all rational linear relations, it defines an isometry on the rational singular span. Apply the fourfold rational complement/orthogonal-reflection extension to all full-rank observed panels in the given width3 realization, which need not preserve any of the axes. It yields rational width≤48 with exact full Gram. Zero factors restored. In the absence of nonsingular labels, width12 already suffices.

This proves the stated complete orthogonal-three-kernel case, whether stressed or not. It does not apply to a four-line original family merely because one stress uses three of its lines: the fourth singular group is not full-rank and cannot be included by the PD extension lemma. No unrestricted width3 rationality claim.

## 5. Exact controls
Independent mathematical audit and separate exact replay PASS.
Companion tests rational Möbius composition, derivative and repeated root in a noncommuting stress example, verifies group Gram coefficients, actual weighted diagonal/offdiagonal cancellation, positive curvature and exact rational diagonal-square readout. Tests both affine and fractional-linear branches, and a mixed fixed/tradeoff case. The universal proof above is not inferred from finite controls.
