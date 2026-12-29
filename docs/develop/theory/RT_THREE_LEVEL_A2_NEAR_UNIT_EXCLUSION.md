# Uniform t-gap for exact three-level reciprocal CP-gap rows with a≥2

Dec30 2026. Preregister dec30-rt-three-level-a2-near-unit-exclusion-prereg.md. Uses earlier protected #1730 finite cutoff a≥7/3, #1724 singleton, #1684 physical cap, actual #1599/#1632/#1637/#1634, and the two new near-unit proofs dec30-rt-three-level-near-unit-high-count-proof.md and dec30-rt-three-level-near-unit-angular-separation-proof.md. Conditional on these exact proved prerequisites. No full finite a≥2 closure or unrestricted RT.

## Statement

For actual positive-price ordinary CP-rank-gap reciprocal rank-two PSD nonlocked rows with positive-price zero and pair-only zero contacts, exactly three nonzero squared normalized radial levels {1/a,1,a}, and a≥2, there exists absolute η>0 with δ=1−t≥η. Since a≥7/3 already impossible, this is a new uniform t=1 separation on the remaining a∈[2,7/3). No explicit η; not asserting existence at other t.

## 1. Band count and common unit directions

Assume sequence δ_j→0 in this scope. By preceding results, for sufficiently large j all high angular separations strictly >π/3 and all projective axis distances uniformly ≥α>0. All nonzero signed rays singleton. Fix any actual unit direction U as horizontal in each row. Paired unit signs enforce |x|≤1 for high vectors of squared norm a, so highs lie in two bands around perpendicular to U, each width w=2 arcsin(1/√a)≤π/2. If all highs one band, H≤2 because three need span>2π/3. Reflect to upper band.

If both bands occupied, each opposite-band pair floor forces x_P x_Q≥a−2≥0. Equality zero impossible: one x=0 gives |y|=√a and other |y|≥√(a−1), so dot≤−√(a(a−1))<−1 at a≥2. Thus all highs have same strict sign of x; in each band they occupy a half-band width≤π/4, so at most one high in each by strict >π/3 gap. Hence H=2, opposite highs.

As in prior large-radius theorem, take geometric upper representatives of high projective axes (negate lower actual high only as direction, not changing actual carrier). Their angles φ lie in [π/2−β,π/2+β], β=w/2. All unit projective axes satisfy intervals I_P=[φ_P−π/2−β,φ_P−π/2+β] modπ, all contain0. When span of centers<π−w, intersection lifts uniquely to I=∩I_P: other translates do not intersect first interval since largest center separation <π−w. This holds automatically w<π/2, or w=π/2 and span<w. Exceptional w=π/2 and span=w means extreme two intervals have centers separated π/2 on projective circle lengthπ; their intersection consists exactly of two endpoints (two unit axes max). H≤2 then m≤4, excluded. Thus all unit axes uniquely represented in I width w−span≤π/2. Every actual upper(high)/lower(low) perpendicular sign persists relative to any direction of I (angles between upper geometric high and θ in I lie in [π/2−β,π/2+β]). In two-band case upper and lower actual highs have opposite perpendicular signs relative all such θ. Same-band H2 gives span>π/3 and hence I width<π/6.

## 2. No unit middle on any close pair in this degeneration

Let g0=2 arcsin(1/5)>2/5; consider all unit representative pairs in I with angle γ≤g0, sine half-gap s≤1/5. Use previous exact large-radius proof §3, its outer four argument with a<7/3<20 and t>14/15: difference ≤2√a s<9/5<ℓ_AB≥48/25, opposing-cone triangle sum <8/5+16/(25·14)<48/25. Thus every true contact outer four, middles opposite vertical signs and horizontal coordinate strictly negative in midpoint chart, via exact
 δ x²+2c x=−δ+(δD−2t)s²
with c=cos(γ/2), D middle squared radius. These parts do NOT require its prior a≥7/3 unit-middle argument. Low-low remains excluded: equal D=1/a gives identical x, opposite equal heights so gain difference≤2s/√a≤2/(5√2)<1/3, while middle ℓ≥1−1/a≥1/2.

Suppose a unit middle could occur along infinitely many rows for a close pair, choose such pair and actual atom per row. Uniform axis separation gives γ≥α>0, hence limiting s>0 after subsequence, c≥√(24/25). Exact horizontal identity tends to x=−s²/c since δ_j→0 and bounded middle coordinates. But ANY unit projective axis representative lies in I length≤π/2, and midpoint of A,B is at distance at least γ/2 from each end of I. Therefore angle from midpoint to any such unit representative has magnitude ≤π/2−γ/2, so absolute horizontal projection of its actual feature (either sign) ≥sin(γ/2)=s. This bound passes to limit. Yet |x|=s²/c<s because 0<s≤1/5<c. Contradiction. Therefore eventually every close unit pair has all true middles nonunit; the argument is uniform over pairs in each row (otherwise select violating subsequence). Applies also to both-antipodal pair in opposite arc −I since same projection bound and gap.

## 3. Force contradiction by finite pair counting and antipodes

Same-band: close unit atom must have one high P, one low −Q/a (opposite perpendicular signs), distinct axes by actual paired-axis exclusion. Negative horizontal dots force P·M<0,Q·M>0 relative midpoint M∈I, so φ_P>φ_Q. Thus at most one assignment of high vs low orientation per unordered high-axis pair. Its ordered equations A·(Y−qX)=B·(X−qY)=(q−1)/δ for X=P,Y=−Q/a,q=C_XY/t>1 give two affine lines. On I these scalar functions strictly decrease/increase respectively, since P and Q perpendicular components positive relative every θ of I; swapping ordered middles merely swaps endpoint lines. Exactly earlier §4 injection: every unordered close unit pair maps to an unordered high-axis pair, at most one for each.

If H=1, at least six units in I width≤π/2⇒ some consecutive gap≤π/10<g0 (using sin π/20<π/20<1/5). One close pair needs two distinct high axes, impossible. If H=2, at least five units, I width<π/6. At least two of first four consecutive unit gaps close, for otherwise ≥3 gaps>g0, total>6/5>π/6. But only one high pair, contradiction by injectivity.

Opposite-band H=2: at least five units in I width≤π/2⇒ some gap≤π/8<g0 (sin π/16<π/16<1/5). A close unit pair's middles cannot be high-low distinct axes (their perpendicular signs are same), nor same axis (paired-axis rigidity), nor both low or any unit by Section2. Hence both highs middle and strictly negative projection along unit midpoint M. For actual antipodal endpoint pair −A,−B all close conditions hold at −M. Both highs now strictly positive midpoint projection, impossible middle by exact quadratic sign. Only lows remain, contradictory low-low exclusion.

All possibilities contradicted for sufficiently small δ along sequence. Thus no δ→0 sequence with a≥2; uniform η>0 follows by contradiction. This closes only the near-unit regime of stated radius range; the finite positive δ interval and a<2 remain open.
