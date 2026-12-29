# RT explicit universal heterogeneity gap for arbitrary reciprocal radial levels

Scope: actual ordinary CP-rank-gap positive-price finite recovery row, rank-two PSD normalized Gram C−J, no bidirectional active distinct pair, positive-price zero and pair-only zero contacts (in CP-gap scope every positive-price zero obeys this by #1571/#1599). Reciprocal antipodal features, at least three distinct axes, hence m>=7 by actual 3–6 axis exclusions. Do NOT assume exactly two radial levels. Put A=max nonzero normalized squared radius. Reciprocity gives all squared normalized radii in [1/A,A], with A>=1. We prove A>501/500, yielding an explicit numerical absolute heterogeneity gap max_i | ||w_i||²/delta−1 |>1/500. This strengthens #1657 nonconstructive absolute gap for arbitrary levels, not only exact two-level.

Suppose A<=501/500. The finite cluster and moment proof in the sealed complete two-level closure uses only the normalized radius bounds [1/A,A], the actual physical t>=109/114, and duplicate horizontal projection bound <1/40; we establish the latter two without any restriction on the number or multiplicity of levels.

## 1. Minimum-price-source physical cap, arbitrary reciprocal pairs

Choose one actual label per sign of each projective axis and fixed positive-price zero. Each selected axis has normalized radii r and 1/r with r>=1 (choose either high sign if r=1). A minimum W selected label is source of every strict contact with other selected labels; floor pairs contribute B=0. If zero, its source cap gives (4m+1)delta<=1. Otherwise let source radius p, and consider another axis with selected radii r,1/r and signed directional cosine z to its r direction. The two normalized dots are p r z and −p z/r, hence sum p(r−1/r)z. If z>=0 it is nonnegative. If z<0, the actual floor p r z>=−1 gives sum >=−(1−1/r²)>=−(1−1/A)>=−2/5. Thus exactly the previous minimum-source proof applies: active B sum for each other axis >=(16/5)delta, own B>=delta(1+1/A)>=8delta/5, fixed zero contact >=2delta. Since m>=7 and all integer coefficients >=1, delta<=5/114 and t>=109/114. No assumption on common discrete levels has been used.

## 2. General duplicate horizontal projection without common radius levels

Consider a true atom containing a distinct actual duplicate pair on a signed ray, whose normalized squared radius is D∈[1/A,A]. The actual #1619 duplicate theorem gives two other nonzero distinct-axis companion rays with equal dot to the repeated normalized feature, strictly negative -h, h>0. Their actual endpoint-middle coefficients are C_du=1−delta h and C_dd=1+delta D. Literal duplicate midpoint identity t C_dd=C_du² yields after expansion and division by delta>0:
 2h=1−D+delta(D+h²).
Cauchy gives h²<=A² independent of companion radius. Hence
 h <= [1−1/A+(5/114)(A+A²)]/2 <= [1−500/501+(5/114)(501/500+(501/500)²)]/2 < 9/200.
Substitute h²<(9/200)² back into the same exact identity:
 h < [1−500/501+(5/114)(501/500+(9/200)²)]/2 < 3/125.
The normalized horizontal projection of either companion along the unit repeated direction is −h/sqrt(D), absolute strictly less than (3/125)/(999/1000)<1/40 because sqrt(D)>=sqrt(500/501)>999/1000. Their vertical coordinates are nonzero and opposite signs from strict positive atom balance (otherwise both vertical coordinates zero or same strict sign, contradicting the two companions' distinct axes). Their absolute vertical heights exceed 499/500 since each squared radius >=1/A. This establishes the same uniform duplicate bound as in exact two-level proof, with no use of high-high companion equality.

## 3. Apply complete finite cluster and side proof without level-count assumption

Sections 1–5 of `RT_COMPLETE_TWO_LEVEL_CLOSURE.md` after its initial parameter input use only:
* radii in (999/1000,1001/1000), squared radii in [1/A,A];
* t>=109/114;
* actual positive distinct-ray four-atom order/support, actual reciprocal partner existence, zero law and side-axis balance;
* the duplicate projection bound and distinct companion axes;
* opposite-sign side mass ratio <=A (since on any axis reciprocal magnitudes have ratio <=A, summing over axes preserves it).
The general signed acute-pair horizontal quadratic there keeps arbitrary endpoint radii r1,r2 and arbitrary middle squared radii B,C in the common interval, not only discrete a,1/a. Its exact angle exclusion for any cos gamma>=1/4, two projective clusters, opposite intermediate signs, and uniform projection sum (z_a+z_b)<=z_x/19,z_y/19 thus apply unchanged. For all duplicates replace its earlier special midpoint radius proof by Section 2 above; the other order/support properties still follow from actual #1619. The literal moment coefficient remains kappa=1/18 and side comparison rho=A<=501/500. The finite #1657 side contradiction then gives at most three axes per strict price side, total at most six. This contradicts m>=7 under these same hypotheses. Therefore A>501/500 as claimed. No numerical approximation, limit argument or radius multiplicity restriction is used. This does not close arbitrary A>501/500 or unrestricted RT.
