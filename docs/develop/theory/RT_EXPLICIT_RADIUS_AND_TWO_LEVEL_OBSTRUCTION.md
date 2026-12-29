# RT explicit global normalized radius bound and a reciprocal two-level contact obstruction

Dec 30 2026. Actual source suppliers #1599 reciprocal partners and literal positive contact, #1610 normalized price order, #1632 universal planar residual atom arity/radial support, #1637 exact adjacent-ray endpoint/orientation/negative consecutive gains and sector exclusion. These two new results constrain genuinely unequal radii, without any near-isotropy input or price spread bound. They apply even in general reciprocal rows without a positive zero feature and with arbitrary branch rank deficiency, axis count and copies.

## Part I. Explicit upper bound on every normalized radius

### 1. Actual hypotheses and statement

Assume a genuine finite optimal recovery row on its positive-price support with 0<t<1, δ=1−t, C_ij=√(M_ij M_ji)≥t, G=C−J PSD rank two, no bidirectionally active distinct pair and every nonzero feature w_i having reciprocal antipodal partner −δ w_i/||w_i||². Let v_i=w_i/√δ, p_i=||v_i||>0. Then reciprocal signed magnitudes satisfy p_i p_{i'}=1. Let R=max_i p_i over nonzero positive-price labels. Suppose at least three distinct unoriented nonzero axes. Then
  R < 4 / t^(5/4).
In particular 1/R≤p_i≤R for every nonzero label, so this gives a finite compact normalized-radius band whenever t stays bounded below, with no angular separation or price restriction. The proof below also gives the sharper exact sufficient upper threshold
  R² < 2(1+t) / [t² (1−1/√(1+√t))].
Neither inequality is asserted optimal; neither rules out arbitrary t→0 escape or all remaining unequal radii.

### 2. Maximum-radius ray has two almost orthogonal neighbors if R too large

For every distinct-axis pair, reciprocal floor support gives w_i·w_j≤min(||w_i||²,||w_j||²): apply floor to the partner of either and divide the negative coefficient. With normalized vectors, the same inequality holds. If two consecutive oriented rays i,j have acute separation γ, their positive dot yields
  p_i p_j cosγ≤p_j², so p_j≥p_i cosγ,
  p_i p_j cosγ≤p_i², so p_j≤p_i/cosγ.
All projective consecutive gaps are strictly acute by #1637 (at least three axes and the arbitrary closed-sector exclusion), including both incident gaps of the chosen maximum-radius ray a (p_a=R).

By #1637 every such selected positive adjacent pair has a genuine four-distinct-ray atom with those labels as gauge endpoints, and each of its three consecutive gauge coefficients is strictly less than 1. Thus the literal endpoint product satisfies
  C_aj t² = C_ax C_xy C_yj < 1,
so C_aj < t^(−2). On the other hand,
  C_aj−1=δ R p_j cosγ ≥ δ R² cos²γ.
Since t^(−2)−1=δ(1+t)/t², divide δ>0 to obtain the exact incident angular restriction
  cos²γ < (1+t)/(t² R²).

Suppose for contradiction R≥4/t^(5/4). Then both incident projective gaps g_+,g_- of the chosen axis satisfy
  cos²g_± < (1+t)√t/16 ≤ √t/8.
Set c=√[(1+t)√t/16]. It satisfies 0<c≤1/√8<1/2. Rotate projective a to angle 0. Every OTHER projective axis lies in the interval [g_+, π−g_-], whose width
  ω=π−g_-−g_+≤2 arcsin c <π/2
(the two excluded gaps are >arccos c). In fact c≤1/√8<sin(π/4) ensures 2 arcsin c<π/2. All other projective axes therefore lie in a single small arc B about the perpendicular direction. Their oriented lifts are two disjoint opposite clusters B and B′, with width ω, plus the isolated oriented rays of axis a (possibly repeated copies). There are at least two distinct axes in B because the row has ≥3 distinct axes.

### 3. Magnitudes within the short arc are comparable independently of axis count

For any two oriented rays in B, take the consecutive angular path inside B between them. All path gaps γ_l are positive and their sum u≤ω<π/2. For each, reciprocal radial support yields magnitude ratio in [cos γ_l, sec γ_l]. Since cos(x+y)=cos x cos y−sin x sin y≤cos x cos y for nonnegative x,y with sum ≤ω<π/2, induction gives
  Π_l cos γ_l≥cos u≥cosω>0.
Multiplying the lower and upper ratio bounds along the path gives
  cosω ≤ p_i/p_j ≤ secω
for ANY two B rays. This holds for an arbitrarily long path and arbitrary same-sign copies (which have identical magnitude), without an accumulated error depending on the number of axes.

Choose any adjacent pair u,v of distinct rays within B. They are consecutive in the full oriented ray set because B is a contiguous arc with no ray of the isolated axis inside. Their acute positive dot forces a true four-distinct-ray contact by #1637, with selected pair as gauge endpoints and two intermediate rays x,y in the oriented angle ranges relative to u at 0,v at γ:
  x angle (π/2,π), y angle (π+γ,3π/2+γ),
up to reflection and gauge-order reversal as in #1637. In particular x is at angular separation >π/2 from u, and y at angular separation >π/2 from v (smaller oriented distance), whereas any two rays in B differ by at most ω<π/2. Thus neither intermediate lies in B. They must lie in B′ or on the isolated projective axis a. They cannot both occupy that isolated axis since the selected nonorthogonal positive distinct-axis pair excludes ANY paired axis and the residual atom has four distinct axes. Nor can both lie in the same B′ oriented cluster: their mutual dot would be positive because its width <π/2, contrary to the negative adjacent-gauge pair x,y. Consequently exactly one intermediate z belongs to B′ (the other is some sign of the isolated axis).

Let z′ be the actual reciprocal counterpart in B. Since p_z=1/p_z′ and both u,z′ belong to B, the normalized feature dot satisfies
  v_u·v_z = −(p_u/p_z′) cos(angle(u,z′)) ≤ −cos²ω.
The same inequality holds for v,z. All such dots are ≥−1 from the actual floor. Hence the normalized gain coefficients ℓ_ij=(C_ij−t)/δ=1+v_i·v_j satisfy
  0≤ℓ_uz,ℓ_zv≤sin²ω.
Since ω≤2 arcsin c<π/2, sin²ω≤4 c²(1−c²)≤4c²≤√t/2.

### 4. Exact ordered normalized endpoint contradiction

The actual middle gauge z in this four-atom has the exact ordered product t C_uv=C_uz C_zv. Substituting C=t+δℓ and dividing tδ>0 gives
  ℓ_uv=ℓ_uz+ℓ_zv+(δ/t)ℓ_uz ℓ_zv.
But for q=√t/(1+√t)>0, the exact identity
  2q+(δ/t)q²=1
holds (expand δ=1−t). As 0<t<1, √t/2 ≤ q. Both nonnegative intermediate coefficients are ≤√t/2, hence ≤q, so monotonicity in each nonnegative variable gives ℓ_uv≤1. Yet u,v have strictly positive dot, so ℓ_uv=1+v_u·v_v>1. Contradiction. Thus R<4/t^(5/4).

For the sharper stated threshold let u_*=(1−1/√(1+√t))/2, so 0<u_*≤(1−1/√2)/2<1/4, and 4u_*(1−u_*)=q. If R²≥(1+t)/(t²u_*), the incident cos² gaps are <u_*. Replace c by √u_* in the same geometric proof. Then sin²ω≤4u_*(1−u_*)=q exactly, giving the same contradiction. This establishes the sharper upper expression. Positivity of all quantities and acute intervals is maintained, including equality at reciprocal radial floors. No assumption on near equal magnitudes, zero labels or limiting threshold is used.

## Part II. An unequal reciprocal two-level local contact obstruction

### 5. Reflected reciprocal-level contact and its exact gain relation

In any actual row as above, suppose two adjacent signed rays a,b have same actual magnitude P, make angle γ∈(0,π/2), and in one of their forced actual four-distinct-ray atoms both intermediate vectors have magnitude Q=δ/P. Assume all four axes distinct as supplied by #1637. In gauge order a,x,y,b or reverse (normalize geometric a first), the intermediate angles are θ_x=π−s, θ_y=π+γ+r, 0<s,r<π/2, π/2<γ+s+r<π. The cross magnitude products between endpoints and intermediates are EXACTLY δ (not all magnitudes necessarily equal).

The ordered gain differences / product imply s=r. Indeed with U,V,W>1 the consecutive gauge ratios,
 t C_ay=C_ax C_xy,   t C_xb=C_xy C_yb.
Here C_ax=1−δ cos s, C_yb=1−δ cos r, C_ay=1−δ cos(γ+r), C_xb=1−δ cos(γ+s). If s<r then C_ax<C_yb while C_ay>C_xb by strict decrease of cosine on [0,π], contradicting the two identities since t,C_xy>0. The reverse inequality similarly fails. Thus r=s and U=W.

Reflection across the midpoint angular line γ/2 exchanges endpoint vectors a,b (equal norm P) and middle vectors x,y (equal norm Q), so its Gram reversal-even and reversal-odd blocks have rank at most one, with determinants zero. Let g_A=P² and g_B=Q²; then g_Ag_B=δ². The C entries are C_ax=C_yb=tU, C_xy=tV, C_ay=C_xb=tUV, C_ab=tU²V. The two zero determinants are
 E=(g_A+tU²V−1)(g_B+tV−1)−[tU(1+V)−2]²=0,
 O=(g_A−tU²V+1)(g_B−tV+1)−t²U²(1−V)²=0.
Expansion using ONLY g_Ag_B=(1−t)² gives
 E+O=−2t(U−1)[t(U+1)+(U−1)V−2].
Since U>1 and t>0, write c=cos s∈(0,1), U=(1−δ c)/t. The zero sum gives exactly
  V=t(1+c)/(1−c).
Using the actual cross coefficient C_ay=tUV=1−δ cos(γ+s) yields
  1−δ cos(γ+s)=t(1−δ cos s)(1+cos s)/(1−cos s).     (∗)
This equation is independent of P and Q individually.

For fixed t,γ, its left-hand side is strictly increasing in s∈(0,π/2) because γ+s<π. Its right-hand side is strictly decreasing: as c=cos s strictly decreases, the positive function
  F(c)=(1−δ c)(1+c)/(1−c)
      =t(1+c)/(1−c)+δ(1+c)
is strictly increasing on c∈(0,1). The fraction comparison is exact,
 (1+c_2)/(1−c_2)−(1+c_1)/(1−c_1)=2(c_2−c_1)/[(1−c_2)(1−c_1)]>0
for c_2>c_1. Therefore equation (*) has at most one s for the fixed threshold and endpoint angle. The consecutive gains U,V and endpoint C_ab=tU²V are likewise uniquely determined. This proof is analytic, no selected root existence beyond the given actual atom is needed.

### 6. Reciprocal adjacent contacts cannot both be of this form when P≠Q

The opposite selected rays a′,b′ are also adjacent and make the same angle γ. Suppose they have a genuine forced four-ray atom with BOTH intermediate magnitudes P (their own endpoints have magnitude Q). Applying Section 5 to this second atom (interchanging g_A,g_B leaves their product unchanged) gives the same equation (*) at the same t,γ, hence the same s,U,V and C endpoint. But the actual pair coefficients are
 C_ab=1+P² cosγ,    C_a′b′=1+Q² cosγ.
Since γ acute, equality implies P²=Q², hence P=Q. Contradiction if the radius levels differ.

Therefore any unequal reciprocal row must fail at least one of those two intermediate-level hypotheses for such an adjacent equal-radius pair. This excludes a broad local paired-contact pattern for genuinely unequal magnitudes, without a near-isotropy or positive-zero input. It does not assert that every adjacent equal-radius pair necessarily has reciprocal-level intermediates.

### 7. Consequence for a global two-level row with sufficiently separated radii

Suppose now the entire row has exactly two distinct normalized magnitudes R and 1/R, R>1, and R²>2. Antipodal rays exchange their levels. If an oriented adjacent acute pair has differing magnitude levels, reciprocal radial bound applied to their positive dot gives cosγ≤1/R²<1/2, hence γ>π/3. The number of level transitions along an oriented half-circle of m successive edges is ODD because magnitude flips at the antipode; the transition indicator repeats on the opposite half, so the total number of transitions is twice an odd positive number. Six or more such transitions would consume total gap >6(π/3)=2π, impossible. Thus exactly two transitions. After rotation, all high level rays lie in one contiguous closed arc [0,L], all low level rays in its antipodal arc [π,π+L], with two equal complementary transition gaps g=π−L. By the global sector exclusion and transition lower bound, π/3<g<π/2, equivalently π/2<L<2π/3. The displayed arcs include the actual block extrema.

Consider the CLOSED central interval [L−π/2,π/2] of either block, of positive length g>π/3. If two or more high rays were in its central interval, there would be two consecutive actual high rays a,b within it, at angles α<β, adjacent in the full oriented ray circle. In their forced actual atom, intermediate x has angle α+(π/2,π), so it lies strictly past L because α≥L−π/2 and before 2π because α≤π/2. It cannot be high. Intermediate y has angle β+(π,3π/2), strictly above π and below 2π because β≤π/2. It too cannot be high. Thus both intermediates are low. For the reciprocal adjacent pair a′,b′, rotate the picture by π and exchange high and low; the same geometric argument forces both intermediates high, using the actual full two-block sign geometry. This contradicts Section 6. Therefore each central interval has at most ONE distinct ray.

In fact it must contain EXACTLY ONE distinct ray. Suppose the high central interval is empty. Its oriented high block has both endpoint rays at 0 and L, so there exists a consecutive pair a,b spanning the central interval, of gap γ>g>π/3>L/2 (the strict boundary follows from empty closed central interval and L<2π/3). By the orientation theorem x lies after a by >π/2, hence if x were in the same high block it lies strictly beyond b (because γ<π/2). Its angular distance to b is ≤L−γ<γ, so since all high magnitudes equal, C_xb>C_ab by strict cosine monotonicity. This contradicts selected a,b being the maximal-gain gauge endpoints (all consecutive gauges strict). Similarly if the other intermediate y were high, it must wrap into the high block before a: its angle β+(π,3π/2) exceeds π and can only be high after angle 2π, with wrapped angle <β−π/2<α. Its distance to a is ≤L−γ<γ, giving C_ay>C_ab contradiction. Thus both intermediates low. Applying the same argument to reciprocal adjacent low endpoints gives both intermediates high, again contrary to Section 6. Therefore the central interval cannot be empty. Its antipodal block has exactly one central ray as well.

We obtain a rigid unequal-level global geometry: for R²>2, the oriented magnitudes form exactly two contiguous antipodal blocks with π/2<L<2π/3; each block has exactly ONE distinct ray in its closed central interval [L−π/2,π/2] relative to its beginning, and all others are in the two edge subarcs each of length L−π/2<π/6. Arbitrary copies on these rays are permitted, and extreme edge clusters may have many axes. This is a new exact exclusion of all two-level angular arrangements not of this special form. It does NOT exclude that remaining form, R²≤2, more than two radii, or the unrestricted positive-zero CP-gap class.

## Exact replay

Independent normalized-gain/geometry replay checks the algebraic bound on u_*, q and the exact monotonic product inequality using rational sqrt-t panels and exact rational unit cosines, verifies reciprocal radial chain product bounds and normalized ordered triangle contradiction, parity determinant expansion with symbolic g_A g_B=δ², and exact monotonic decomposition of the reciprocal-level scalar equation (*). Integer angular grid controls test the two-level contiguous block transition count, central interval target levels, and the maximal endpoint gain exclusion when the central interval is empty. These are algebraic/geometric checks, not full optimizing row constructions. Both results follow from the exact actual co-contact, radial, and ordered gauge theorem, no claim of an actual witness in the surviving unequal-radius region.
