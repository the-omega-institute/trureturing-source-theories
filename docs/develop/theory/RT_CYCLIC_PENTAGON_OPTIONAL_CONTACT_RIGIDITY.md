# Cyclic five-class contact residual: every optional circuit must be a floor contact, all three middle labels deficient

Actual rank-two PSD nozero recovery data, normalized classes ordered by representative W, using protected #1524/#1552 strict pair gauges and literal co-support Markov relation, with five distinct noncollinear cyclic feature rays. This result is conditional on the precise cyclic contact pattern below, not all multiple-deficient five-class laws. It removes the entire cyclic CP-gap pattern regardless of deficiency count, including all optional floor contacts, without a model scan or unattached physical counterexample.

Let u_i=B_i v_i (positive class weight B_i and aggregate feature v_i), indices modulo 5, with adjacent determinants Δ_i=det(u_i,u_{i+1})>0 and skips det(u_i,u_{i+2})=-E_i<0 after common orientation. Assume all true supports among R_i={i,i+1,i+2} mod 5, and R_0,R_1,R_2 mandatory all strict. Actual true balance gives unique positive circuit coefficient vector in R_i proportional to (Δ_{i+1},E_i,Δ_i). Therefore normalized Gram H=Σ_i λ_i r_i r_i^T, λ_i≥0, λ_0,λ_1,λ_2>0, with all r coordinates as above and zero elsewhere. Actual H_ii=d_i=min(n_i,k)/k for a singleton; full class d_i=1. Strict ordered co-supported triangles give raw H_ik=H_ij H_jk, regardless of middle deficiency, by common actual normalized class gauge. This is NOT the unit-diagonal correlation law when d_j<1.

## 1. Three deficient middle labels

For each i=0,1,2, H_{i,i+2}=λ_iΔ_iΔ_{i+1}, whereas H_{i,i+1} and H_{i+1,i+2} include one shared contribution from cyclic adjacent circuit. Plücker gives E_{i-1} E_i=Δ_{i-1}Δ_{i+1}+E_{i+2}Δ_i>Δ_{i-1}Δ_{i+1}, and mirrored E_i E_{i+1}>Δ_iΔ_{i+2}. Consequently H_{i,i+1}H_{i+1,i+2}/H_{i,i+2} exceeds H_{i+1,i+1} whenever either adjacent λ positive (expand exactly as previous one-deficient five-class proof §2). Each mandatory circuit has at least one mandatory adjacent neighbor. Strict raw Markov says first ratio equals1; hence d1,d2,d3<1. These are deficient singleton classes in actual #1552, not full locks.

## 2. Optional circuit R4=014 cannot be all strict, even if R3 also occurs

Suppose λ4>0 and R4 all strict. Both strict triangles 012 and 014 have price middle 1. Raw Markov gives
 H02/H12 = H01 = H04/H14.
But H02=λ0 Δ1Δ0, and H12≥λ0 E0Δ0, strictly larger by λ1>0. Hence H02/H12<Δ1/E0. Meanwhile H14=λ4 Δ4Δ0 (unique R4), H04≥λ4 E4Δ0 (the possible R3 adds nonnegative amount), so H04/H14≥E4/Δ4. Cyclic Plücker E4 E0=Δ4Δ1+E2Δ0>Δ4Δ1. Thus H04/H14>Δ1/E0, contradiction. No d_i restriction used.

Mirror using reversed price order: if λ3>0 and R3=034 all strict, triangles 234 and 034 both price middle3. Then Markov H24/H23=H34=H04/H03. The first ratio is strictly less than Δ2/E2 (λ1 adds to H23), and second is at least E3/Δ4 (possible R4 adds H04). Plücker E2 E3>Δ2Δ4 contradicts. (In cyclic R3 coordinates 3,4,0 the entries are Δ4,E3,Δ3; the ratio of coordinate4 to coordinate3 is E3/Δ4.) This also proves no all-strict option with both optional circuits.

## 3. Floor labels and CP rank

If λ4>0 then R4 has exactly a floor14: its edge01 belongs mandatory strict R0, exactly two floors on a true triangle impossible (equal h forces third), sole floor cannot join price extremes. Likewise λ3>0 forces sole floor03. In those cases respectively C'01=C'04<1 and C'34=C'04<1 by weighted actual class gauge: floor co-support forces equal h within both classes; same opposite projection and positive balance make common gain strictly <1. Both optional circuits absent gives precisely three positive factor rays, so CP-rank ≤3; those three are independent (coordinate0 forces R0 coefficient zero, coordinate4 forces R2 zero, then R1 zero); rank3 and equality. Thus a cyclic CP gap requires λ3 or λ4 positive, at least3 deficient middle labels, and a corresponding floor.

## 4. Exact floor geometry excludes both options at every t

Assume R4 true, so its sole floor14 forces C'14=t. Its other two strict blocks satisfy C'01=C'04<1 by the actual co-support floor-gauge equality. (For arbitrary internal class multiplicities, co-support floor across 1,4 forces every member h equal; all member W within each of these two classes uniform. The outer block C' weighted by original α then has exactly the same common ratio, so equality passes to aggregate features.) These strict gains exceed t. Set δ=1−t>0, A=1−C'01=1−C'04; hence 0<A<δ. The block03 is a floor whether R3 occurs or not: if absent then H03=0 because no other circuit touches both, forcing no actual active original cross by positive-price saturation; if present then §2–3 give sole floor03. Thus C'03=t. This conclusion does not require any exact proportional relation across different class W or Gram scales.

Rotate aggregate vector v0 to (r,0), r>0. Since the original cyclic determinant signs of u_i are unchanged by positive B weighting, det(v0,v1)>0, det(v4,v0)>0, det(v0,v3)>0 and det(v1,v3)<0. The exact projections C'01=C'04=1−A and C'03=t imply
 v1=(-A,B)/r, v4=(-A,-C)/r, v3=(-δ,D)/r,
with B,C,D>0 (here C is scalar coordinate magnitude, not pair gain C'). Floor14 gives
 BC=A²+δ r².
The determinant det(v1,v3)<0 says A D>δ B. Multiplying by C/A>0 and using 0<A<δ,
 DC>δ BC/A=δ A+δ² r²/A>δ A+δ r².
Consequently
 v3·v4=(δ A−DC)/r²<−δ,
contradicting universal aggregate pair lower bound C'34=1+v3·v4≥t. All strict signs and divisions valid. This does not use an asymptotic expansion, actual radial norm caps, or any particular d_i. Mirroring the complete price order and reversing planar orientation preserves cyclic sign convention and exchanges options R4/R3, so R3 is likewise impossible.

Both optional circuits absent. The true normalized moment is the sum of exactly three positive rank-one factors R0,R1,R2. Their independence follows by inspecting coordinate0 (only R0 among these) and coordinate4 (only R2), then coordinate1 or2 for R1. Therefore ordinary rank and CP-rank both exactly3. This supplies full elimination of the cyclic five-class CP-gap contact pattern, even with arbitrary multiple deficiency and arbitrary raw class locks. It is not a complete five-class multiple-deficiency result because other contact patterns might remain.

Scope: conditional cyclic contact pattern, actual strict Markov and actual floor lower/gauge, all t∈(0,1), arbitrary d and arbitrary raw locks. No native or remote claim.

Exact controls include untouched prior determinant and rank inequalities, plus separate exact rational floor obstruction panels.
