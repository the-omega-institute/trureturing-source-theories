# RT uniform finite nonzero carrier for exact three normalized radial levels

Dec 30 2026. Actual ordinary CP-rank-gap positive-price optimal recovery row, reciprocal PSD rank-two normalized Gram C−J, no bidirectional active pair, fixed positive-price zero and actual all-zero pair-only condition by #1571/#1599. Exactly THREE distinct nonzero normalized squared radii. Reciprocity forces these to be {1/a,1,a} with a>1. Previous explicit arbitrary-level gap gives a>501/500 and universal physical normalized radius cap A<20 gives a<20. Prior actual 3–6 axes closure yields m>=7. The new theorem bounds the number of all nonzero positive-price labels by an absolute finite constant, including copies, without restricting branch sizes, prices or t. We do not claim all zero multiplicities or integer carrier dimensions are bounded.

Let K=K(1/500) from the independently established general outlier label sparsity theorem; all labels of radius squared a or 1/a are on outlier axes and number <=K. Remaining labels have unit normalized radius. Actual protected EqualRadiusReflectedContact.lean rechecked at dev blob eb7a1b2832b26a128095647fadbc3e03dcb4f86e, specifically literal_reflected_coefficients_unique. Other actual support suppliers as in general finite-defect theorem.

## 1. Small-delta unit pair and middle product

Set delta=1−t. First assume delta<=10^−6. Take two distinct unit signed rays at separation gamma with 0<sin(gamma/2)=s<=10^−6. Put c=cos(gamma/2)>999/1000 and z=cos gamma=1−2s²>99/100. Normalized endpoint gain ell_AB=1+z>1 is strict positive dot, so forces true atom. Duplicate atom cannot contain distinct-ray positive pair; zero cannot occur in the actual CP-gap all-zero pair-only branch. Actual planar arity #1632 gives three or four distinct nonzero rays with consecutive normalized gains <1. For any third label, absolute endpoint gain difference <=||v_a−v_b|| R =2sR<9s<1, as global R<sqrt20<9/2. Thus the selected pair cannot be nonouter (ordered triangle would give difference >=ell_AB), and cannot be consecutive. If three-ray atom, its third ray lies in opposite closed minor cone; for radius >=1/sqrt20>2/9, sum of two endpoint-middle gains <=2−(1+z)(2/9)<8/5. Their product<=16/25. Actual ordered correction delta/t<2*10^−6 makes total <8/5+(2*10^−6)(16/25)<199/100<ell_AB. Contradiction. The same inequality prohibits even a single intermediate ray lying in the opposite cone in a four-ray atom. Thus the selected pair is outer in a true four-distinct-ray atom.

Place endpoints (c,−s),(c,s), middles X=(x,v),Y=(y,−w), squared radii B,C∈{1/a,1,a}. The exact ordered triangle yields
 delta x²+2c x=t z−1+delta s² B,
 delta y²+2c y=t z−1+delta s² C.
From initial |x|,|y|<9/2 and denominator 2c+delta x>19/10, right side magnitude <=delta+2s²+20delta s²<2*10^−6, hence |x|,|y|<2*10^−6. Also |v|,|w|>1/5 from B,C>=1/20. Difference yields
 |x−y| <=20delta s²/[2c+delta(x+y)] < s/1000.
As neither middle is in opposite cone, positive atom balance forces opposite nonzero vertical signs, i.e. v,w share a sign. Actual ordered middle triangle implies ell_AY−ell_AX=c(y−x)+s(v+w)>=0, which excludes both negative by the strict difference bound. Thus v,w>0. Exact triangle factor >=1 gives
 0<=ell_XY<=ell_AY−ell_AX< (9+1/1000)s<10^−5.

Let r_B=sqrt B, r_C=sqrt C. Then r_B−v=x²/(r_B+v)<(2*10^−6)^2/(1/5)=2*10^−11, similarly r_C−w<2*10^−11. Since r_B,r_C,v,w<9/2,
 0<=r_B r_C−v w < 18*10^−11.
Also |xy|<4*10^−12. From ell_XY=1+xy−vw, we obtain
 |r_B r_C−1|<=ell_XY+|xy|+(r_B r_C−vw)<1/50000.
The discrete possible radius products are {a,sqrt a,1,1/sqrt a,1/a}. Every product other than 1 differs from 1 by at least 1−1/sqrt a>1−sqrt(500/501)>1/2000 (exact square comparison). Hence r_B r_C=1 exactly. Both middles are unit, or one high and one low outlier. This conclusion holds for every true atom of any such close distinct unit pair.

## 2. Unit duplicates impossible at small delta

Suppose two actual unit labels on the same signed ray. The actual #1619 duplicate midpoint law supplies two distinct-axis companion rays with equal negative normalized dot −h to the unit duplicate vector, companion mutual normalized dot −1, exact t C_dd=C_du². With squared duplicate radius D=1, 2h=delta(1+h²). Initial Cauchy h²<20 gives h< (21/2)10^−6. Substitute that bound once into the identity to get h<10^−6. In the duplicate unit direction chart companions have horizontal coordinate −h and opposite vertical heights u,v>1/5, with floor dot h²−uv=−1, hence uv=1+h²>1. Their radii r_B= sqrt(h²+u²), r_C=sqrt(h²+v²) are <9/2; each excess over vertical height <h²/(1/5)<5*10^−12. Thus
 1<r_B r_C
 <=uv+(r_B−u)r_C+u(r_C−v)
 <1+h²+45*10^−12<1+1/50000.
This contradicts the same discrete product gap: the product cannot be exactly1 (strictly >1) nor any other allowed value. Therefore every unit signed ray is singleton when delta<=10^−6.

## 3. Finitely many exceptional unit endpoints of outlier-middle atoms

Consider a true four-ray ordered atom A,X,Y,B with unit outer endpoints and both middles nonunit (one high, one low). Actual ordered gain products give
 t C_AY=C_AX C_XY,
 t C_XB=C_XY C_YB.
Let q=C_XY/t>=1. Use C_ij=1+delta v_i·v_j, with actual normalized feature vectors named by their labels. Then
 A·(Y−qX)=(q−1)/delta,
 B·(X−qY)=(q−1)/delta.
For a fixed ordered middle pair X,Y these are affine line equations. The normal vectors are nonzero: if Y=qX or X=qY then the two middles are positively collinear, impossible for the actual distinct-axis four-ray support; this includes q=1. A nontrivial affine line intersects the unit circle in at most two points (substitute a linear coordinate relation into norm²=1). Therefore any fixed ordered middle pair can allow at most two unit vectors as A, at most two as B. There are <=K² actual ordered outlier label pairs. Thus at most 4K² distinct unit signed directions occur as outer endpoints of any such true atom. Call these exceptional rays. This argument uses real vectors and exact literal ordered products, no numerical fit, and makes no assumption about reuse of an outlier atom at different endpoint prices.

## 4. Uniform count of other unit rays by the actual all-unit uniqueness theorem

For every other unit ray (not exceptional), any close distinct unit pair involving it as outer endpoint at s<=10^−6 must have both middles unit by Section 1, since the alternative would make it exceptional. In the all-unit outer four-ray chart, the horizontal identities for B=C=1 yield x=y: subtract gives [2c+delta(x+y)](x−y)=0 and coefficient>0. Opposite vertical signs and equal squared radii give v=w>0. Hence this is precisely the reflected equal-radius chart in the actual protected module EqualRadiusReflectedContact. For its actual w vectors multiply normalized coordinates by sqrt(delta); ordered endpoints and intermediate positions are in weak W order (reverse chart by reflection if needed). Because all four unit rays have distinct projective axes in this actual non-antipodal positive-pair support, any of their pair floor C=t would require antipodal same axis, impossible. Thus first and middle gains strict as required by ReflectedChart. The actual literal_reflected_coefficients_unique theorem gives one unique endpoint gain C_AB for all such unit reflected charts at fixed t. Since delta>0, C_AB=1+delta cos gamma, so there is one possible angular separation gamma in (0,pi) for all close nonexceptional unit pairs of this row.

Partition the oriented direction circle into 4,000,000 half-open equal arcs. Each arc length is 2pi/4,000,000 <2*10^−6 <=2 arcsin(10^−6). Any two distinct nonexceptional unit rays in the same arc therefore qualify as a close pair, and have the same positive angular separation by the actual uniqueness theorem. There can be at most two such rays per arc: three sorted distinct directions in a single arc of length<pi have strictly larger outer pair separation than either adjacent pair. Consequently at most 8,000,000 nonexceptional unit rays, plus <=4K² exceptional unit rays. All unit signed rays are singleton by Section 2, so total nonzero positive-price label count in this small-delta regime <=8,000,000+4K²+K (last term accounts for actual outlier label multiplicities).

## 5. Other delta regime and conclusion

If delta>10^−6, previous general minimum-price-source cap delta<=1/(2m+1) gives m<500,000. Any signed class with d copies incurs d(d−1)/2 distinct active entries each B>=2delta, sum of d physical source caps gives d<=1+1/delta<1,000,001, hence integer d<=1,000,000. Therefore total nonzero labels <=2m*1,000,000<10^12.

Combining both regimes yields an absolute uniform nonzero positive-price label count (and projective axis count) <=max(10^12,8,000,000+4K²+K) in the exact three-level CP-gap subclass. This is a finite nonzero-geometry reduction beyond the two-level impossibility. It does not bound positive-price zero multiplicity or integer branch/reference sizes in the delta→0 regime, and does not exclude the remaining exact three-level rows. No unrestricted RT claim.

## Exact replay

The companion rational script checks every constant in the angular, product-gap, duplicate and count estimates. It also checks the exact nonzero affine-line and direction-count reasoning on rational controls; the actual library uniqueness theorem supplies universal reflected-angle equality. The proof is analytic, not a finite numerical search.
