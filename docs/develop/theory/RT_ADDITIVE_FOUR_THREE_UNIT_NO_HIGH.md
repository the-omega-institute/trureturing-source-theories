# Additive ordered planar 4-vector lemma: three unit norms forbid a high fourth

Dec31 2026. Actual normalized t→1 residual local geometry from #1632,#1637,#1652. New purely algebraic theorem extending the all-four-unit additive Gram classification: ordered four real planar vectors, additive normalized gains and consecutive increments in [0,1], ANY three squared norms=1 ⇒ fourth squared norm≤1. No positive balance needed for this algebraic result, and includes degenerate antipodal/coincident limits. Consequence for actual arbitrary radial levels: along any unbounded-axis CP-gap sequence, a persistent high outlier cannot be the sole persistent nonunit axis; positive high–near-unit true contacts require another nonunit axis separated from1 by a fixed tolerance. No unrestricted RT or all-outlier closure.

## 1. Exact algebraic lemma
Let v1,...,v4∈R², a_i=||v_i||²≥0. Put ℓ_ij=1+v_i·v_j for i<j, assume additive ordered triangles ℓ_ik=ℓ_ij+ℓ_jk, all i<j<k. Write p=ℓ12,q=ℓ23,r=ℓ34∈[0,1]. Thus ℓ13=p+q,ℓ24=q+r,ℓ14=p+q+r. Assume three of a_i equal 1. We show fourth≤1.

Set d1=v2−v1,d2=v3−v2,d3=v4−v3. Exact dot subtraction using additivity gives
 d1·d3=0,
 d1·d2=−(1+a2), d2·d3=−(1+a3).
Since a_i≥0, d1,d3 nonzero. They form orthogonal spanning pair in plane even if other geometry degenerate. Let L1=||d1||²=a1+a2+2−2p>0, L3=||d3||²=a3+a4+2−2r>0. Exact coordinate readouts:
 v1·d1=p−1−a1, v2·d1=a2+1−p, v3·d1=v4·d1=−p;
 v1·d3=v2·d3=r, v3·d3=r−1−a3, v4·d3=a4+1−r.
Thus norm decompositions
 a1=(a1+1−p)²/L1+r²/L3,
 a2=(a2+1−p)²/L1+r²/L3,
 a3=p²/L1+(a3+1−r)²/L3,
 a4=p²/L1+(a4+1−r)²/L3.
Reverse the whole order if unknown is position3/4; hence may suppose a3=a4=1 and one of a1,a2=1 (other unknown A). Then L3=2(2−r)>0 and second-pair unit norm gives p²/L1=r/2. First-pair unit norm gives separately
 1=(2−p)²/L1+r²/[2(2−r)].
If p=0 then r=0, conversely r=0⇒p=0. First-pair formula then 1=4/L1⇒L1=4⇒A=L1−3+2p=1.
Otherwise p,r>0, L1=2p²/r and substitute:
 r(2−p)²/p² = 2−r²/(2−r).
For fixed r>0 the left strictly decreases in p∈(0,1]. At p=r its excess over RHS is exactly
 [(2−r)^3−r(4−2r−r²)]/[r(2−r)] =8(1−r)²/[r(2−r)]≥0.
Hence p≥r, strict for r<1. In particular p≥r≥r²/(2−r) for r≤1. Using displayed equality again,
 r(2−p)/p² = [2−r²/(2−r)]/(2−p) ≥1.
So p²≤r(2−p), hence L1≤2(2−p). But L1=A+3−2p, yielding A≤1, strict for 0<r<1. At r=1,p=1,L1=2,A=1. Reversal covers unknown in second pair, no separate sign/rank case. This yields exact stronger norm classification: equality only zero-zero or one-one endpoints p,r (then all-four-unit classification #1652 fixes q=1 or0), otherwise unknown norm<1. This proof requires only planar additivity, consecutive in [0,1], three unit squared norms. No assumption of genuine actual limiting row; applicable to local selected limits.

## 2. Actual finite consequence for high outlier / near-unit positive pair
Fix a high gap ε>0 and positive dot bound c>0. Suppose actual normalized arbitrary-level reciprocal planar row has selected distinct-axis high feature A with ||A||²≥1+ε and near-unit feature B, A·B≥c. Then there exist η>0,δ0>0 (depending ε,c and universal radius cap) such that when δ≤δ0 and B squared radius∈[1/(1+η),1+η], EVERY true atom containing selected pair has at least one additional non-near-unit feature (squared radius outside that band). This assertion uses compactness and exact local lemma, no explicit constants claimed.

If not, along η_n,δ_n→0 choose offending actual true atom with all other nonzero features near unit. Actual selected positive distinct-axis pair has strict C>t, forces genuine true contact. Pair-only zeros, paired antipodes and duplicate supports cannot occur with selected positive distinct-axis pair by actual #1599,#1632,#1652; residual has exactly3 or4 distinct nonzero rays. Consecutive normalized gains in[0,1] by actual consecutive strict negative dots. Extract bounded normalized vectors (A cap<20 suffices), fixed atom size/order, rotate as needed. Selected A limit norm≥√(1+ε)>1, other features unit; positive dot≥c. Actual normalized ordered triangles ℓ_ac=ℓ_ab+ℓ_bc+(δ/t)ℓ_ab ℓ_bc pass to additive identities. Four rays contradict §1.

Three rays: selected positive pair endpoints A,B, as consecutive strict negative. Actual positive balance forces third middle X in opposing cone between endpoints' antipodes. Taking limit preserves closed cone because selected A·B≥c and B unit; possible coincident limiting endpoints cause no issue (then opposite cone degenerates to one direction). In limit X unit, its negative sum projection −(A+B)·X on that closed cone is at least min(R+cosγ,1+R cosγ)>1, where R=||A||>1 and γ minor angle∈[0,π/2), cosγ>0. Derive by minimizing positive cosine on closed angular interval of length≤γ<π/2, endpoints opposite A or B; no interior minimum. Thus inner gain ℓ_AX+ℓ_XB=2+(A+B)·X<1 while outer ℓ_AB=1+A·B>1, contradict additive triangle. Therefore no such all-other-near true atom.

Additional feature necessarily on a DISTINCT axis from A,B because true support of selected distinct-axis positive pair has no paired axis or duplicate block. If its squared radius<1/(1+η), actual reciprocal partner high squared radius>1+η on that axis; otherwise itself high. Thus high–unit contact forces another actual high axis at quantitative nonzero radial separation.

## 3. At least two persistent radial outlier axes in unbounded m regime
Use new arbitrary-level bulk concentration proof §4: along any hypothetical m→∞ actual rows, there are two near-unit axes asymptotically orthogonal (selected all-near co-contact), while maximal A>32/25 uniformly by new arbitrary-copy/level near-isotropy theorem. Pick maximal high feature A. Against two near-orthogonal unit directions, at least one absolute normalized projection ≥||A||/√2−o(1) (exact by orthogonal projections after limit). Choose corresponding actual reciprocal sign B to make positive dot; near-unit radius tends1, so A·B≥1/2 for sufficiently late rows. Distinct axis since A squared norm>1.28 while B tends1. Thus §2 with ε=7/25,c=1/2 supplies a fixed η>0 and actual true contact requiring an additional non-near-unit feature on distinct axis. Consequently at least TWO actual high axes have squared radius≥1+min(7/25,η)>1 for all sufficiently large m (uniform via contradiction). No bound on how many more persistent axes; no assumption every high feature reaches both bulk clusters.

Companion exact replay verifies additive difference and coordinate formulas abstractly on rational additive gain/norm arrays, the key polynomial 8(1−r)²,; no actual optimal-row realization inferred. No compiler or remote.
