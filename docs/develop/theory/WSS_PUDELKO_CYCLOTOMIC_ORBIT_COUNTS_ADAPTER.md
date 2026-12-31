# Cyclotomic recurrence orbit-count adapter and exact Pudelko C3 support correction

## Priority correction (independent audit)
The full mathematical proof and exact replay passed independent review, but the result is **not a global-first open-problem KPI**. Noferini–Williams, [arXiv:2610.19205v1](https://arxiv.org/abs/2610.19205v1), October 13, 2026, §2 Theorems 2.2 and 2.4 already imply the same Smith diagonal directly: for a prime ℓ, write N=aℓ^b with ℓ∤a. The prime-chain set B={b}; A is empty if a∤r and otherwise A={0,…,c}, c=v_ℓ(r)<b. Their equations (2)–(6) then yield ℓ^c elementary ℓ factors repeated φ(a) times iff N/r is a power of ℓ, with all remaining factors 1. Standard Baake–Neumärker–Roberts orbit inversion immediately produces C3. The elementary norm-and-annihilator proof below and direct word argument remain useful alternative derivations, explicit recurrence adapters, and support corrections, not a claim of first resolution.

## Primary public problem and exact scope
Marc T. Pudelko, [Modular Periodicity of Random Initialized Recurrences](https://arxiv.org/abs/2510.24882v5), first submitted 28 October 2025, v5 9 April 2026. [§2, Conjecture 3, equations (6)–(7)](https://arxiv.org/html/2510.24882v5) asks for the distinct cycles, modulo every positive integer m and all initial states, of the recurrence with characteristic polynomial Φ_{p^j}(X)=Σ_{k=0}^{p−1}X^{k p^{j−1}}, p prime, j≥1. If p divides m, the predicted count is
  ( m^{φ(p^j)} − Σ_{i=0}^{j−1} p^i M(p,p^i) )/p^j + Σ_{i=0}^{j−1} M(p,p^i),
and if p does not divide m the predicted count is
  ( m^{φ(p^j)} − 1 )/p^j + 1,
where M(b,r)=r^{-1} Σ_{d|r} μ(d)b^{r/d} is the number of primitive b-symbol necklaces of length r. The proof below establishes the literal count formula in both cases for every positive m, j, including m=1, and gives each orbit length's exact multiplicity. The appended source phrase that all potential lengths actually occur has two elementary exceptional families, stated and corrected below. The mathematical conjecture concerning the count is affirmed in full. C1 is the j=1 specialization; no duplicate KPI. C2 signed Φ_{2p} specialization is prior protected work, credited. C4 is classical necklaces, not claimed.

We actually prove a stronger universal result for every cyclotomic characteristic polynomial Φ_N, N≥1, over any finite abelian additive group A (in particular A=Z/mZ), and every initial sequence. Let d=φ(N). For each r|N define F_A(r), the number of initial states fixed by r advances:
  F_A(N)=|A|^d.
For r<N put g=N/r. Then
  F_A(r)= |A[p]|^{φ(N)/φ(g)}   if g=p^a (p prime, a≥1),
  F_A(r)=1                     if g is not a prime power,
where A[p]={a∈A:pa=0}. The exact number of cyclic period classes of least length r is
  C_A(r)= (1/r) Σ_{e|r} μ(r/e) F_A(e).
All other lengths are absent. For A=Z/mZ, |A[p]|=gcd(p,m). This determines all period multiplicities for all conductors and moduli. No factoring of Fibonacci Pisano lengths or WSS assumption is used.

## 1. Literal recurrence states, companion transpose, and exact period classes
Write Φ_N(X)=X^d+c_{d−1}X^{d−1}+⋯+c_0. Its constant coefficient is ±1, so the shift on initial states A^d is invertible:
  T(a_0,...,a_{d−1}) = (a_1,...,a_{d−1},−Σ_{j=0}^{d−1} c_j a_j).
This is the actual recurrence from the characteristic polynomial. Each initial state determines a unique bilateral sequence, since we may solve for the first entry when c_0=±1. Distinct period classes considered up to cyclic shift are exactly orbits of T: advancing the window cyclically is an orbit step; conversely cyclic equality of the underlying periodic words identifies the initial state with one shifted state. The least positive sequence period is exactly the orbit length, since equality of d consecutive entries forces all entries by the recurrence in both directions.

Let ζ be a primitive Nth root of unity. The ordinary companion matrix U of multiplication by ζ in the power basis (1,ζ,...,ζ^{d−1}) of R=Z[ζ] is integral; because Φ_N is monic irreducible, those powers form a Z-basis. T is Uᵀ by its displayed coordinates. Since ζ^N=1, U^N=I, hence T^N=I on A^d. Thus every orbit length divides N. For r=N the fixed count is exactly |A|^d.

## 2. Smith form of U^r−I for every proper divisor r of N
Let r|N, r<N, g=N/r>1. Put β=ζ^r, a primitive g-th root. The integral matrix of multiplication by 1−β in R is W=I−U^r. It is invertible over Q(ζ) (1−β≠0), so its determinant is nonzero and its integral cokernel is finite.

The absolute determinant is the norm |N_{Q(ζ)/Q}(1−β)|. The restriction map on primitive-root exponents (Z/NZ)^×→(Z/gZ)^× is surjective: lift residues first at prime-power factors dividing g to unit residues modulo the higher powers dividing N, choose residue 1 at the other prime factors, and apply CRT. Every unit modulo g therefore has exactly φ(N)/φ(g) preimages. Thus
  |det W| = ∏_{a∈(Z/NZ)^×} |1−ζ^{ra}|
           = |Φ_g(1)|^{φ(N)/φ(g)}.
This is also the standard norm tower argument; it does not require knowing an ideal factorization or field of integral closure.

For completeness, Φ_g(1)=p if g=p^a is a prime power, and equals 1 otherwise for g>1. Indeed X^g−1=(X−1)∏_{e|g,e>1}Φ_e(X); dividing by X−1 and evaluating at 1 gives g=∏_{e|g,e>1}Φ_e(1). Induction: for a prime power p^a the proper nontrivial divisors contribute p^{a−1}, leaving p. For g with at least two prime factors, all prime-power divisors are proper; their contributions multiply to g, and other proper factors equal 1 by induction, leaving 1.

Further, the cokernel C=R/(1−β)R is annihilated by Φ_g(1). Because Φ_g(β)=0, the polynomial difference Φ_g(1)−Φ_g(β) is divisible by 1−β in R, so Φ_g(1) is zero in C. This proves more than the norm alone:
- If g is not a prime power, Φ_g(1)=1, so C=0 and W has Smith invariants all 1.
- If g=p^a, C is a finite abelian group killed by p and has order p^{φ(N)/φ(g)}, from its determinant. It is therefore elementary abelian of that rank. The Smith diagonal of W consists exactly of φ(N)/φ(g) entries p and d−φ(N)/φ(g) entries 1. No higher p-adic invariant factors occur.
Transposing W or negating it does not change Smith invariants. Hence T^r−I has this same form.

Every unimodular integer left/right matrix acts invertibly on A^d, since its integral inverse acts as an actual inverse using the abelian group structure. Thus the kernel cardinality on A^d of T^r−I equals that of this diagonal form: each 1 imposes a zero coordinate and each p leaves precisely A[p]. This proves the stated F_A(r), and in particular the modular version for Z/m.

## 3. Exact full orbit multiplicities
For r|N, every orbit of least length e|r contributes e states to Fix(T^r); other orbits contribute zero. Thus F_A(r)=Σ_{e|r} e C_A(e). Möbius inversion in the divisor lattice gives the formula C_A(r)=r^{-1} Σ_{e|r} μ(r/e) F_A(e). This is the standard fixed-point/orbit-count identity (see Baake, Neumärker, Roberts, [Orbit structure and reversing symmetries](https://web.maths.unsw.edu.au/~jagr/BNR13.pdf#page=4), §2.2 equation5). It counts the paper's exact period classes via the state bridge in §1. The counts are integers/nonnegative by construction, not unproven divisibility claims.

## 4. Exact source specialization Φ_{p^j}
Take N=p^j, j≥1, A=Z/m. For each proper divisor r=p^i, 0≤i≤j−1, g=p^{j−i}; therefore φ(p^j)/φ(p^{j−i})=p^i=r and F_A(p^i)=gcd(p,m)^{p^i}.
If p|m, this is p^{p^i}; inversion shows C_A(p^i)=M(p,p^i) for i<j. In particular C_A(1)=p. At the top, all states partition between proper periods and length p^j; the latter count is precisely
  C_A(p^j)=(m^{φ(p^j)}−Σ_{i=0}^{j−1} p^i M(p,p^i))/p^j.
Summing yields the first printed count formula exactly.

If p∤m, F_A(p^i)=1 for every i<j. Thus zero is the sole fixed state, and no other state has any proper divisor period. Hence C_A(1)=1, C_A(p^j)=(m^{φ(p^j)}−1)/p^j, other proper period counts zero, proving the second formula.
The first count includes C1 at j=1, as expected. The previously formally solved signed Φ_{2p} case (#38445) is also recovered from §2 (proper fixed divisors 1,2,p; the fixed count for 1 is 1, for 2 is gcd(p,m), for p is gcd(2,m)^{p−1}; top is m^{p−1}). This recovers prior count, not a duplicate contribution.

### Direct prime-power check without cyclotomic field theory
The literal prime-power recurrence is the zero sum in each block of p elements in indices a,a+q,…,a+(p−1)q, q=p^{j−1}. Multiplying its polynomial by X^q−1 gives X^{p^j}−1. The recurrence is exactly equivalent to choosing a word of length p^j whose sums along each residue modulo q are zero: freely choose the first (p−1)q letters, then each last block letter is its uniquely prescribed negative sum; repeat periodically. If a word is fixed by shift p^i, i<j, then p^i|q, so each zero-sum constraint simply says p times the repeated letter is zero. Exactly gcd(p,m)^{p^i} such words exist. This independently proves §4 without using roots of unity or Smith form.

### Literal support correction and arithmetic typo in the original example
For p∤m with m=1, there is only the zero orbit, so the source's phrase that lengths {1,p^j} occur literally has the trivial exception m=1. For p|m, every proper p^i does occur (primitive necklaces on p symbols exist, e.g. word with one nonzero symbol among zeros for lengths>1). The number of states with proper period is F_A(p^{j−1})=p^{p^{j−1}}. The full period appears iff m^{(p−1)p^{j−1}}>p^{p^{j−1}}, i.e. iff m^{p−1}>p. Under p|m this fails exactly when p=m=2; then Φ_{2^j}(X)=X^{2^{j−1}}+1 becomes X^{2^{j−1}}−1 mod2, so no state has full period 2^j. For m>1, p∤m all possible listed lengths do occur; if p|m and (p,m)≠(2,2), they all occur. Thus the complete displayed count formula is true over its exact domain, and the accompanying universal phrase about support is false only in these precisely classified exceptional families. The source example Φ9,m=12 prints 331773+27=331784; this is a typographical error for 331773+11=331784 (3 fixed +8 length3). No modification of the desired count equation is needed.

## 5. Prior work and library-first
- Primary source v5 still labels Conjecture 3 and (6) as conjectural, with explicit all moduli and initial conditions. The initial targeted search missed the directly applicable Noferini–Williams theorem above; independent subsequent review established that the arbitrary-conductor fixed count is already a corollary. Standard orbit inversion then mechanically settles the displayed conjecture.
- [Baake–Neumärker–Roberts 2013](https://web.maths.unsw.edu.au/~jagr/BNR13.pdf#page=4) studies arbitrary integer matrices on finite lattices using standard fixed-point inversion, but the retrieved passages do not give the present exact cyclotomic-specific closed form. [Pudelko's cited Lehman and Triola 2010](https://doi.org/10.2140/involve.2010.3.129) relates recurrence periods and polynomial quotients; these ingredients are prior. The 2012-era thesis on toral endomorphisms also treats companion order and quotient identification. The later Noferini–Williams theorem provides concrete prior evidence, not merely a priority uncertainty.
- Protected dev actual [Library/Recurrence/pudelko2025modular.md](https://github.com/the-omega-institute/trureturing/blob/dev/Library/Recurrence/pudelko2025modular.md) explicitly lists just C2 and C8 endpoints. Root exact org PR and source tree audit: #38445 signed alternating C2 only, expressly says C1/C3 distinct outside endpoints; #8579/#8562/#8548 C8 only; no matching C3/general cyclotomic primitive period theorem found. Existing signed proof is credited as prior.
- No global-first KPI for C3 or C1. C4 is standard necklaces, and C2 is existing protected result. No WSS existence implication.

## Exact replay
Python/SymPy integer replay EXIT0. All N=1..100 companion matrices checked T^N=I; 382 actual integer Smith normal form panels for proper divisors (239 nontrivial prime-power quotients), tested against the theorem, plus 9168 exact modular fixed-count panels m=1..24. Independent direct recurrence traversal on 250 feasible (N,m) combinations (state spaces ≤100000), 1,413,420 actual initialized states and 105,747 actual cycles, all exact full orbit distributions match. Tested original C3 count on 1232 prime-power/modulus combinations, including 32 exact support-exception cases. No numerical approximations and no native Lean status claimed yet.
Replay summary: {'smith_panels': 382, 'smith_nontrivial': 239, 'fixed_modular_panels': 9168, 'direct_cases': 250, 'direct_states': 1413420, 'direct_orbits': 105747, 'prime_power_cases': 1232, 'support_exceptions': 32}
