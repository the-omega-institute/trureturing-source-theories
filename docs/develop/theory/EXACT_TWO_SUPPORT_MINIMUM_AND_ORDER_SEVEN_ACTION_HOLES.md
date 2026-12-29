# Exact minimum two-input-support hole degree for every finite group, and a universal C7 action degree-four family

## 1. Statement, actual scope and provenance

Let G be any finite group, with literal four-slot observation m(x,y)=(δ_x,δ_y,δ_xy,δ_yx). A true hole lies in its real nonnegative image and actual signed generated lattice but not its nonnegative integer image. Write h₂(G) for the minimum true-hole degree among targets having at most two distinct labels in at least one of the first two input marginals, or ∞ if none exist. The input supports may have arbitrary positive integer multiplicities and both word outputs are arbitrary. This is a restricted minimum, distinct from the unrestricted h(G).

Use the actual twisted quotient U:G→H of [protected trureturing #47903](https://github.com/the-omega-institute/trureturing/pull/47903). Prior all-group structural quotient [source #1495](https://github.com/the-omega-institute/trureturing-source-theories/pull/1495) and degree-two [#1507](https://github.com/the-omega-institute/trureturing-source-theories/pull/1507) give the eligible involution criterion; for odd-order element h, U(h)=0 iff h∈γ₃(G). The prior weighted two-row and normality result [#1534](https://github.com/the-omega-institute/trureturing-source-theories/pull/1534) gives weighted orbit/coin compatibility. Here we derive a new exact group-theoretic *minimum* over all transfers, proving the nonnegative rounding and obstruction directly. The unrestricted minimum-through-three theorem [#1537](https://github.com/the-omega-institute/trureturing-source-theories/pull/1537), sharp upper six [#1541](https://github.com/the-omega-institute/trureturing-source-theories/pull/1541), [#1542](https://github.com/the-omega-institute/trureturing-source-theories/pull/1542) and full finite abelian minimum [#1551](https://github.com/the-omega-institute/trureturing-source-theories/pull/1551) are separate.

For each prime p, define a_p as the smallest a≥1 for which G has a **nonnormal cyclic subgroup of order p^a**, or ∞ if none. Define p₀ as the least prime p for which G has an element h of order p with U(h)=0, or ∞. Equivalently p₀=2 if any eligible involution, otherwise p₀ is the least odd prime dividing |γ₃(G)| if one exists. (An involution in γ₃ is eligible, so if no eligible involution γ₃ has odd order.)

**Exact theorem.**
  h₂(G)=min(p₀, min_p p^(a_p+1)),
with infinite terms omitted and empty minimum ∞.

For odd-order G, p₀ is simply the least prime dividing |γ₃|, while all nonnormal cyclic subgroup terms are squares or higher odd prime powers, hence ≥9. In particular the existence of a true hole of degree≤6 with at most two support labels in one input is equivalent to 3 or5 dividing |γ₃|, and exact restricted minimum is 3 if 3 divides |γ₃|, otherwise 5 if 5 divides |γ₃|. No odd class-2 nonabelian G (γ₃=1) can attain the prior unrestricted upper bound six with a two-support input; every unrestricted minimal hole then has≥3 distinct labels in **both** inputs. This is an exact restriction theorem and not a claim that unrestricted odd nonabelian minima are classified.

Moreover, **degree-four odd nonabelian family:** every finite G with a of order7 and s satisfying s a s⁻¹=a⁴ (or a², replace s by s⁻¹) has h(G)≤4. If G is odd-order and 3∤|γ₃(G)|, then h(G)=4 by the preceding unrestricted degree-through-three theorem. This includes C7⋊C_N with action order3, N any odd multiple of3, and is valid for conjugators without an order-three lift.

## 2. Exact fixed-transfer restricted minimum

By exchange of the first two inputs and of the two word outputs, it suffices to examine two support labels in the first input. One support label gives unique positive completion from the second input and cannot be a hole. For two labels x,xh with h≠e, let N=ord(h), k=x h x⁻¹, H₀=⟨h⟩, K₀=⟨k⟩. Write b(y) for the second input's prescribed nonnegative integer marginal and f(y) for the real joint mass at (xh,y). Then 0≤f(y)≤b(y), and the other row is b(y)−f(y). Its second-row mass R_des is an integer.

Write c̃(y)=c(x y) for the shifted forward output and d̃(y)=d(y x) for the shifted reverse output. The actual literal equations are
  c̃(y)=b(y)−f(y)+f(h⁻¹y),
  d̃(y)=b(y)−f(y)+f(y k⁻¹).
Both outputs and b are integer-valued; hence fractional parts of f are constant under left translation by h and right translation by k. Their orbits are precisely the double cosets O=H₀ y K₀, of size
  D_O=N²/|H₀∩ y K₀ y⁻¹| = N²/|H₀∩ (yx)H₀(yx)⁻¹|.
This formula follows from the transitive left/right action of H₀×K₀ on O; the stabilizer consists of pairs determined by the intersection element.

Let f₀=floor(f) pointwise, f=f₀+r_O, 0≤r_O<1 constant per orbit. The integer reference with f₀ has the same second input and both word outputs, because the constants cancel in both difference equations. Let R₀=∑f₀. The desired target differs from this actual integer observation only in the two first-input entries, by residual R=R_des−R₀. In particular R≥0 is an integer and R=∑ D_O r_O.

The genuine signed criterion #47903 reduces for this difference to
  R(U(xh)−U(x))=0,
since every other observed slot is unchanged. The expression equals R U(h)+R Φ(w(x,h)), where w is the actual alternating bilinear commuting-wedge defect in G_ab, and Φ its image in H. Projection to ordinary abelianization forces R·h̄=0 if the expression is zero, so the wedge term vanishes. Conversely R U(h)=0 also implies R·h̄=0, so the wedge term vanishes. Therefore **signed membership iff R U(h)=0**. Let o=ord(U(h)), which divides N since U(h^j)=j U(h) by the actual product-defect identities and w(h,h)=0. The condition is exactly o|R.

If every r_O is zero then f itself is integer and there is no hole. Each positive-r_O orbit contains D_O sites at all of which b(y)≥1; hence the total degree d=∑b(y) is at least D_O≥N. Also f₀(y)+1≤b(y) throughout each such orbit. If o=N and all positive fractional orbits have D_O=N, then R/N is an integer between zero and the number of these orbits, because each r_O<1. Round exactly R/N of those orbits up by one and all others down. This preserves both word differences, capacity, and first mass. Thus any true hole with o=N must have a positive fractional orbit of size D_O>N, forcing degree≥the smallest such D over all conjugators.

The lower bounds are attained:
* If o<N, take x=e and the double coset O=H₀ itself (size N), b=1 on O and zero elsewhere, f=o/N constant on O. The integer target has input row mass o and same b for both word outputs; signed membership by o U(h)=0. Any nonnegative integer completion with these two rows and word outputs forces f constant under both literal shifts (both difference equations zero), so f is a constant integer on the single unit-capacity orbit. It can have mass only 0 or N, not o. Hence a true hole of degree N.
* If o=N and some double coset O=H₀gH₀ has size D>N, use the same construction with b=1 on O, f=N/D, second-row mass N. It is real feasible, signed because N U(h)=0, and no positive completion because a constant unit-capacity integer on O has mass only0 orD. Degree D. Choosing smallest such D attains the bound.

Thus over all first anchors x and arbitrary weighted marginals with this fixed transfer h, the exact minimum is N if o<N; otherwise min_{g:H₀≠gH₀g⁻¹} N²/|H₀∩gH₀g⁻¹| (∞ if H₀ normal). This proof explicitly uses the actual two word equations and actual signed moment, not just a numerical orbit count.

## 3. Minimize the fixed transfer over the finite group

First handle the o<N branch. The nonidentity element h^o satisfies U(h^o)=o U(h)=0 and has order N/o>1. A power of it has any selected prime order p dividing N/o, still killed by U. Thus p₀≤N, which is a lower bound for any such fixed-transfer hole. Conversely a prime-order element killed by U gives the preceding o=1 construction of degree p₀. So the minimum of this type is exactly p₀.

For o=N, every obstructing orbit has size D=N[H₀:H₀∩gH₀g⁻¹] with the index d>1. Choose a prime p dividing d. The unique p-primary subgroup H_p of the cyclic H₀ has order p^a, with its intersection with its conjugate smaller than H_p: this follows by taking p-primary parts in the cyclic intersection (any element of p-power order lies in H_p, and the index's p-part is nontrivial). Hence H_p is a nonnormal cyclic p-subgroup, a≥a_p. Therefore D≥p^a·p≥p^(a_p+1). This lower bound is valid for any obstructing transfer, even of composite order.

For upper attainment for each finite a_p, select a nonnormal cyclic H₀ of order p^a_p and a distinct conjugate H₀'=gH₀g⁻¹. By minimality of a_p, its unique index-p subgroup H₀^p is normal (trivial if a_p=1). Thus H₀^p=H₀'^p and both contain it. Distinct cyclic subgroups of the same order cannot intersect in their entirety, so their intersection has order exactly p^(a_p−1). The associated orbit D is p^(a_p+1). If a generator h of this H₀ has full o=N, the construction of §2 yields the corresponding degree D true hole. If o<N, the p₀ branch already yields degree≤N<D. Taking the minimum gives exactly the stated formula.

For odd G, U(h)=0 for odd-order h iff h∈γ₃ by the actual all-group quotient theorem, so p₀ equivalence follows from Cauchy's theorem. For arbitrary G, the order2 case is precisely eligible involutions, while all odd primes satisfy the same γ₃ equivalence. This derives the group-theoretic p₀ characterization without treating U as an ordinary group homomorphism. The statement also specializes to no two-support holes in abelian G: all cyclic subgroups are normal and U killed only at identity. Conversely h₂(G)=∞ implies every cyclic subgroup normal (hence every subgroup normal, as conjugation preserves each generated cyclic subgroup). By the classical finite Dedekind–Baer classification, a nonabelian finite Dedekind group contains Q8; the actual earlier Q8 degree-two true hole embeds into G by zero extension, preserving nonnegative support impossibility. Thus for finite groups h₂=∞ iff G is abelian. This last equivalence also follows from the two-row nonnormality part of #1534, which attributes the classical group classification.

## 4. A new order-seven conjugation family with degree-four unrestricted holes

Suppose a has order7 and s a s⁻¹=a⁴. The action 4 has order3 in Aut(C7), so the order N of s is divisible by3. The intersection of ⟨a⟩ and ⟨s⟩ is trivial: any element of that intersection is fixed by conjugation by s, whereas the action 4 fixes no nonidentity element of C7. The subgroup J=⟨a,s⟩ is thus the semidirect product C7⋊C_N with multiplication (u,r)(v,t)=(u+4^r v,r+t), and the projection reducing the second exponent modulo3 is a genuine surjective group homomorphism onto the order21 semidirect product. This does not assume that the conjugator itself has order3.

Use the following ordered input lists, all four distinct labels within each:
  X=(s, a⁶, a, a⁴s),
  Y=(e, as, a³s², a³s).
Take half weight on each of the eight literal cells (X_i,Y_i),(X_i,Y_{i+1}) cyclically. The product lists in order (each row has the diagonal and cyclic cells):
  forward: (s, a⁴s²), (s, a²s²), (a⁴s²,a⁴s), (a²s²,a⁴s);
  reverse: (s, as²), (a⁴s,as²), (a⁵s²,s), (a⁵s²,a⁴s).
This uses only a^7=e and s a s⁻¹=a⁴. Therefore integer forward output F={s,a⁴s,a²s²,a⁴s²}, reverse output R={s,a⁴s,as²,a⁵s²}, each with mass four.

Actual signed membership in J: the commutator subgroup is ⟨a⟩ (commutator with s generates it), so J_ab≅C_N cyclic. Its alternating wedge quotient is zero. The signed criterion reduces to equal totals, product conjugacy pushes and ordinary abelian moment. The real half law gives equal total and equal conjugacy pushes, because every xy and yx are conjugate; at integer target counts this is exact. The abelian moments agree as exact integer exponents of s: input X total2, Y total4, each product output total6. Hence the actual signed lattice is satisfied for every N divisible by3, including even N.

Positive impossibility: project to the actual order21 group C7⋊C3. Encoding (u,r) as 3u+r with action4, the lists become X=(1,18,3,13), Y=(0,4,11,10), F=(1,8,13,14), R=(1,5,13,17) (the outputs sorted). All 24 positive integer matchings between the four distinct input tokens are exhausted by a finite exact multiplication-table test; none yields both F and R. Any positive completion in J would push along the group homomorphism to such a completion of this target, impossible. Thus this is a true hole of degree four in J, and also in G by extending its real and signed tables by zero (any positive completion must stay on the same input supports).

If G has odd order and 3∤|γ₃(G)|, the exact unrestricted minimum-through-three theorem excludes degrees≤3 (no involutions and no odd-order element inverted by conjugation). Therefore h(G)=4. In particular for J=C7⋊C_N with odd N divisible by3 and action4, γ₃(J)=C7 and h(J)=4. Since h₂(J) is at least7 (p₀=7 and odd nonnormal cyclic terms≥9), these minimum examples necessarily involve at least three distinct labels in each input, in contrast with the two-row formula. This gives explicit odd nonabelian groups of exact minimum four, while the full odd abelian theorem gives exact minimum six. The unrestricted degree-five and other odd nonabelian cases are not settled by this result.

## 5. Exact replay receipt and scope

The standalone Python exact replay directly computes literal generated-lattice membership by paired rectangle HNF, including U(h) orders tested using signed first-input-only differences. For 24 finite group tables (cyclic, abelian products, dihedral and quaternion, A4, odd semidirect C7:C3/C7:C9/C11:C5, Heisenberg27 and Jordan81), it independently enumerates every h and every literal left/right double-coset orbit, checks size times intersection=N², calculates the restricted minimum both from the fixed-transfer orbit criterion and the prime-power group formula, and constructs every finite fixed-transfer witness. It verifies actual nonnegative rational tables and actual signed HNF membership, literal orbit connectivity proving positive impossibility, and all possible unit-capacity allocations for witnesses with D≤12. The author's and independent reviewer's complete exact EXIT0 totals: 1,838 orbits, 340 actual witnesses, 11,724 literal positive allocations rejected. In particular Heisenberg27 h₂=9, C7:C3 and C7:C9 h₂=7, C11:C5 h₂=11, Jordan81 h₂=3; S3 h₂=3, D10 h₂=4 although unrestricted h=3.

The separate degree-four action family is replayed in actual C7⋊C_N for N=3,6,9,15 (including even and nonsplit order-three lift cases), with exact literal half weights, all four observed marginals, actual signed HNF, every 24 integer permutation, and all pair products under the order21 quotient. These are finite explicit witnesses and controls, not a proof by bounded group testing of the unrestricted minimum for every group. The universal restricted-minimum result follows from §§2–3, and the order-seven family from §4. No full odd nonabelian minimum classification or native Lean theorem is asserted.
