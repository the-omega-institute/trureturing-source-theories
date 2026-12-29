# RT two-level physical minimum-price cap and mixed-middle angular expansion

Assume actual finite reciprocal PSD rank-two no-bidirectionally-active positive-price row, >=7 unoriented nonzero axes, exactly two normalized squared radii a and 1/a with 1<a<5/3, fixed positive-price zero and pair-only zero contacts. Actual literal #1524 cap Σ_i c_ij B_ij<=1, c_ij>=1, and actual #1610 strict price orientation are used.

## 1. Single-source cap gives delta<=5/114

Choose one high, one low label per axis, and fixed zero. Take a minimum branch-normalized price W among these selected labels. For any other selected label, the actual no-lock source order says the strict contact is active from this minimum-price source to that label; if W ties, C=t and both entries are floor. In either case the directed B is C²/t−t. For own B, use B_jj=delta+g_j, where delta=1−t.

If source is zero, each of the 2m nonzero contacts has C=1, B>=2delta, plus own B=delta: (4m+1)delta<=1, so delta<=1/29.

If source is nonzero, consider each other axis's two signs. Let z be directional cosine to that axis's high ray, with source direction and high ray oriented. The two normalized dots sum to (a−1)z when source high, and (1−1/a)z when source low. In the high source case, high-high floor enforces a z>=−1, thus dot sum>=−(1−1/a). In the low source case z>=−1 directly gives same bound. Since a<=5/3, dot sum>=−2/5. If these two normalized dots are d1,d2, sum of directed B entries is
 [(1+delta d1)^2+(1+delta d2)^2−2t²]/t
 >= delta[2(1+t)−4/5]/t
 >= (16/5)delta.
The last follows from 0<t<1. At least m−1 such axis pairs contribute; the source's own diagonal contributes delta(1+r_source²)>=8delta/5 and fixed zero contact contributes >=2delta. All terms are nonnegative and actual integer coefficients are >=1. Thus
 delta[(16/5)(m−1)+8/5+2]<=1.
For m>=7 this implies delta<=5/114, t>=109/114. This is a physical minimum-price-source estimate, not an aggregate abstract Gram bound; other copies and zeros only increase the actual source budget.

## 2. Uniform outer-contact reduction up to 60 degrees

For any positive pair of high endpoints (or reciprocal low endpoints) with angle 0<gamma<=pi/3, z=cos gamma>=1/2, the forced contact is a four-distinct-ray atom with endpoints outer in ordered gauge. The prior bisector-exclusion proof works with the new t bound: a three-ray low-endpoint middle gain sum <=2−(1+z)/a<=11/10, product <=121/400, ordered additive correction <=(5/109)(121/400), hence total <13/10<=1+z/a. High endpoint sum<=1−z<=1/2, correction <=(5/109)(1/16), total<1. This also excludes any single middle ray in the opposite endpoint cone. Nonouter four-ray pair impossible by Cauchy: high endpoints gain difference <=2a sin(gamma/2)<=a<1+a/2<=1+az; low endpoints difference<=2 sin(gamma/2)<=1<1+z/a. Actual duplicate support does not contain distinct-ray positive pair, and pair-only zero excludes zero in these selected contacts. As in previous all-t pair reduction, both middle vertical heights are positive in the oriented outer atom chart.

## 3. Mixed middle expands the high-ray angle

Take the high endpoints and suppose one middle high X and the other low Y; their order may be exchanged by reflecting all labels. Write c=cos(gamma/2),s=sin(gamma/2) with s>0,s<=1/2,c>=sqrt3/2>6/7. Set D_B=√(aB) times its middle-direction cosine with bisector, E_B=√(aB−D_B²)>0, for B=a or 1/a. The endpoint-middle identity gives
 delta D_B²+2c D_B=taz−1+delta(aB)s².
Here |D_B|<=sqrt(aB)<=5/3 trivially. Right side lies in [−119/228, 2/3+(5/114)(25/9)/4], whose absolute magnitude is <7/10. Consequently
 |D_B|≤(7/10)/(12/7−(5/114)(5/3))<3/7.
Therefore E_B>=sqrt(1−9/49)=sqrt40/7>9/10. Difference of the two identities gives
 D_a−D_(1/a)=delta(a²−1)s² / [2c+delta(D_a+D_(1/a))].
The denominator is >12/7−(5/114)(6/7)>0, and using a²−1<=16/9 yields 0<D_a−D_(1/a)<s²/20. By reflection, assume X high first middle, Y low second; the actual normalized ordered triangle implies
 ell_XY >= t (ell_AY−ell_AX)
 = t [s(E_a+E_(1/a))−c(D_a−D_(1/a))]
 > t [(9/5)s−s²/20] >= (109/114)(71/40)s > s.
As s<=1/2, s>=2s²=1−z. Let Y' be Y's reciprocal high partner, which exists by actual zero-pair theorem. Since middle pair is negative dot (consecutive ordered gains <1), X and Y' have acute angle epsilon and normalized inner middle gain ell_XY=1−cos epsilon (the mixed product of radii is 1). Their axes are distinct by actual support, so they are distinct high rays. Thus ell_XY>1−cos gamma and epsilon>gamma. The expansion is strict uniformly, and actually ell_XY>(109/114)(71/40)s. It applies to every mixed-middle high outer contact of angle <=pi/3, not just the closest pair. It does not assert that every succeeding expanded angle stays in the same interval or that all middle pairs are mixed; those remain the obstruction to a global angular iteration contradiction.

## Exact controls

All constants follow by the rational inequalities in the accompanying replay: no approximate roots or machine precision. The analytical geometric and actual orientation premises are essential.
