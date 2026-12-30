# Explicit dyadic t-gap for the exact three-level reciprocal CP-gap class

Dec31 2026. Preregistered dec31-rt-three-level-explicit-t-gap-prereg.md. Uses actual source-theories #1745 exact mixed limit polynomial census, #1730 radius cutoff, #1724 singleton, #1694 exact close unit middle/product result and protected EqualRadiusReflectedContact.literal_reflected_coefficients_unique (blob eb7a1b2832b26a128095647fadbc3e03dcb4f86e), #1684 heterogeneity and source cap, #1599/#1632/#1637/#1634 actual adjacent contact and reciprocal geometry. This proof supplies an explicit bound independently of qualitative near-unit compactness (no need earlier high census or angle separation). Exact Bernstein coefficient certificate; no floating computation, no finite-t total closure.

## Statement

Every actual finite positive-price ordinary CP-rank-gap reciprocal rank-two PSD no-both-active row with positive-price zero and pair-only zero contacts and exact three nonzero normalized squared radii {1/a,1,a} satisfies δ=1−t>2^−160. In particular positive-price branches satisfy n_i<2^160, reference k<2^159, and positive-price zero-feature label count at most 2^159. These intentionally conservative dyadic bounds concern the positive-price support, not unbounded zero-price labels or unconditional existence. No unrestricted RT assertion.

Assume δ≤2^−160 toward contradiction. Prior results have 501/500<a<7/3, m≥7 axes, all signed rays singleton. Actual cyclic adjacent gaps strictly <π/2, every such pair forced outer four-ray contact with exact gauge order and normalized triangle
 ℓ_ik=ℓ_ij+ℓ_jk+(δ/t)ℓ_ijℓ_jk, ℓ=1+v·v ≥0
where v normalized features, ||v||<2, gains ℓ<4, t=1−δ>14/15. In particular every mixed unit/nonunit adjacent gap and opposite reciprocal gap has two actual compatible outer four-contacts.

## 1. Quantitative adjacent invariant from actual finite triangles

Take a mixed adjacent pair and its antipodal reciprocal pair, choose high/unit and low/unit respectively. In either bisector-of-sum chart write endpoints A=(p,−u),B=(q,u), P=p+q>1 (since P²=D+E+2d≥1+1/a>1), middles X=(x,v),Y=(y,−w). D,E endpoint squared norms; d=A·B≥0, d≤1 (for high/unit because unit opposite floor; low/unit dot d/a also≤1). Define ideal horizontal x0=(d−1)/P, |x0|≤1, U=u², K=1+x0²+U=(D+1)(E+1)/(D+E+2d). Reciprocal endpoints have same K and U′=U/a for low/unit; K=2(a+1)/(a+1+2d_high) ∈[2(a+1)/(a+3),2], in particular 1≤K≤2.

Exact endpoint-middle triangles give P x=d−1−e_X,P y=d−1−e_Y, with e_X,e_Y=(δ/t) products of two gains, absolute ≤32δ. Therefore |x−x0|,|y−x0|≤32δ and each squared difference from x0²≤96δ, since |x|,|y|<2. Let middle squared norms B,C and b=B+1,c=C+1 (both<4). Put T=v+u,J=w+u (possibly signed, |T|,|J|<4). Actual ordered middle identity ℓ_AY−ℓ_AX=ℓ_XY+(δ/t)ℓ_AXℓ_XY gives
 TJ=1+xy+u²−p(y−x)+e_m,
 |e_m|≤32δ.
Using |xy−x0²|≤96δ and |p(y−x)|≤128δ yields |TJ−K|≤256δ. Also
 |T²−2uT+(K−b)|=|x0²−x²|≤96δ,
 |J²−2uJ+(K−c)|≤96δ.
Multiply second by T² and replace TJ by K; error ≤96δ·16+256δ(18+16)=10240δ (since |TJ|≤16,K≤2, 2|uT|≤16). Thus
 |K²−2uKT+(K−c)T²|≤10240δ.
Subtract (K−c) times first approximate equation, with |K−c|≤4, gives |D0−2ucT|≤10624δ<2^14δ, where D0=K(b+c)−bc. Let V0=2ucT, then |D0|≤32, |V0|≤64. Multiplying first approximate equation by4Uc², as in exact #1745 elimination, gives
 D0²−4UbcK = (D0²−V0²)+4Uc(V0−D0)+4Uc² e_1,
 |e_1|≤96δ.
Absolute bound ≤(96+64)2^14δ+4·4·16·96δ<2^22δ. This does not divide by u,T or assume middle signs/weights.

## 2. Polynomial residual and resultant error

Use precisely #1745 family with b̃=a b,c̃=a c, bc̃=b̃c̃, ṽ=a(b̃+c̃), and e=0 for high/unit,1 for low/unit:
 P_{type,e}=2 a^e(a+1)(ṽK−bc̃)²+a²bc̃[(a−1)²K²−4(a+1)²K+4(a+1)²].
Since K shared, U′=U/a and 4UK=−(a−1)²K²/[2(a+1)]+2(a+1)K−2(a+1), each actual approximate invariant above equals P scaled by 2a^e(a+1)a⁴. Scaling≤2·3·4·81<2^11. Thus for actual chosen types |P_H(K)|,|P_L(K)|≤ε=2^34δ (conservative).

Write quadratics p=A K²+B K+C,q=D K²+E K+F. For each coefficient absolute bound M=2^20 suffices uniformly 1≤a≤3: b̃,c̃≤12, bc̃≤144, ṽ≤72, factor2 a^e(a+1)≤24, a²bc̃≤1296; coefficients bounded respectively by 24·72²+1296·4, 24·2·72·144+1296·4·16, and 24·144²+1296·4·16, each <2^20. Put L=AE−BD,M0=AF−CD,N0=BF−CE. Exact differences give
 L K+M0=A q−D p=:e,
 −L K²+N0=B q−E p=:f,
 |e|,|f|≤2Mε.
Consequently R=M0²−L N0=−2 L K e+e²−L f. Since |L|≤2M², K≤2 and ε≤1, |R|≤24 M³ ε<2^100δ. This is uniform over all 36 type pairs, even if a leading coefficient vanishes.

## 3. Exact Bernstein positive gap for all nonzero and nonexceptional cases

Companion rechecks #1745 integer polynomials and stripped resultant residuals q(a) for 35 nonidentically-zero pairs, stripping only a,a−1,a+1 powers and positive integer content. Exponent of a−1 at most SIX (exactly checked). Since a≥501/500, a,a+1>1, each nonzero residual satisfies |q(a)|≤500^6 |R(a)|≤2^154δ≤1/64. Here q polynomial not quotient atom gauge.
The exact coefficient certificate is stronger than Sturm alone: for all nonzero residuals except two root-containing rows HH/UL and LL/UL, convert q on closed rational interval [501/500,7/3] to Bernstein basis. Every Bernstein coefficient has same strict sign and absolute value at least1. For each of the two exceptional rows the same holds separately on [501/500,19/10] and [2,7/3]. Thus all these intervals have |q(a)|≥1, contradiction. This leaves only a∈(19/10,2) for those two pairs and the sole identically-zero resultant UL/HU. Exact certificate runs 37 interval panels, no subdivision needed. In detail substitute a=l+(h−l)s and monomial coefficients q_j. Degree n Bernstein coefficients b_k=Σ_{j≤k} q_j binom(k,j)/binom(n,j), exact rational arithmetic. Nonnegative Bernstein basis sums to1 on s∈[0,1], so common coefficient sign/absolute lower bound implies claimed uniform bound without floating root estimates.

For exceptional pairs, exact linear common-root rational formulas from #1745 give K_*=−M0/L and positive denominator factorizations
 HH/UL: L=16a⁷(a−1)(a+1)^4(6+21a+13a²), K_*=5(a+3)(a+1)²/[2(13a²+21a+6)];
 LL/UL: L=16a⁴(a−1)(a+1)^4(−2+7a²+3a³), K_*=(a+1)²(8a²−3a−1)/[2a(3a³+7a²−2)].
On 19/10≤a≤2, L>1. Approximate linear equation |LK+M0|≤2Mε gives |K−K_*|≤2^55δ. But legal lower K_min=2(a+1)/(a+3) exceeds K_* by >1/2048 uniformly. First difference equals (a+1)(−5a³+17a²+9a−21)/[2(a+3)(13a²+21a+6)]; numerator inner polynomial >1 from −40+17(19/10)²+9(19/10)−21, denominator≤1000. Second difference equals (a+1)(4a⁴−a³−11a²+5a+3)/[2a(a+3)(3a³+7a²−2)]; inner >1 from 4(19/10)^4−8−44+5(19/10)+3, denominator≤1040. Contradiction since 2^55δ≤2^−105. Coefficient identities and exact inequalities in companion.

The sole surviving type pair UL/HU has high polynomial exactly 2a²(a+1)² times Q=(a²+6a+1)K²−4(a²+4a+1)K+4(a+1)², low polynomial same times extra a². Therefore |Q|≤ε. Factor Q=(K−2)[(a²+6a+1)K−2(a+1)²]. At legal K≥K_min, second factor ≥4(a+1)(a−1)/(a+3)>1/512 (a+1≥2,a+3<6,a−1>1/500). Hence 0≤2−K≤512 ε=2^43δ. The high/unit normalized dot d=(a+1)(2−K)/(2K)≤2^44δ, and cosγ=d/√a≤2^44δ. Since arcsin x≤2x on [0,1] (sin concavity bound), angular deficit
 π/2−γ≤2^45δ
holds for EVERY mixed adjacent signed gap (choose high/unit orientation among its reciprocal pair).

## 4. Four mixed transitions force impossible same-type gap

Antipodal symmetry makes unit/nonunit type word period m, both types present, at least four mixed transitions in full signed circle. If ≥6, sum ≥6(π/2−2^45δ)>2π, impossible. Hence exactly4. Total of all other (same-type) cyclic gaps ≤4·2^45δ=2^47δ<10^−6.

If H≥2 high axes, there are 2H≥4 nonunit signed rays in just TWO nonunit consecutive blocks (four transitions). At least one block has adjacent nonunit pair, gap≤2^47δ. If high/low pair, normalized radial constraint v_i·v_j≤min(radius²) by actual reciprocal floors gives cosγ≤1/a≤500/501, impossible for γ<10^−6. If both high, s=sin(γ/2)<10^−6, positive contact outer four by actual adjacency #1637 (or gain-difference bound). First middle gain<1, difference ≤2a s, exact triangle implies t a cosγ<1+2a s. Yet t>1−10^−6, a>501/500, cosγ>1−2·10^−12 give LHS>1001/1000, RHS<1+ (14/3)10^−6<1001/1000, contradiction. If both low, opposite actual pair is high-high adjacent with same gap. Thus H=1 necessary.
Then m−1≥6 unit axes, unit blocks supply some same-type consecutive unit pair, gap γ≤2^47δ, half sine s≤2^47δ<10^−6. By exact protected #1694 close-unit result valid δ≤10^−6 and s≤10^−6, every actual atom of this pair is outer four distinct-axis with middle radius product exactly1. Its middle types either both unit or high-low. High-low impossible since only one nonunit axis and paired-axis atom impossible for two distinct unit endpoints. Therefore both unit. The horizontal identities from #1694 give equal middles x=y<0, height v=w=√(1−x²)>0. Here exact numerator −δ+(δ−2t)s² is strictly negative; absolute ≤δ+2s²≤2δ since s²≤2^94 δ²≤δ/2. Denominator 2c+δx>1 (c>99/100, x≥−1), hence |x|<2δ. Actual opposite pair of middle rays X,−Y now distinct unit endpoints with half sine s′=|x|<2δ<10^−6. The same protected #1694 result forces both unit middles again (only one nonunit axis). Thus both are literal equal-radius reflected outer strict charts, so actual protected uniqueness gives same endpoint angular gap, s′=s. Original middle triangle gives 2s v=2x²(1+(δ/t)ℓ_AX)<2x²/t (ℓ_AX<1). Hence t v<|x|, impossible since t>14/15, |x|<2δ<10^−6 and v>9/10. This is an exact finite contradiction. All cases excluded, proving δ>2^−160.

## 5. Explicit physical integer carrier consequences

For every positive-price label i, own physical cost coefficient n_i min(n_i,k) multiplying B_ii=C_ii−t=δ+||w_i||²≥δ, all other source terms nonnegative and source cap≤1. Thus n_i≤n_i min(n_i,k)≤1/δ<2^160. For any nonzero label i and chosen positive-price zero o, C_io=1>t; exactly one active distinct route, excess B=1/t−t=δ(1+t)/t≥2δ. Its source coefficient k n_source≥k, thus k≤1/(2δ)<2^159. If Z positive-price zero labels, each pair C=1 strict, all distinct W; minimum W among these sources faces all other Z−1 active zero routes, each excess≥2δ and coefficient≥1, giving Z−1≤1/(2δ)<2^159, hence integer Z≤2^159. Also prior m-cap δ≤1/(2m+1) bounds m<2^159 (a stronger separate bound from #1694 exists). All these are explicit exact positive-price dimensions/label-count constraints, not a practical-sized enumeration nor bounds on zero-price labels.

The proof uses actual prior finite carrier and geometry, integer source caps and exact polynomial/Bernstein certificate. No assumption actual branch sizes bounded beforehand; the consequence comes after δ bound. No full finite-t exclusion or unrestricted RT claim.
