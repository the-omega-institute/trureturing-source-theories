# Reflected odd Fibonacci harmonic pole pivots improve unconditional non-WSS density above 17.62%

## Exact statement and scope

Let W be the set of Fibonacci Wall–Sun–Sun primes p>5, and λ=liminf_{X→∞}|W^c∩[2,X]|/π(X). Unconditionally,

 λ ≥ 3006559854841835664526067369/17059553556324895736177543850 > 881/5000 = 17.62%.

This is a strict improvement of more than two percentage points over our protected #2155 >15.44% (14% relative conservatively), from a new literal **reflected odd pole** rank reduction, with the same matrix determinants, index aspect ratio, clearing budget, test function cap, cutoff and five rational scales. No numerical parameter optimization is responsible. In addition, for EACH of the split/inert prime classes C in Q(√5),

 liminf_{X→∞} #(C∩W^c∩[2,X])/π_C(X) ≥ 370889737/12285000000 > 3%.

This improves protected #2179 >1.98% separately. Same theorem dossier, not a separate KPI or a proof of WSS existence/nonexistence. No RH or abc assumptions.

Prior and library-first: actual protected source-theories/dev at readback, public #2155 WSS_LITERAL_POLE_SCHUR_DENSITY.md §6, #2179 WSS_SPLIT_INERT_SEPARATE_NON_WSS_DENSITY.md, #2082 WSS_COMPLEMENTARY_PARITY_DETERMINANT_DENSITY.md, #2135 WSS_DYADIC_DETERMINANT_DENSITY.md, #2141 WSS_DOUBLE_REFLECTION_DENSITY.md. Organization index commit 5bdcf816a6baa613f483397047a7347a1837231f includes prior core sources and #2179; trureturing code index 6da4e3c7f9f3c09070e4cc56390586ec0e9378b3 has Problems/wall-sun-sun-golden-unit-lift.md, D5/S3/Arith/Primes/WSS/ParityRankBaseline.lean, Shi 2026 actual golden p-lift library, phase/rank obstructions with precise missing compatibility; none proves existence. Books' example-primer/en/ch02-lucas.md distinguishes Wall's question. Primary Sun/Williams alternating harmonic congruence, Nishibuchi arXiv:2612.24870v2 (global >4.07%), and Ogarko arXiv:2612.36233v2 (base-2, pole Schur, reflection, multiscale) explicitly credited. Our novelty is using the same WSS harmonic factor indexed by even m through its odd literal representative p−m, including shared-square double pivots. Existing #2155 retained only even literal T∩I and paid all omitted odd indices as arbitrary rows and columns. Targeted public searches for Nishibuchi / reflected odd harmonic pole / Schur / density 17.62% returned the original arXiv 2612.24870 and related WSS or primitive-divisor work, not this construction. The original conjecture is explicitly recorded in Open Problem Garden https://garden.irmacs.sfu.ca/op/fibonacci_divisibility and remains untouched as a complete solution. Bounded priority; no historical-first or public-problem closure claim.

## 1. Actual matrices and regular arithmetic (unchanged donors)

Let L be multiple of three, I={odd 1≤a≤4L/3} ∪ {even 2≤a≤2L/3}. Define
 S_{d,c,e}(a,j)=Σ_{k∈Z, |dk−c|<da, k≡a+e mod2}(d/|dk−c|)^j,
 D(a,j)=S_{3,1,0}(a,j)−S_{5,c,e}(a,j), with (c,e)=(1,0) original or (2,1) companion.
 Let K_aa=D(a,2), K_ab=2a(D(a,1)−D(b,1))/(b²−a²), and symmetric S_ab=K_ab/(2a).

By #2082 and #2155 both actual rational determinants are nonsingular; A=diag(L_a)Kdiag(L_a) is their actual integer clearing with log|det A|≤(89/27+o(1))L² individually. For p²>10L, w_a=v_p(L_a) is 0 or 1; it is 1 whenever a denominator in the literal D has a p-factor or outer clearing occurs. At such a p, the exact outer condition is p≤max(a+2L/3,a/2+2L/3) for odd a, p≤a+4L/3 for even a. These are the donor clearing rules, not altered.

Shape 1 is p≡±1 mod5 in original, p≡±2 in companion; shape 2 is the other case. Define
 (α,β,τ,ε,d_e,d_o)=(1/5,1/3,2/3,−1,5,3) in shape 1, or (1/3,3/5,2/5,+1,3,5) in shape 2.
 T={even m: αp<m<βp}, J={a∈I: a<τp if odd, a<αp if even}.
 All J indices and all T indices are p-units less than p and J∪T has distinct squares modulo p (donor #2155 §1): equal parity cannot sum to odd p, mixed sums involving odd regular and even T below p by τ+β=1, and all differences nonzero. J has no harmonic poles. Let λ_a=p^{w_a} mod p on J and U={a∈J:w_a=0}, with parity subsets U_o,U_e. The literal congruence on J×J is (donor #2155 §2)
 S_ab= ε Σ_{m∈T} 2m/[(m²−a²)(m²−b²)] + parity residual (mod p).
 For a≠b the residual is 2ε(H_a−H_b)/(b²−a²), where H_a=Σ_{αp<k<βp, k≡a mod2}1/k, and zero on the diagonal. It always vanishes on same-parity blocks, and identically if p∈W by Sun/Williams. All denominators in this identity are legal. Below fix p>13 with p²>10L.

## 2. Reflected literal poles and exact square blocks

For each m∈T allow its even representative m if in I and its odd representative `p−m` if in I. Put V_m={m,p−m}∩I, discard empty V_m, and let P be the disjoint union of V_m. All V_m indices are less than p and p-units. No member is in J: even m>αp, odd a=p−m>τp because τ=1−β. Every V_m consists of one or two indices, sharing the square residue of m, and different V_m have disjoint square residues, also disjoint from J. Thus the **only** collisions in retained J∪P are the two members of a double representative.

The existing even representative residues from #2155 are pD(m,1)=ε d_e, p²D(m,2)=ε d_e² mod p. Each m in T has exactly one p-pole. Here is the new odd representative verification. Its index a=p−m belongs to (2p/3,4p/5) in shape 1 or (2p/5,2p/3) in shape 2. All its literal denominators |dk−c| (integers) are even, by actual parity, so a p-pole is an even multiple ℓp. For d3,c1 minimal even multiple is 2p for every p>3. For d5, when shape 1, minimal even multiple for odd a is 4p: original split has sp≡±1 mod5 with s even, companion inert has sp≡±2 mod5 with s even. When shape2, d5 minimum is 2p by the swapped congruences. Thus shape1 a in (2p/3,4p/5) has exactly one d3 pole at 2p (since d3 a<12p/5<4p) and no d5 pole. Shape2 has exactly one d5 pole at 2p (since d5 a<10p/3<4p) and no d3 pole. In each case only one signed denominator represents that magnitude: ±c mod d distinct, and parity is preserved by the fixed signed choice. As p²>10L all actual denominators have valuation at most one. Therefore the actual reflected residues are
 pD(a,1) = −ε d_o/2,
 p²D(a,2) = −ε d_o²/4 (mod p).
 Both w_m and w_a are 1 for included poles by actual clearing.

Normalize the retained submatrix of A by p-unit diagonal row factors 2a and unit parts of L_a, and columns by unit parts of L_a. Its reduction is B_ab=p^{w_a+w_b}S_ab mod p. Distinct V_m blocks have offblock entries zero (p² times at most a simple pole, denominator unit). For a∈V_m, x∈J,
 B_xa=B_ax=−λ_x t_a/(m²−x²),
 where t_m=εd_e and t_{p−m}=−ε d_o/2. This is exact because p times D(x,1) vanishes.

Single even pivot B_mm=ε d_e²/(2m), single reflected odd pivot B_aa=−ε d_o²/(8a)=ε d_o²/(8m) modulo p. Inverting either single pivot gives exactly the same harmonic Schur term:
 B_xa B_aa^{-1} B_ay = ε·2m λ_x λ_y /[(m²−x²)(m²−y²)].
 In particular the reflection changes the sign of the residue ratio by the sign of a≡−m, so the coefficient is not a negative or doubled correction.

For double V_m={m,a}, a=p−m, the offdiag B_ma equals
 [pD(m,1)−pD(a,1)]/(p−2m) = −ε(d_e+d_o/2)/(2m) mod p.
 Its exact 2×2 block is ε/(2m) times
 [[d_e², −(d_e+d_o/2)], [−(d_e+d_o/2), d_o²/4]].
 The displayed inner determinant equals 14 in shape1, 26 in shape2, invertible for p>13. (Thus no unjustified use of diagonal pivots in a collided square.) Both cross columns remain multiples of the same vector with entries λ_x/(m²−x²), so its Schur term has rank at most one and lies on precisely that same harmonic factor. Optional exact coefficient: dividing the Schur term by ε·2m λ_xλ_y/[(m²−x²)(m²−y²)] at the symbolic coefficient level gives 2d_e(d_o/2)/(d_e(d_o/2)+d_e+d_o/2)=15/14 or 15/13, respectively. A single pivot cancels its factor completely; a double may leave one copy, and it is prudent to count that residual. These facts apply also when λ_x=0.

## 3. Corank estimate including all reflected odd poles

Let Z=|P|, V=number of double V_m, and M=|T|−Z+2V, the number of factors not cancelled by a single pivot (all unrepresented and double-represented indices). The entire P-block is invertible by §2, and after Schur elimination the J×J block is supported on U×U and consists of at most M rank-one harmonic terms, together with the original cross-parity residual. The latter has rank at most 2 min(|U_o|,|U_e|), or zero under W. Thus
 rank(B) ≤ Z + min(|U|,M+2min(|U_o|,|U_e|)),
 and for p∈W replace M+... by M.
 Restoring omitted rows and columns costs at most two per omitted index; one obtains
 v_p(det A) ≥ max(0,2|J|+Z−L−min(|U|,M+2min(|U_o|,|U_e|)))
 and for W the same with min(|U|,M). This proves a literal finite rank gain, not a synthetic improvement in a formal profile. Keeping two representatives rather than one can never weaken the rank-corank bound: Z increases by one, M also increases by one, and the min increases by at most one. The resulting leading profiles happen to coincide with choosing one per square; we prove the more complete finite theorem anyway.

## 4. Exact limiting profiles and stronger lower density

Write x=p/L. Use O=min(2/3,τx/2), E=min(1/3,αx/2), j=O+E, t=(β−α)x/2. Put
 z_E=max(0,min(2/3,βx)−αx)/2,
 z_O=max(0,βx−max(αx,x−4/3))/2,
 v=max(0,min(2/3,βx)−max(αx,x−4/3))/2.
 These count even representatives, odd reflected representatives, and double squares, normalized by L with O(1/L) error. Indeed even m is retained iff m≤2L/3, and odd p−m iff p−m≤4L/3; count even m satisfying each condition. Set z=z_E+z_O, m=t−z+2v. The zero-scale cutoffs remain (regular has no literal pole)
 u_o=max(0,min(4/3,τx,x−2/3,2x−4/3))/2,
 u_e=max(0,min(2/3,αx,x−4/3))/2, u=u_o+u_e.
 Define h=max(0,2j+z−1−min(u,m)), b=max(0,2j+z−1−min(u,m+2min(u_o,u_e))), q=h−b≥0.
 Then §3 says v_p(det A)≥L[b_i(x)+1_W(p)q_i(x)]−O(1) for shape i. Since z≤2t, 2j+z≤(τ+α+β−α)x=x, both profiles vanish x≤2/3 (indeed ≤1). For x≥15, all J=I and U=I, no poles retained, t≥1 so zero. Contributions are disjoint from #2141 reflection prime range [2/123,2/3] and fixed prime 2. The large-prime condition holds for support for sufficiently large L. Exact affine partition integration yields
 ∫h1=169/28, ∫b1=59/84, ∫q1=16/3, max q1=2/3;
 ∫h2=121/52, ∫b2=49/468, ∫q2=20/9, max q2=2/3.
 Therefore B=(∫b1+∫b2)/2=661/1638, ∫qbar=34/9, qbar=(q1+q2)/2. The shape1 profile is unchanged, shape2 is strictly stronger (old integrals h2=125/72,b2=1/792,q2=229/132). Arithmetic is piecewise rational, no float approximations needed.

By the shape exchange between the two actual matrices, same earlier PNT-AP argument gives
 limsup L^{-1}Σ_{p∈W} qbar(p/L)log p ≤ G−B−77/250−69041/10^6, G=89/27.
 Fixed prime and reflection lower contributions are the same **individual** determinant bounds as #2179, using PNT separately over residue classes to get reflection lower 69041/10^6 and fixed dyadic 4/9 log2>77/250. These are not increased or double-counted. The small loss O(1) per prime is o(L²) in log determinants.

Use identical #2155 scale mixture, s_j=(7/32)^j, j=0,...,4, weights s_j/Σs_i. Base L multiple of 3·32^4 makes dilates exact legal multiples of3. Qmix(x)=Σ qbar(x/s_j)/Σs_i, R=79/6, f=min(221/500,running max Qmix). Applying all five determinant bounds and weights gives the same right side budget. Pointwise f·1_non-W+Qmix·1_W≥min(f,Qmix); the ordinary PNT and Abel summation along a liminf subsequence give λ∫f+G−B−77/250−69041/10^6≥∫min(f,Qmix), as in #2155. The endpoint rounding by fixed multiple is o(L), hence the lower natural density, not only a subsequence-weighted statement. The exact profile replay constructs every max/min crossing, interval envelope, dilated knots and affine integral:
 H=∫_0^R min(f,Qmix)=4564024073006457712043011/1288882120714837032960000,
 F=∫_0^R f=14042518464275339125141/2413636930177597440000.
 Thus (H+B−G+77/250+69041/10^6)/F equals the announced fraction and exceeds 881/5000.

For each class separately, use original or companion assigning shape1 to that class. Drop other class's nonnegative W-only term, as in #2179. Since ∫q1/2=8/3, the non-W weighted mass for that class is at least
 Δ=8/3−G+B+77/250+69041/10^6=370889737/2457000000.
 Shape1 support in [0,15], max q1=2/3; choose L=3 floor(X/45), divide count by π_C(X)~X/(2log X). The lower relative density is ≥Δ/5, giving the stated >3% per class. No independence assumption on WSS status or claim all primes satisfy non-W.

## Evidence boundary

The exact replay uses actual rational D and S matrices and actual clearing rule, verifies full integer reductions, unique even/odd poles, double-pivot matrices, exact Schur terms and rank bounds, including omitted collisions; separate synthetic WSS test removes only the exact cross-parity residual, not an empirical WSS prime. Analytic determinant/PNT proof remains written mathematics with exact arithmetic replay, not kernel-formalized. Same original WSS open problem remains open.

## 5. Exact five-scale retuning (same density theorem)

The independent structural reflected odd/double pole theorem proves >17.62% with unchanged predecessor parameters; this supplementary numerical certificate uses those exact new profiles but retunes them. It is the same research result, not a second theorem/KPI or a new rank proof. No claim of globally optimal tuning.

Keep L multiples of 3·128^4. Choose s_j=(21/128)^j (j=0,...,4), weights s_j/Σs_i, cutoff R=187/16, cap 243/500. Then s_j L is a legal integer multiple of 3 for all j=0,...,4. The criterion and determinant inequality are precisely §4 of the sealed reflected-pole note: Qmix(x)=Σ qbar(x/s_j)/Σs_i; f=min(243/500,running max Qmix). Finite dilates preserve the same individual-clearing, dyadic, reflection, and unconditional-rank budgets by weighting with sum 1; integer legal rounding along a liminf X/R incurs fixed absolute O(3·128^4) displacement independent of X, hence o(X), and the ordinary PNT/Abel argument is unchanged. The accepted b and q profiles are unchanged.

Exact affine partitions and integrals (including all knots and crossings, no floating proof) give:
 G=89/27, B=661/1638, dyadic>77/250, reflection>69041/10^6;
 H=∫_0^R min(f,Qmix)=4861979401447321565026384690618811/1353474472921637572665409536000000,
 F=∫_0^R f=597288701044557578327985152181/105165071711082950479052800000.
 Therefore λ≥(H+B−G+77/250+69041/10^6)/F
 =30597507983518115300010735357117527/161429217231312576694704547079958870
 >1895/10000=18.95%.

Retuned replay repeats the main rational profile construction and raw function cross-checks, then exact five-scale areas and legal lattice assertion. This supplements the original/source unchanged 17.62% structural isolation and >3% per split/inert class. Written mathematics and exact arithmetic, not new Lean formalization. Neither WSS existence nor nonexistence settled.
