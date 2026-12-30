# Small-side price-order obstruction for actual reciprocal singleton rows

Dec31 2026. Preregister dec31-rt-singleton-small-side-obstruction-prereg.md. Direct extension of exact price-interval overlap theorem dec31-rt-singleton-price-interval-overlap-proof.md, actual #1599/#1632/#1637/#1634 signed reciprocity, atom arity and strict gauge-consecutive negativity, #1724 singleton and #1752 exact three-level positive-zero class. No general m7 closure or unrestricted RT.

## Statement

In actual finite positive-price reciprocal rank-two PSD no-bidirectional-active ordinary CP-gap row with positive-price zero, pair-only zero contacts, singleton rays and m≥3 axes, every occupied strict price side of a pair-only zero contains at least FOUR distinct axes. If additionally exact three normalized squared levels {1/a,1,a} with a≥15/14 (prior a<7/3), every occupied side contains at least FIVE axes. Thus on the remaining exact three-level class, if m=7 both sides cannot be occupied; if a≥15/14 and m≤9 all nonzero axes lie entirely on one side. The stronger previous multiple-zero separation makes this also apply relative to whole zero-price block. No full classification of one-side rows, nor m≥10 split-side rows.

## 1. Actual within-side ordered path necessity

Fix positive-price zero and one side. Both reciprocal singleton labels of each axis lie wholly on that side (#1599). Consider any two labels on distinct axes of that side with strictly positive normalized feature dot. Actual strict contact forces genuine true atom containing both, with no paired axes (by nonorthogonality), zeros removed, three or four distinct nonzero rays (no duplicates). Actual W order up to reversal and tie extension is gauge order; every gauge-consecutive pair in residual balanced support has strictly negative dot (#1637). Thus selected positive pair cannot be consecutive, so there must be an ordered path between them of either one or two intervening labels on DISTINCT third axes (and different from both endpoint axes), every consecutive dot strictly negative. All intervening W between selected endpoints are on SAME side (strict endpoint comparisons and actual orders). Any outside-side label must lie beyond the endpoint interval; irrelevant to this necessary path. This statement uses only positive pairs, never assumes orthogonal pair cannot coexist with paired axes. Ties of other labels harmless: any fixed total order extending W also orders equal-W labels weakly by gauge; actual true atom admits this order. Moreover if two actual negative inner gains form triangle with positive outer pair, neither can be floor (otherwise outer equals other<1), so mandatory such triangle middle lies strictly between prices.

## 2. At least four axes on an occupied side (analytic)

Every axis has some nonorthogonal neighbor in rank2,m≥3; new overlap theorem requires another same-side axis with negative oriented dot witness. Thus side with one axis impossible, or two wholly orthogonal axes impossible. For side with exactly two nonorthogonal axes pick positive cross signed pair; it has no third distinct axis on same side for path, contradiction.

If side exactly three axes and some orthogonal pair a,b, choose positive cross pair on a,c (third axis nonorthogonal to a since distinct b already perpendicular); sole possible intervening same-side label is sign of b, perpendicular to a, cannot have negative consecutive dot. If no orthogonal pair, choose arbitrary representatives, product of three pairwise dot signs is flip-invariant. If product negative, orient any pair A,B positively (choose signs); their dots to third axis then always opposite signs, so no signed third label can be negative to both, contradiction. If product positive, orient all three pairwise positive. Any positive same-sign pair then requires sole third-axis label of opposite sign to have strictly between endpoint prices. In particular every negative oriented label lies strictly between the extremes of positive prices, by choosing the other two positive labels as endpoints, and vice versa all positives lie strictly between negative extremes. Contradiction. Thus at least4.

## 3. Four-side sign-order census, only two acute patterns

In side of four axes, classify orientations modulo relabel and sign flips. Orthogonality graph of distinct planar axes is matching (an axis has only one perpendicular axis). No edges: normalize axis0 dot positive to each other, remaining three signs ± ⇒8 panels. One edge: label0,1 orthogonal, choose axis2 nonorthogonal to all and normalize its dots positive; remaining two signs ± ⇒4 panels. Two edges: label01 and23 orthogonal, normalize signs 02,03,12 positive by sign switches along this tree, remaining13 ± ⇒2 panels. Thus exactly14 combinatorial sign panels, including some potentially not geometrically realizable (safe relaxation).

For each, exhaust all8! total signed price orders, and for EVERY positive cross-axis pair require path between positions as in §1. Enumerate every intervening label on other axis for one-step middle, or two in order on distinct other axes, test strict negative consecutive dot signs. Do not constrain orthogonal pairs as positive. Exact companion verifies only panel where all four chosen representatives have all mutual POSITIVE dots survives, with precisely96 orders. Such oriented rays fit an open angular sector of width <π/2 (pairwise acute; choose one reference and put others within ±π/2; extreme difference<π/2 by mutual positivity). The two possible canonical patterns, after relabeling axes by first appearance and global sign flip to start +, are:
 I: A+, B−, C+, A−, D+, C−, B+, D−;
 II: A+, B−, C+, D−, B+, A−, D+, C−.
There are exactly48 orders of each (24 axis permutations ×2 global signs). Overlap negative-neighbor condition is also verified on survivors, but not necessary to narrow census. All actual orders are covered; ties completed arbitrarily as above.

In either pattern the signs alternate along price order. Every pair at distance TWO positions is on distinct axes and same orientation sign, hence positive dot. The only intervening price label is the actual label at intermediate position, so a true contact must contain it: otherwise endpoints gauge-consecutive positive. Thus EVERY consecutive triple has exact ordered triangle t C_ik=C_ij C_jk for endpoints separated by two positions. This is mandatory, not an assumption all three labels form an entire atom. Both inner coefficients negative and strictly above floor, as noted. Gauge order may be decreasing or increasing price; triangle invariant under reversal.

## 4. Antipodal four-chain identity forces unit span-three axes

Suppose four consecutive positions are A,X,Y,A′, with A′ reciprocal to A, and alternating orientations (first/third same acute sector, second/fourth opposite). Let D=||A||², p=−A·X>0, q=A·Y>0. Reciprocal A′=−A/D gives
 C_AX=1−δp, C_AY=1+δq,
 C_XA′=1+δp/D, C_YA′=1−δq/D.
Mandatory overlapping triangles t C_AY=C_AX C_XY and t C_XA′=C_XY C_YA′ imply
 (1+δq)(1−δq/D)=(1−δp)(1+δp/D).
Subtract and factor δ(p+q)/D>0 to obtain exact finite identity
 D−1=δ(q−p).
Radial support q≤D and normalized floor p≤1 (both actual). If D=a>1, then a−1=δ(q−p)<δa, hence a<1/t. If D=1/a<1, 1−1/a=δ(p−q)<δ, also a<1/t. Thus any axis spanning three positions MUST be unit in the exact three-level class if a≥15/14, because physical source cap gives t>14/15 and 1/t<15/14. All strict, handles a=15/14.

## 5. Pattern I contradiction at a≥15/14

A,C,D each span three positions in I, hence unit. Write the positive orientation representatives of B as norm R in B+ and reciprocal norm1/R in the direction opposite B−. Span-three identity for each unit reduces to equality p=q:
 A dot (−B−)= A·C,
 C·A=C·D,
 D·C= D·B+.
All A,C,D are distinct unit directions in acute sector, so middle equality means C at exact angular midpoint between A,D by cosine strict monotonicity on [0,π/2]. Rotate/reflect so A angle0,C θ,D2θ, θ>0. B+ angle β. The other equalities give cosβ=R cosθ and cos(β−2θ)=cosθ/R. Multiplying:
 cosβ cos(β−2θ)=cos²θ.
But left side=cos²(β−θ)−sin²θ. Therefore cos²(β−θ)=1, B same projective axis as C, contradiction. No assumption B level beyond reciprocity.

## 6. Pattern II contradiction at a≥15/14

Here B,D span3 positions, hence unit. All positive orientation representatives acute. Let z=B·D∈(0,1), c=C+ actual vector and a_vec=−A− actual positive orientation vector (possibly not unit). Span-three identities at B− and D− imply B·c=z, D·a_vec=z. Mandatory triangles C+,D−,B+ and B+,A−,D+ give respectively
 t(1+δ z)=(1−δ D·c)(1−δ z)=(1−δ B·a_vec)(1−δ z).
Thus D·c=B·a_vec=:h>0. B,D independent unit directions; reflection across their angular bisector swaps B,D, so projections prove a_vec is reflection of c. Let common squared radius ρ=||c||²=||a_vec||², f=a_vec·c. Linear projection inversion in span(B,D) yields
 ρ=(z²+h²−2z²h)/(1−z²),
 f=(2zh−z(z²+h²))/(1−z²).
Also h=(1−2z+δ z)/(1−δ z), since t=1−δ. Remaining mandatory triangle A+,B−,C+ uses actual A+=a_vec/ρ by reciprocity and implies
 t(1+δ f/ρ)=(1−δ h/ρ)(1−δ z)
 or t f=ρ(1−z)−h(1−δ z).
Substitute h and the above two projections; clear positive denominator (1−z²)(1−δ z)². Exact polynomial numerator of t f−ρ(1−z)+h(1−δ z) is
 4 z t P,
 P=1−2z−t² z²+(1+δ) z³−δ z⁴.
Identity verified coefficientwise by sparse polynomial arithmetic in companion; no divided-zero since z>0,t>0,z<1,δ<1/15. Therefore P=0.

If z≤2/5, P≥1−2z−z²+z³[(1+δ)−δ z]>0 (first three terms ≥1/25). If z≥1/2, h>0 implies z<1/(2−δ)<15/29. Then (1+δ)z<16/29<t² (since t>14/15); write P=(1−2z)+z²[(1+δ)z−t²]−δ z⁴<0. Thus 2/5<z<1/2. Then
 0<h<(1−4/5+1/30)/(1−1/30)=7/29.
Consequently
 ρ≤(z²+h²)/(1−z²)<[1/4+(7/29)²]/(3/4)<3/7
by exact rational comparison. This violates every allowed actual squared radial level since a<7/3 ⇒ min 1/a>3/7. Contradiction. This eliminates the second pattern, independent of whether A,C are high,unit or low and without solving finite equations numerically.

Thus every occupied side at a≥15/14 has ≥5 axes, as stated. If both sides occupied, total m≥10; combined general ≥4 side bound, all m≤7 rows single-side even in smaller a. This is a new global side census restriction, not yet full exact-three-level or m7 exclusion. Companion exact replay covers14*8! path-order candidates, canonical patterns, antipodal identity and reflected projection polynomial, rational sign bounds. No remote edits.
