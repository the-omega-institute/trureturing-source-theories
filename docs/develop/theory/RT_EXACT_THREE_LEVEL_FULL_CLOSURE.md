# Complete finite exact-three-level exclusion, both occupied sides, without m9 enumeration

Dec30 2026. Actual rank-two PSD no-lock positive-price CP-gap recovery row with reciprocal singleton rays, a positive-price zero, pair-only zero-containing true atoms, exactly THREE normalized nonzero squared radii {1/a,1,a}, a>1, m≥9 projective axes, k≥2. Actual side-collapse theorem makes all nonzero on one side of all positive-price zeros. Earlier #1730 gives a<7/3, #1768 m≥9, #1724 singleton. This theorem eliminates the whole exact-three-level class for every admissible finite t. No assertion about arbitrary ≥4 radial levels, nozero, lock, higher rank or unrestricted RT.

This is a short combination of prior **pure geometry** and new arbitrary-level near-isotropy bound, not a reuse of integer ABOVE balance on BELOW. No reliance on new m9 census or its independent status. Earlier full ABOVE proof independent. Key stronger scalar threshold below now follows immediately from physical all-axis cap.

## 1. Uniform scalar inputs on either side
The new arbitrary-level near-isotropy theorem `RT_SINGLETON_ARBITRARY_LEVEL_NEAR_ISOTROPY_134.md` (actual proof exact 5-dimensional interval cover + maximal reciprocal-axis argument) implies a>67/50. Its hypotheses are exactly present here: singleton, one side, arbitrary reciprocal radii range [1/a,a], m≥9,k≥2. That theorem has no side-specific integer branch assumption.

Use actual min-source cap (P) from below-wedge proof. With ε=a−1,δ=1−t,
 δ < 1 / [(2k(m−1)+1)(1+1/a)+2k] ≤1/[33(1+1/a)+4].
Since a<7/3, denominator >33·10/7+4=358/7>50. Thus δ<1/50,t>49/50. Also for a>67/50,
 ε[33(1+1/a)+4] =33(a−1/a)+4(a−1)
 >33(67/50−50/67)+4(17/50)>19
 (strict rational check, monotone in a). Hence δ<ε/19<ε/16. Crucially 16/19<211/250 (4000<4009). This is enough for ALL angular and perpendicular-charge arguments below. The older below wedge δ≥ε/23 and k-specific ceiling not needed.

## 2. All possible high counts except H=3 disappear by side-independent geometry
Let H number of nonunit projective axes, exactly one high ray squared radius a per axis, with reciprocal low sign squared radius 1/a. Thus H≥1; unit axes have both signs radius1.
Use directly the previously established finite high angular separation proof `RT_ABOVE_FINITE_HIGH_ANGULAR_GAP.md (#1801)`, §1. Its first line obtains δ<ε/16 from ABOVE integer arithmetic; all subsequent steps are pure true-support geometry using ONLY δ<ε/16,t>49/50,a<7/3. Our §1 supplies these on either side. Thus if H≥2 all distinct high signed angular minor distances strictly >π/3. Section2 of that same proof gives H=4⇒a<4/3 and H=3⇒a≤2, solely angular floor. We make no ABOVE-side assumption to apply these.

H≥6 impossible by pigeonhole on high oriented circle length2π (minimum consecutive gap≤2π/H≤π/3). H=5: all five consecutive angular gaps>π/3, so any two consecutive sum<π (other three >π); at least one sum≥4π/5 by average. Actual floor a cos(angle)≥−1 then gives a≤1/cos(π/5)<5/4 (cos(π/5)=(1+√5)/4>4/5). This is exact same H5 subcase as earlier high-count theorem §2 but no δ<ε/40 requirement. H=4 implies a<4/3, as above. Both H4/H5 contradict a>67/50>4/3>5/4.

H=1: exact high-unit adjacent contact theorem `RT_ABOVE_HIGH_UNIT_ADJACENT_NONUNIT_MIDDLE.md (#1795)` §§1–3 proves with other three unit radii a≤t^-4; actual δ<1/50 yields a−1<5δ, impossible since δ<ε/19. All angular neighbors of sole high must unit, so its required four-distinct true support has all other radii unit (its own low partner forbidden). H1 eliminated.

H=2: exact previous H2 proof `RT_ABOVE_TWO_HIGH_AXIS_COMPLETE_EXCLUSION.md (#1807)` §§1–4, which uses positive-high-high-nonunit-middle proof and high-unit adjacent theorem. Their inequalities after initial ABOVE cap use solely δ<ε/16,t>49/50 (or weaker). High-high acute impossible with only unit middles; orthogonal/obtuse case uses exact angular sectors, no source mass. All chosen unit reps lie in acute arc; close unit pair and its reciprocal force respectively two low and two high middles; reciprocal endpoint equation subtraction δ a x²=1−tz+δ s²>δ contradicts low ||X||²=1/a. Thus H2 eliminated on either side by §1 scalar cap. No new n-axis or π-axis arithmetic invoked.

Only H=3 remains; a≤2, and at least m−3≥6 unit axes.

## 3. Final perpendicular charges using weaker δ/ε threshold
Use previous actual unit separation theorem `RT_ABOVE_FINITE_UNIT_SEPARATION.md (#1802)`: under high pair strict >π/3, δ<ε/16,t>49/50 and a≤2 it proves every pair of distinct unit projective axes has s=sin(γ/2)>ε/16, by exact discrete middle product and reflected-contact uniqueness. No integer branch input after initial scalar cap. Our geometry qualifies.
Previous short mixed gap theorem `RT_ABOVE_SHORT_MIXED_GAP_PERPENDICULAR_CHARGE.md (#1809)` §§1–2 similarly uses δ<ε/16,t>49/50 and a<7/3 only: every short (γ≤π/3) unit-nonunit adjacent projective gap has perpendicular open translate with two distinct actual middle axes (select high sign). Both proofs transfer as in established below-wedge §2; no change to actual support.

For a short unit-unit gap use exact §1 of `RT_EXACT_THREE_LEVEL_ABOVE_ALL_FINITE_COMPLETE.md (#1810)`. Midpoint horizontal equation f(x)=δ x²+2c x=−δ+(δ r²−2t)s² on actual strictly negative consecutive first middle, root negative; f strictly increasing. At sign-flip threshold −sr, RHS−f(−sr)=2s(cr−ts)−δ. For s≤1/4, r≥1/√2>7/10,c>24/25, so 2(cr−ts)>211/250, and OUR strengthened side-independent cap gives δ/s<16/19<211/250. For s≥1/4, c>43/50,r>7/10, t s≤1/2, so 2s(cr−ts)>51/1000>δ. Thus sign flip strict exactly as prior final ABOVE proof: middle X and Y both lie in perpendicular translate of original open projective gap by actual #1637 angular sectors. Two distinct actual axes for each short unit-unit gap; no n/π input.

Let B≥1 be nonunit cyclic block count, H=3. Unit-touch gaps number m−H+B; at most2 long >π/3. Each other short unit-touch gap charges two actual axes in its perpendicular open translated interval. Distinct original open intervals and bijective perpendicular rotation make charged axes distinct globally. Thus 2(m−H+B−2)≤m⇒m≤2H−2B+4≤8, contradiction m≥9.

This closes entire actual exact-three-level class on EITHER price side for every finite t, including k2,m9, using only prior m≥9 (not the additional m9 census). Main additional ingredient absolute a>1.34 under actual singleton one-side from exact finite continuum cover. Earlier k3/m12/m10 partial BELOW reductions are subsumed as far as this class is concerned. They are not separate independent KPI solutions. No ≥4 radial-level exclusion or unrestricted RT result claimed. Tiny exact companion checks cutoff and charge constants; constituent exact geometry/replay as referenced. No compiler or remote.
