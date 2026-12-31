# Complete dyadic valuation of Tripell numbers, including the excluded infinite progression

## Original source and remaining region

Jhon Jairo Bravo, Maribel Díaz and José Luis Ramírez, [The 2-adic and 3-adic valuation of the Tripell sequence and an application](https://journals.tubitak.gov.tr/math/vol44/iss1/9/), Turkish Journal of Mathematics 44 (2020), 131–141, [DOI 10.3906/mat-1907-40](https://doi.org/10.3906/mat-1907-40). Theorem 1.3 on pp. 132–133 gives all 2-adic valuations of the literal sequence T₀=0,T₁=1,T₂=2,T_{n+3}=2T_{n+2}+T_{n+1}+T_n, except the entire congruence class n≡1280 modulo1792. Remark 3.2, p. 137, explicitly explains that their inductive method does not work for that class because the base case fails. The [2021 Díaz doctoral thesis](https://portalantiguo.unicauca.edu.co/versionP/sites/default/files/files/Tesis_Doctoral_Maribel_Diaz.pdf#page=77), Theorem 5.3, still describes the 2-adic valuation as partial and repeats the same exception. This is a published explicitly uncompleted arithmetic region, not a new conjecture artificially reformulated from our own theorem. The source does not label it a separate numbered conjecture; report accordingly.

We now prove the following exact formula for **every integer n**, including all powers of 2 in the previously excluded progression. It also gives a negative answer to Antony–Barman's generalized valuation Conjecture 1.1 for Tripell at p=2, an additional prime outside their finite p≥5 table. This result is tied to the companion rational-zero/finite-cohort dossier, but the explicit full valuation and the existence of the new 2-adic branch are not logical consequences of the rational-zero classification alone.

## The full formula and exact exceptional support

Let a be the 2-adic number 20+28θ, where θ is the unique root in Z₂ of the actual analytic recurrence chart
  g(t)=e A^20 (I+D)^t v / 8, D=A^28−I,
  A=((0,1,0),(0,0,1),(1,1,2)), e=(1,0,0), v=(0,1,2)^T.
The power is defined by the convergent binomial series, explained below. The number θ is uniquely determined by the exact digit algorithm in §3. In particular θ≡45 (mod128) and a≡256 (mod512); ν₂(a)=8. It is not an integer, and by the companion rational-twisted-zero rigidity theorem it is irrational.

For all n∈Z, with ν₂(0)=+∞:
- ν₂(T_n)=0 if n≡1,3,4,5 modulo7.
- ν₂(T_n)=2 if n≡9 modulo14.
- ν₂(T_n)=1 if n≡2,7 modulo14.
- ν₂(T_n)=1+ν₂(n) if n≡0 modulo14.
- ν₂(T_n)=1+ν₂(n+1) if n≡13 modulo14.
- ν₂(T_n)=2 if n≡6 modulo28.
- **ν₂(T_n)=1+ν₂(n−a)** if n≡20 modulo28.

The last two branches cover n≡6 modulo14 and are the complete resolution of the originally incomplete case. In its old non-exceptional subregion the formula agrees exactly with the published expression 1+ν₂(n). In its exceptional subregion it disagrees at every index, and the new exact valuation is unbounded.

## 1. Actual integer recurrence and dyadic binomial interpolation

The companion A has determinant 1 and inverse ((−1,−2,1),(1,0,0),(0,1,0)). Thus T_n=eA^n v for every integer n, with the actual zero T_{−1}=0, so the bilateral extension is uniquely defined. Exact arithmetic gives
  A^28 mod16 = ((1,8,8),(8,9,8),(8,0,9)).
In particular D=A^28−I lies in 8M₃(Z₂). For any integer l, set
  f_l(t)=e A^l Σ_{j≥0} binom(t,j) D^j v, t∈Z₂.
The coefficient valuation of the jth polynomial is at least 3j−ν₂(j!)≥2j+1 for j≥1, because ν₂(j!)≤j−1. The series converges as a restricted power series. It agrees with the recurrence T_{l+28t} for every integer t, including negative t by the convergent inverse-binomial identity. It also gives f_l(t)≡T_l mod8 identically. If T_l is divisible by 8, write h_l=f_l/8. Then h_l is a restricted integral power series and
  h_l(t)≡T_l/8+((T_{l+28}−T_l)/8)t (mod2),
with every coefficient of degree≥2 even, because 3j−ν₂(j!)−3≥2 for j≥2. (The j=1 polynomial has only its linear term.) If the displayed linear coefficient is odd, then for all x,y∈Z₂,
  h_l(x)−h_l(y)=(x−y)u(x,y), u(x,y)∈Z₂^×.
Indeed, each higher term's divided difference has even coefficient, whereas the linear contribution is odd. The sum converges and remains odd. Consequently h_l is a 2-adic isometry and has exactly one zero θ_l in Z₂, whose residue is dictated by the displayed affine reduction, and
  ν₂(f_l(t))=3+ν₂(t−θ_l).
Existence and uniqueness follow directly via one binary digit at a time (or the simple-root Hensel lemma). This is a proof of every valuation, not inference from a sampled digit expansion.

## 2. All residue classes and the new chart

The exhaustive finite table of T_l mod16 for l=0…27, from the actual recurrence, is
  0,1,2,5,13,1,4,6,1,12,15,11,1,12,4,5,10,13,9,9,8,2,5,4,15,7,1,8.
Also T_28≡8 and T_48≡0 (mod16), and T_{−1}=0.
These residues and A^28≡I mod8 give all the constant-valuation branches without using any unproved infinite pattern.

For l=0 and l=−1, both anchor terms vanish and the next terms T_28 and T_27 have exact valuation3. The preceding isometry lemma therefore gives θ_0=θ_{−1}=0 and ν₂(T_{l+28t})=3+ν₂(t)=1+ν₂(n−l), since ν₂(28)=2. For the other half of the corresponding modulo14 residue classes, l=14 and l=13, the table gives valuation2 and ν₂(n)=1 or ν₂(n+1)=1 respectively. Thus the entire modulo14 formulas follow. The l=6 chart is constantly valuation2, as it is 4 mod8.

For l=20, T_20≡8 and T_48≡0 mod16, so h_20(t)≡1+t mod2 and its linear coefficient is odd. Apply §1. It has a unique root θ∈Z₂; every integer t has ν₂(T_{20+28t})=3+ν₂(t−θ)=1+ν₂(n−(20+28θ)). This proves the asserted seventh branch for all integer t, no upper bound.

## 3. Exact digit algorithm, exception classification and irrationality

Start u₀=0. Given the root residue u_k in [0,2^k) with T_{20+28u_k}≡0 mod2^(k+3), choose the unique u_{k+1}∈{u_k,u_k+2^k} satisfying
  T_{20+28u_{k+1}}≡0 mod 2^(k+4).
The isometry lemma ensures exactly one exists, since the two candidates differ by 2^k and the corresponding normalized recurrence values have difference of exact valuation k. Then θ=lim u_k; any particular T_n valuation can be determined by finite binary comparisons with the root digits unless the integer input is exactly the root. Here that never happens in the new chart.

The exact first seven residues are u₁=1,u₂=1,u₃=5,u₄=13,u₅=13,u₆=45,u₇=45. Hence a=20+28θ≡20+28·45=1280≡256 mod512. Thus ν₂(a)=8. The original exceptional progression n≡1280 mod1792 is precisely n≡20 mod28 and n≡0 mod256, since lcm(28,256)=1792. On the new chart, when 0≤ν₂(n)<8, ν₂(n−a)=ν₂(n), so the old formula agrees. When n is divisible by256 there are exactly two cases:
- ν₂(n)=8 implies ν₂(n−a)≥9, strictly greater than ν₂(n);
- ν₂(n)≥9 implies ν₂(n−a)=8, strictly less than ν₂(n).
This proves the exceptional set is exactly the missed class and that every one of its indices has a different valuation from the outside expression. The new formula gives arbitrary large values as t approaches θ and supplies every missing depth.

The new center a cannot equal 0 (its valuation is exactly8) or −1 (it is even). If a were an ordinary integer, the integer-center lemma proved in the companion finite-cohort theorem, or Bilu et al.'s general rational-zero theorem applied to sequences of integer t tending to θ, would make it a twisted integral zero. Antony–Barman Examples 1.7–1.8 prove that the Tripell twisted integral zeros are exactly {0,−1}. Therefore a is not an ordinary integer. In fact the separate rational-zero-rigidity theorem proved for exactly this polynomial and coefficients shows that these are also the only twisted rational zeros; the general Bilu theorem then proves a is irrational. The all-depth valuation and the negative p2 decision already follow from the previously published integral-zero set, independently of the stronger irrationality upgrade.

A proposed finite integral-center partition of Conjecture 1.1 cannot accommodate this branch: choose increasing integer t_k→θ, then n_k=20+28t_k→a, and ν₂(T_{n_k})→∞. Infinitely many of these n_k fall in one fixed residue class of any proposed Q. Its valuation cannot be eventually constant; if it has the prescribed integral-centered linear form, the center must equal the p-adic limit a, contradiction. Hence p2 is not favorable for Tripell.

## 4. Prior work, independent replay, and reporting

The exact missing class is stated in the primary 2020 paper Theorem 1.3 and the authors explicitly report their failed induction in Remark 3.2. Their later Díaz thesis repeats it. Antony–Barman (2024, arXiv:2402.18279v2) give good-prime p≥5 tables for Tripell and modified Tripell and a separate complete dyadic formula for the modified recurrence, not the present Tripell. Targeted searches for “Tripell 1280 1792”, dyadic valuation, irrational roots, and recent public theorem registries found only the original paper/thesis and no later exact completion. The parent core exact PR scan found no Tripell/modified Tripell source; full-tree check is separately requested. This is bounded prior screening.

The accompanying exact BigInt replay checks the full 28 residues, A^28 modulo8 and16, all three slopes, **40,001 consecutive signed integer index valuations** (independent forward recurrence after exact negative initialization), all 22 occurrences of the exceptional class and 2,836 outside controls in n≡6 mod14, 100 unique Hensel binary digits, and 540 additional exact arbitrary-depth signed tests with valuation up to 92. All pass. In particular θ mod2^100=977191297061531682975311835693 and a mod2^102=2008344313158299093374667291904. These are exact finite residues, not approximate decimal constants. The analytic proof, rather than their length, establishes the full theorem.

This completes an explicitly unresolved older valuation region and provides an additional analytic consequence for the Antony–Barman dossier. No global first-solve KPI should be double-counted solely on account of splitting off this work from the broader Tripell rational-zeros/finite-cohort result. No native Lean proof or remote submission is claimed.
