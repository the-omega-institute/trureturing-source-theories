# Physical Kramers-clock pair excludes a same-antiunitary quartet, with arbitrary remaining orientations

Author contribution: exact analytic link classification and extension of the internal full literal chart nonexistence to any additional same-S bases, without their having a clock. Contains both the direct clock-triple fourth argument and stronger clock-pair theorem; the latter subsumes the former. Written theorem and exact finite replay, not kernel verification. No claim all common-S pairs have a clock, all quartets share S, or unrestricted MUB6.

Prior-literature boundary: the clock pair itself is equivalent to a transposed Fourier-family pair. Indeed in actual paired coordinates its columns are ω^(ja)(p_j,r_j) and ω^(−ja)(−conj r_j,conj p_j), each |p_j|=|r_j|=1/√6. Common row rephases make the first orbit's seed entries both positive; the second becomes (−E_j,E_j) times the common positive scale and inverse character, where E_j is a unit phase. Relabel its characters and normalize E_0 by column phase. This is exactly a Fourier-family paired-column form, as in the earlier physical bridge to Jaswal. Jaming et al. (https://arxiv.org/abs/0902.0882) already exclude Fourier-family pairs in arbitrary quartets, not just common-S. Our contribution here is the structural internal proof using the complete literal chart and the unrestricted orientation link classification; the known external Fourier-pair exclusion is not a first-result or global KPI.

<a id="generic-v1"></a>

## Theorem and precise scope

Let A,B,C be three actual MU bases in C6 with a common physical square-minus-one antiunitary S and a physical cubic clock diagonal in A whose actual ray permutations on each of B,C are two 3-cycles. There is **no** fourth actual MU basis D compatible with the same physical S (basiswise ray preserving), regardless of whether D respects any clock. In particular any hypothetical actual common-S quartet cannot contain a common physical Kramers-clock triple for that S. This is strictly a larger fourth-basis obstruction than the earlier complete literal all-four-clock chart. It does not assert that every common-S triple has a clock, nor that every possible quartet has a common S.

Source prerequisites: the physical common Kramers-clock iff, the full variable-orientation common-J chart, and the independent complete actual ScaledRows/RowCompatible nonexistence theorem (MUB_RELATIVE_MEAN_ELLIPSE §28). The only invocation of the prior literal no-go is on the exactly characterized balanced/balanced case below. All unbalanced cases are excluded by new analytic steps.

## 1. Normalize physical triple and track the fourth orientation

The physical Kramers-clock theorem pairs and rephases solely actual rays of B,C, yielding literal quaternionic D_b F3 and D_c F3 with standard physical orientation I in their index pairs, while A is standard quaternion frame with its actual pairs. The common-S fourth D is quaternion MU to A, hence abstract quaternion order-three Hadamard, which can be written D_d F3 D_r by the elementary dephase classification. This is only a frame representation: retain the actual D column-pair orientations determined by r. Apply common left D_b* to every actual basis and absorb frame-diagonal gauges consistently. Now B=F3, C=D_U F3, D has quaternion frame D_V F3, where U,V consist of three unit quaternions; B,C still have actual fixed physical orientations I, D has arbitrary nonzero imaginary orientation vectors n_j, and the relative C-D array is W_i=U_i*V_i. In particular U=V W* rowwise. No A-ray gauge is used to alter actual relative overlaps of B,C,D.

For a link from an axial frame B (or C) to D, write the unit quaternion rows Q_i=α_i+β_i J (Q=V or W), normalized Fourier components A_k=Σ_i α_i ω^(ik), B_l=Σ_i β_i ω^(il), ω=exp(2πI/3). Quaternion MU implies constant squared masses |A_k|²=3a, |B_l|²=3b, a+b=1, by the bijective two-frequency split k=j−p,l=−p−j=k+j mod3. The quaternion overlap h_{pj}=(A_k+B_l J)/3. The actual physical gate is n_j perpendicular to h_{pj}* I h_{pj} for all p. Its axial coordinate and transverse complex coordinate, after a common positive scale3, are exactly
(a−b, 2I sqrt(ab) conj(x_k)y_{k+j})
when a,b>0, x_k=A_k/√(3a), y_l=B_l/√(3b) unit phases. The formula follows from quaternion multiplication h* I h = (|α_h|²−|β_h|²)I + (2I conj(α_h)β_h)J. It also applies at endpoints by taking transverse coordinate zero. Thus d_j must be orthogonal to three known equal-latitude directions for each j. The same d_j is used for both links, in the retained D frame.

## 2. Any balanced link would force the already excluded literal balanced/balanced chart

Suppose a=b=1/2. All three directions are nonzero transverse. For fixed j, rank1 means their complex phases are equal modulo sign, i.e. conj(x_k)^2 y_{k+j}² is constant over k. If this occurs at two distinct j,j', division gives y_{k+j'}²/y_{k+j}² constant in k; since j'−j generates Z3, y_k² is a geometric cubic modulation. The rank1 equation gives x_k² the same modulation. Taking its unique cubic square root yields x_k=x0 s_k ζ^k and y_k=y0 t_k ζ^k with signs s_k,t_k∈{±1}, same ζ=ω^r. Then inverse Fourier squared row magnitudes in either component are (3/2)/9 times the squared Fourier magnitudes of the three signs. If all signs equal, the sole occupied row has mass3/2, violating unit quaternion row norm. If signs mixed, the masses in row r and other two rows are respectively 1/6,2/3,2/3, because the sum of signs has modulus1 and the other two Fourier sums modulus2. Both components have the same low row r, so their row norm sums would be 1/3,4/3,4/3, again impossible. Thus rank1 occurs at most once. At least two n_j must be purely axial (orthogonal to a full transverse plane).

A nonzero axial n_j on D forces the other link also have equal component masses, since axial coordinate a'−b' of every corresponding h* I h must vanish. With both links balanced, the Fourier component masses of U,V,W are exactly 3/2 each (U is balanced since B,C physical orientations I). These unit rows are precisely the already excluded literal actual ScaledRows/RowCompatible after scaling by √6. This need not change D's actual orientations: the earlier chart exclusion is an algebraic contradiction on those rows with these masses; equivalently selecting all axial D orientations would produce the forbidden literal chart. Consequently **both links V,W must be unbalanced**.

## 3. Classify an unbalanced link by phase collisions

Endpoints a=0 or b=0: every known direction is axial, so all n_j must be transverse. One quaternion component of Q is identically zero; call this type endpoint.

Interior 0<a,b<1, a≠b: the known three directions for each j have the same nonzero axial coordinate and nonzero transverse radius. Three distinct transverse points on a circle are never collinear. Thus these three spatial vectors span rank3 unless at least two transverse phases coincide. A necessary condition for each j is a collision among {conj(x_k)y_{k+j}: k=0,1,2}. Define adjacent unit ratios X_i=x_{i+1}/x_i, Y_i=y_{i+1}/y_i, with products1. A collision is equivalent to X_i=Y_{i+j} for some i, since every pair of indices of Z3 is an oriented cyclic adjacent pair. Hence every offset j must be covered by such an equality.

**Ratio collision lemma.** If sequences X,Y of three unit phases each have product1, and every offset is covered, then either one sequence is constant (necessarily a cubic root) and the other contains that value, or neither constant and Y_j=X_{c−j} for some c∈Z3.

Proof: If both sequences have all distinct entries, there are at most three equalities; all offsets covered requires all three entries matched, and the unique matching permutation has three distinct offsets. Every permutation of Z3 is affine ±1, and only a reflection has three distinct offsets. If one has multiplicity pattern (x,x,z) and the other all distinct, at most three matches occur; if both values present, the two matches for x cover two offsets and the missing offset would be the singleton z index matched to the other sequence's x, not its z. Thus cannot cover. If both have multiplicity2, write (x,x,z) and (y,y,w). When x=y, product1 implies z=w, and the sequences are reversals up to cyclic shift. When x≠y, the only way to have ≥3 matches is both cross-multiplicity matches x=w,z=y, but product equations x²y=xy²=1 force x=y, contradiction. Remaining singleton matches have ≤2 total. Constant case is immediate. This exhausts all equality patterns; no assumption that the phases are roots of unity. ∎

### 3a. Sparse interior type (one constant ratio)

If X_i=x is constant, x³=1 and x_k is proportional to x^k. Then inverse Fourier α has exactly one nonzero row, and β occupies its complement with unit magnitude there. The case Y constant is symmetric. Both ratios constant would need same constant for offset coverage; then both components supported on the same single row, violating unit row norm on the other two. Thus a genuine sparse interior link has one geometric Fourier phase sequence and the other not geometric with that ratio. In fact the other cannot be geometric at all (different constant fails offset coverage). For each j the set of transverse phases consists of exactly two distinct values: at least one collision, not all equal. If x_k geometric, the entire phase set for j is x^j times the phase set for j=0, via replacing k+j by l. If y_k geometric the same holds. Since axial coordinate nonzero, two distinct transverse points produce two independent spatial vectors. Therefore the perpendicular line is unique and its direction rotates in the transverse plane by x^j from its direction at j=0, with unchanged axial coordinate. It is either all transverse (if its axial coordinate is zero) or all mixed with nonzero transverse component (a pure axial line could not be perpendicular to a mixed vector). In the mixed case normalize axial coordinate of each n_j to1; then its transverse complex coordinate is a nonzero constant times a linear cubic modulation x^j. In both endpoint and sparse cases one component of Q_i is supported on at most one original row.

### 3b. Generic interior type (neither ratio constant)

The reflection case of the lemma implies y_l=γ conj(x_{c+1−l}) for a common unit γ, by comparing adjacent ratios. Inverse Fourier then gives β_i equal to a common nonzero scalar times conj(α_i) times a cubic linear modulation. Unit Q_i row norms force |α_i|²=a and |β_i|²=b at every i. Thus α_i/√a is a unit complex triple with constant Fourier mass3. The exact unit-autocorrelation classification gives α_i/√a = unit scalar times ω^(ε i²+v i), ε=±1,v∈Z3: cyclic adjacent unit products sum zero, product1, hence a permutation of cubic roots; six possibilities modulo common scalar, all chirps. β_i/√b has opposite quadratic exponent and possibly different linear exponent. Solve two linear exponents in Z3 to represent
Q_i=ω^(r i) q ω^(ε i²+t i), q=α0+β0 J with |α0|²=a,|β0|²=b, r,t∈Z3.
This description includes all generic links satisfying the physical collision necessity.

Let G_ε=Σ_i ω^(ε i²)=ε I√3. Completing square gives
A_k=α0 G_ε ω^(−ε(r+t+k)²),
B_l=β0 G_{−ε} ω^(ε(r−t+l)²).
Thus the transverse unit phase of the known directions is a common phase −I conj(α0)β0/|α0β0| times ω^e(k,j), with
e(k,j)=ε[(k+r+t)²+(k+j+r−t)²].
For each fixed j this quadratic takes two distinct values mod3; its unique missing root exponent is ε(1−(j+t)²), as follows by completing its square (coefficient 2ε=−ε). Write missing unit transverse phase
m_j=−I conj(α0)β0/|α0β0| · ω^(ε(1−(j+t)²)).
Each present unit phase z satisfies Re(conj(m_j)z)=−1/2. The two mixed known directions are independent, and their unique perpendicular line with axial coordinate1 has transverse coordinate exactly
w_j=(a−b)/sqrt(ab) · m_j.
Indeed their dot is (a−b)+2√(ab) Re(conj(w_j)z)=0. This line is always mixed with nonzero transverse and axial coordinates; those coordinates are exact, no square-root approximation.

## 4. No generic link can occur

If one link generic, its prescribed n_j lines are all mixed. They cannot agree with an endpoint link, whose required lines are transverse. They cannot agree with a sparse interior link: if sparse lines transverse there is immediate contradiction; if mixed normalize axial to1 and compare the nonzero transverse coordinates. A generic quadratic chirp ω^(ε(1−(j+t)²)) cannot be a constant times a linear cubic modulation for all j, since their exponent difference has nonzero quadratic coefficient in Z3 (evaluation at j=0,1,2 proves this). Thus any generic V or W would require the other also generic.

Suppose both generic, write V_i=ω^(r i)qω^(ε i²+t i) and W_i=ω^(r' i)q'ω^(ε' i²+t' i). The actual same n_j with axial normalized to1 forces their transverse chirps to agree up to a constant independent of j. Comparing exponents at 0,1,2 yields ε=ε' and t=t' mod3 (ε,ε'∈{±1} are distinct residues). Therefore
U_i=V_i W_i*=ω^(r i) q q'^* ω^(−r'i).
The two complex components of U are each a constant times a pure linear cubic character (possibly zero), so their Fourier profiles are supported on at most one frequency. This contradicts the physical balanced B-C condition: both Fourier component profiles must be constant nonzero squared mass3/2. Consequently neither link is generic.

## 5. Both endpoint/sparse links are impossible

Only endpoint and sparse types remain on both V,W. Each has one component supported on at most one original row (empty at an endpoint). Outside the union of their two exceptional row supports, V_i,W_i are pure in their respective dominant quaternion component (either complex or complex times J). If both dominant types agree, V_iW_i* is purely complex and the β component of U_i vanishes outside that union; if opposite, V_iW_i* is purely J-component and α vanishes there. In either case one component of U is supported on at most two original rows.

A scalar length-three sequence with exactly two nonzero entries has cyclic autocorrelation equal to a single nonzero product, and cannot have constant Fourier mass. With at most one nonzero entry, constant Fourier squared mass is at most1 because every individual component of a unit quaternion row has squared modulus≤1. Both contradict the required constant Fourier squared mass3/2 of each U component. This excludes every remaining endpoint/sparse case, including coincident or empty supports.

Sections 2–5 exhaust all possibilities for both V and W. Hence no actual common-S fourth D can extend the stated common physical Kramers-clock triple, even with arbitrary D orientations and no clock on D. A remaining common-S quartet candidate must have no common physical Kramers-clock triple for that S, and by the separate common-complex-subfield theorem all its triple quaternion holonomies must also be nonabelian.

## 6. Exact replay and evidence

Analytic proof above, with exact finite controls only as independent replay, not numerical theorem evidence: 60,709 exact adjacent-ratio collision panels in cyclic groups of orders2..12 (the proof itself covers all unit phases),192 balanced sign/modulation exclusions in Z[ω],54 generic missing-root formulas,36 generic signature comparisons,18 generic/sparse linear comparisons,64 endpoint/sparse support union cases. Author exact EXIT0. Independent mathematical proof and full exact replay PASS (clock-triple theorem). No assertion about arbitrary common-S triples with no clock, or unrestricted MUB6.

# Stronger theorem: one physical Kramers-clock pair already excludes a common-S quartet

## Statement

Suppose A,B are actual complex MU bases in C6 with a common physical square-minus-one antiunitary S and one physical cubic clock diagonal in A whose actual ray action on B consists of two 3-cycles, compatible with that same S and corresponding paired eigenvalue labels. Then there is no actual complex MU quartet containing A,B and sharing S, even if neither further basis admits the clock. This strictly subsumes the preceding triple-clock fourth theorem. It does not assert that every common-S pair has a physical clock (the exact no-clock pair counterexample rules that out), nor that every hypothetical quartet shares S.

## 7. A clock pair fixes the orientation geometry of one frame

Use the physical packet iff relative to A to express B=D_b F3 as a literal quaternion matrix with physical orientation I on every column pair. A is standard paired frame and all further same-S actual bases are quaternion Hadamards relative to A. Apply the common left quaternion unitary D_b* to all actual bases, and represent the resulting diagonal A quaternion frame again by I_3, retaining its three actual orientations a_i. Now B=F3 with actual orientations I, while A-B quaternion overlaps are complex nonzero, so every a_i must be transverse to I. Each further same-S basis C has quaternion frame D_U F3 and arbitrary actual orientations c_j, with its quaternionic diagonal right gauge retained in c_j. D similarly has quaternion frame D_V F3. This is the same actual physical overlap convention as above.

We prove that every possible such C must have **balanced Fourier component masses** on B-C. Use the complete interior/endpoint link classification of section 3. Let h=B-C quaternion overlap, U_i=α_i+β_i J, component fractions a,b.

## 8. All unbalanced B-C types contradict physical A-C mutual unbiasedness

### Endpoint

If a=0 or b=0 every U_i is purely complex or purely J-component. Conjugation by such unit quaternion preserves the transverse plane (it fixes or negates the I-axis). Thus v_i=U_i* a_i U_i is nonzero transverse. C orientations c_j are all nonzero transverse by the B-C endpoint gates. But the A-C gate for overlap U_i ω^(ij)/√3 is Re(conj(v_i) ω^(2ij) c_j)=0 in transverse complex notation. All nine nonzero complex expressions are purely imaginary. The ratio of any opposite minor products of these expressions cancels v,c factors and equals ω^(2(i−k)(j−l)) for distinct rows i,k and distinct columns j,l, a nonreal cubic root. This cannot be real as a cross ratio of four nonzero purely imaginary complex numbers. Contradiction.

### Sparse interior

One component of U is supported on a single row r, and U_i is purely in the other component for each i≠r. The geometric Fourier phase ratio of the sparse component is exactly ω^r (by inverse DFT). By section 3a the C orientation line at j is the rotation of its line at j=0 by ω^(rj) in the transverse plane, with axial coordinate unchanged. Choose nonzero homogeneous representatives accordingly. The common line is either mixed or transverse, but not axial, by the unbalanced B-C gate. For i≠r, v_i=U_i* a_i U_i is transverse again. The A-C equations require v_i perpendicular to the three vectors obtained from c_j by conjugation with ω^(ij); their transverse factors combine to ω^((r+2i)j)=ω^((r−i)j), a nontrivial cubic rotation. If c_j is mixed, the three resultant vectors span3 (constant nonzero axial, 3 distinct circle points). If c_j is transverse they span the transverse plane, so v_i would need be axial. Both contradict its nonzero transverse value. Therefore sparse interior impossible.

### Generic interior

Section 3b gives U_i=ω^(ri) q ω^(εi²+ti), q=α0+β0 J, a=|α0|²,b=|β0|², δ=a−b≠0, and unique homogeneous C directions with axial coordinate1:
c_j=(1, C0 ω^(ε(1−(j+t)²))),
where C0=−I δ conj(α0) β0/(ab) is nonzero.
Let a_i'=ω^(−ri) a_i ω^(ri), still nonzero transverse. The A-C equations say q* a_i' q is perpendicular to the directions obtained by conjugating c_j with ω^(εi²+ti+ij), which are axial1 and transverse C0 times the exponent
ε(1−(j+t)²)−εi²−ti−ij = ε−ε(j+t−ε i)² mod3.
As j varies, the two present roots of that phase set are 1 and ω^ε, with missing ω^(−ε); the two directions span2. Thus the unique perpendicular line, normalized at axial1, has transverse coordinate
w'=2 C0/|C0|² · ω^(−ε)
= −2I conj(α0)β0/δ · ω^(−ε).
Call this unit-scale representative v'=(1,w'). Its dot with each of the two known directions is 1+2Re(ω or ω²)=0. The actual nonzero q* a_i' q must be a real multiple of v'. But the axial coordinate of q v' q* equals
(q* I q)·v' = δ + Re(conj(2I conj(α0)β0) · w')
= δ − (4ab/δ) Re(ω^(−ε))
= δ+2ab/δ=(a²+b²)/δ ≠0.
Hence every nonzero multiple of q v' q* has nonzero axial coordinate, contradicting that a_i' is transverse. This rules out the generic interior branch for both ε signs and all parameter values.

Every unbalanced case is excluded. Consequently the B-C link has a=b=1/2, and by the balanced rank lemma of section 2 at least two C physical directions are axial. This entire implication required only the clock pair A,B; no clock on C.

## 9. Finish arbitrary common-S fourth with only the clock pair

If an actual common-S quartet A,B,C,D extends the clock pair, apply section 8 to C and D separately: the B-C and B-D arrays U,V are balanced, and each of C,D has at least two purely axial directions. Choose any axial direction from C and any axial from D. Their quaternion overlap is a nonzero entry of F3* D_W F3 with W_i=U_i* V_i. Quaternion MU guarantees constant component mass profiles 3a',3b' for this pair, and the axial-axial physical gate at the chosen overlap forces a'−b'=0. Hence W is also balanced. The actual quaternion rows U,V,W now satisfy the strictly literal already-excluded ScaledRows/RowCompatible profile (all six component Fourier magnitudes squared3/2 before scale), contradiction.

Therefore a hypothetical common-S quartet could not contain even a physical Kramers-clock pair compatible with S. This larger result is analytic, uses the complete prior full literal chart only at the final balanced/balanced/balanced gate, and retains arbitrary actual physical orientations on both additional bases. The previously proven clock-triple fourth theorem is an independent more direct consequence of the link classification, included above; no duplicate PR or double-count of this implication.

## 10. Additional exact replay

The shared replay adds18 generic A-C phase exponent/missing-root panels and216 exact rational quaternion controls of the axial obstruction δ+2ab/δ, with Q(sqrt3) arithmetic (every sampled nonzero δ gives the exact nonzero expression, while the analytic identity covers all δ≠0), and6 sparse nontrivial modulation checks. Author exact EXIT0. Independent nonauthor mathematical review and complete exact replay EXIT0.

## 追加锚（本行以下为增补区）
