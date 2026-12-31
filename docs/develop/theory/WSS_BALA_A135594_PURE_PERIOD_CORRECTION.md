# Bala A135594: refutation and complete correction of the pure-period conjecture

## Primary source, exact question, prior work
OEIS A135594, https://oeis.org/A135594 (primary COMMENTS entry by Peter Bala, 7 May 2023, currently still displayed in indexed entry read 31 Dec 2026). The entry defines the zero-based sequence
 a(n)=2^{-n} sum_{i=0}^n (-1)^{n-i} binom(n,i) A000364(i),
where A000364(i) is the positive secant number (2i)! [z^{2i}] sec(z). It starts 1,0,1,6,73,1380,37801,.... The source's precise conjectural claim is that the sequence restricted to **n>=1** is periodic modulo every positive integer k, with a period dividing Euler's phi(k) except for a power of two k=2^j, when its period equals k. The given examples use pure periods from index one (mod7 length6, mod8 length8). The separate 2019 conjectural EGF continued fraction is not our premise and is not addressed. The exact defining binomial sum and the MAPLE secant coefficient algorithm are sufficient and independently reproduced.

Searches 31 Dec 2026 for exact A135594 + Bala + periodicity + 25/counterexample/proof, including site:trureturing.org and site:lefttosolve.com, returned the original entry and unrelated sequence links, no correction or prior resolution. The indexed COMMENTS entry still contains the May2023 claim in full. Internal OEIS view inaccessible; no stronger priority guarantee. Protected source ref 0c05ee16e656d47ade8949ea10c5363424e100d2, native 887e60ddfd881ae9112e6cd6e7ff7be501cc1c22: exact filename searches in docs/develop/theory and Problems/D5 recurrence for A135594 yielded no matching entry. Related protected SecantNumberPurePeriodRefutation concerns A000364 itself, SquareRootSecantTotientPeriodRefutation concerns A126156, different sequences; do not duplicate. Actual source content grep across promisor objects unavailable read-only; root should verify full current protected source prior to publishing. Ramassamy arXiv:1712.08666 Euler up/down numbers (different sequence A000111), and later arXiv:2608.27058 odd prime powers are related, not credited as solving this binomial transform. Bounded priority screen only.

## Theorem: corrected classification for all positive moduli
Call k bad if p² divides k for some prime p≡1 mod4.

(A) For k=2^j, j>=0, a(n) is purely periodic already from n=0 with least positive period exactly 2^j (as conjectured; trivial for j=0, modulus1).

(B) For k not a power of two, a(n) is ultimately periodic with period phi(k). It is purely periodic on n>=1 if and only if k is not bad. In that case phi(k) is a pure period. If k is bad then the sequence is NOT purely periodic from n>=1 for ANY positive period, so in particular no period divides phi(k). In fact at n=1 the shift by phi(k) fails.

(C) For every p≡1 mod4, the pure-period conjecture fails modulo p². If j0∈[0,p-1] is one of the two roots of (2j0+1)²≡−1 modp and x=2j0+1−p, then
 a(1+phi(p²))-a(1) ≡ (-1)^{j0}(x²+1) (mod p²),
a nonzero residue. This is an unconditional infinite counterexample family, not just a finite search. For p=5 the direct values are
 a(1)=0,
 a(21)=4795850293421766287309338534240208820 ≡20 mod25.
Since phi(25)=20, any divisor-period would imply period20, contradicted. Full ultimate periodicity survives with a corrected starting index bound.

## Odd-modulus finite mode theorem
Use the formal Hurwitz series ring over Z/q (coefficient sequence with binomial convolution). Let e_c=(c^n)_{n>=0}, so e_c*e_d=e_(c+d), identity e_0, including coefficient at n=0. Over odd q the formal cosh=(e_1+e_(−1))/2, whose constant coefficient is 1, is invertible. Its inverse has coefficients zero at odd index and (-1)^i E_i at index 2i, where E_i=A000364(i). This follows from formal sec(ix)=sech(x) or directly from the signed secant and cosh recurrence: E_0=1 and E_n=−sum_{j=1}^n (-1)^j binom(2n,2j) E_(n-j).

For odd q put S=sum_{j=0}^{q−1} (-1)^j e_(2j+1). Multiplying by e_1+e_(−1) telescopes to e_0+e_(2q)=2 e_0 modulo q, since higher positive powers of 2q vanish modq and constant term is one. Thus S is exactly the inverse cosh, coefficientwise.
 [-1]^i E_i ≡ sum_{j=0}^{q−1} (-1)^j (2j+1)^{2i} (mod q).
Insert into the source binomial sum, whose 2^n denominator is invertible because q odd. By binomial theorem,
 a(n) ≡ sum_{j=0}^{q−1} (-1)^j λ_j^n mod q,
 λ_j=−((2j+1)²+1)/2 ∈ Z.
At n=0 use ordinary zeroth power, including zero bases. This is an exact finite-mode identity for any odd modulus and all n, not an approximation to an infinite series.

For q=p^r, odd prime, any unit λ_j has period dividing phi(q) in exponent n by Euler's theorem. All nonunit λ_j have zero n-th powers whenever n>=r. Thus phi(q) is an eventual period with onset <=r. If p≡3mod4, every λ_j is a unit, because -1 is not a square modp, so phi(q) is pure from n=0. If r=1, even nonunits vanish for n>=1, so phi(q) is pure from n=1. Therefore for an odd modulus with no p² divisor p≡1mod4, pure period phi(q) follows by CRT and divisibility of phi(p^r) into phi(q). For arbitrary odd q, eventual period phi(q) follows independent of bad factors.

## Exact nonunit obstruction for all p≡1 mod4
Take q=p². Its nonunit modes have j congruent to j0 or j0'=p−1−j0 modp, where j0 is any solution of (2j0+1)²≡−1 modp. These two classes are distinct (a fixed point would give 2j0+1≡0), exist by Euler criterion (or cyclicity of F_p^×), and have equal parity since p−1 even. Put z=2j0+1. For j=j0+pt, t=0,...,p−1,
 λ_j=−(1+z²)/2−2pzt−2p²t².
Weights are (-1)^{j0}(-1)^t. Exact identities sum (-1)^t=1 and sum t(-1)^t=(p−1)/2 imply the signed contribution of this class modulo p² is
 (-1)^{j0}(λ_(j0)−pz(p−1)) ≡ (-1)^{j0}(λ_(j0)+pz).
Twin z'=2p−z, λ_(j0')=λ_(j0)+2pz−2p², so its contribution equals the first modulo p². Therefore the sum of all nonunit modes at n=1 is
 (-1)^{j0}(2λ_(j0)+2pz)
 ≡ -(-1)^{j0}((z-p)²+1) mod p².
With x=z−p, one has |x|<=p−1 and 0<x²+1<= (p−1)²+1 < p². Since x²+1 is divisible by p (x≡z), it is NOT divisible by p². Thus this nonunit sum is nonzero for every such p, with no exceptional prime.

At n=1+phi(p²), all nonunit powers vanish and all unit modes agree with n=1. Therefore the difference is the negative of the preceding nonunit sum, giving assertion C. The same difference holds with any positive multiple of phi(p²) in the shift; this is useful for composite k. At p=5 choose j0=1, z=3, x=−2; the difference is −5=20 mod25. The direct defining sum recurrence yields the exact integer a(21) above, independently confirming the mode proof and literal indexing.

## Powers of two: exact integral operator and least period
Work in the ordinary formal power series ring Q[[z]]. Let x=tan²(z). Differential operator L=(D_z²−1)/2 applied n times to sec(z) and evaluated at z=0 gives exactly the binomial-transform definition of a(n). For any polynomial f∈Z[x], the formal identities D tan=1+tan² and D sec=sec tan yield
 D_z(sec(z) f(x)) = sec(z) tan(z) [f(x)+2(1+x)f'(x)].
Writing g=f+2(1+x)f', its second derivative is sec[(1+2x)g+2x(1+x)g']. Hence
 L(sec f)=sec (T f),
 T f=x f+(1+x)(1+5x) f'+2x(1+x)² f''.
Equivalently on monomials, for m>=0,
 T x^m = m(2m−1)x^{m−1}+2m(2m+1)x^m+(m+1)(2m+1)x^{m+1},
with first summand zero at m=0. This is an integral endomorphism of Z[x]. Starting f=1 and iterating gives a(n)=[x^0] T^n(1), since sec(0)=1 and x(0)=0. It independently establishes integer-valuedness of the defining sum.

Reducing mod2, T swaps x^(2j) and x^(2j+1) for every j>=0: for even m the only odd coefficient is the ascending one, for odd m the only odd coefficient is descending. Thus T²=I+2U for an integral linear endomorphism U=(T²−I)/2. By squaring, T^(2^j)≡I mod2^j for all j>=1 (if T^(2^j)=I+2^j V, its square is I+2^(j+1)V+2^(2j)V², divisible at required level). Consequently 2^j is a pure period for a(n) from n=0.

For minimality, j=1 fails half-shift at n=1 since a(2)−a(1)=1; j=2 fails half-shift since a(3)−a(1)=6≡2 mod4. For j>=3,
 T^4=I+4(U+U²), and repeated squaring gives
 T^(2^(j−1)) ≡ I+2^(j−1)(U+U²) mod2^j.
Indeed j=3 is exact identity, and squaring advances j because the square of 2^(j−1) is divisible by 2^(j+1) for j>=3, and the error term gains at least one factor2. Since T(1)=x,
 [x^0]U(x)=(a(3)-a(1))/2=3,
 [x^0]U²(x)=(a(5)-2a(3)+a(1))/4=342.
The sum is odd. Thus
 a(1+2^(j−1))-a(1)≡2^(j−1) mod2^j,
nonzero for every j>=3. Since 2^j is already a period, any least positive period must divide it (two periods of a one-sided infinite purely periodic sequence imply gcd is also a period by taking differences after translating forward; alternatively use minimality and Euclidean division). Any proper divisor of 2^j divides its half, so half-period failure forces least period exactly 2^j. The same is true on n>=1 since witness n=1 and all shifts remain positive. Mod1 trivial.

## Combine via CRT, exclude every pure period in bad case
Write k=2^j q with q odd. If q=1 assertion A just proved. If q>1, then phi(k)=phi(2^j)phi(q) is a multiple of 2^j (j>=1 uses evenness of phi(q); j=0 trivial) as well as phi(q). Thus the pure 2-adic period and odd eventual period combine into eventual phi(k) period, onset at most max_{odd p|q} v_p(q). If k not bad, each odd prime-power factor is pure from n>=1, so the combined period is pure from n>=1, proving original assertion on this exact class.

If k bad, choose p≡1mod4 with p²|k. Then phi(p²) divides phi(k), and our nonunit obstruction implies a(1+phi(k)) != a(1) modp², hence modk. So no period dividing phi(k) can be pure. Stronger: if a positive pure period d from n>=1 existed, use the already proved eventual phi(k) period. For any n>=1 choose a sufficiently large positive multiple m of d so n+m is beyond onset. Then a(n+phi(k))=a(n+phi(k)+m)=a(n+m)=a(n) modk. This contradicts n=1. Thus no pure period of any length on n>=1, completing the iff.

## Exact source and validation boundary
Separate Python exact integer replay computes source secants and transform independently of derivative operator, matches original sequence through 80, directly verifies a(21) witness, odd-mode formulas, all tested bad prime-square families, all 2-adic powers through 2^10, and mixed moduli. The proof uses no approximated constants and no computational extrapolation. It does not assert exact eventual preperiod for every prime power or exact eventual least period for all non-powers of two, which the original conjecture did not request. No kernel Lean claim yet.


# Independent audit — Peter Bala A135594 corrected pure-period classification (PASS)

Primary indexed OEIS entry https://oeis.org/A135594 returns Bala May07 2023 conjecture explicitly for n≥1, all k with period divisor of φ(k), exception k=2^j exact period k. The indexed sequence definition and MAPLE code explicitly use binomial transform of positive secant A000364 divided by 2^n. The separate A000364 and A126156 conjectures are different sequences; prior protected A000364 pure-period refutation is not this result. Targeted independent searches for A135594 Bala periodicity, mod25 and counterexample found the original conjecture, related sequences and general period work, no matching answer. Browser full OEIS unavailable but indexed primary result contains exact claim, attribution and defining code. Bounded priority only.

Odd finite modes: in Hurwitz binomial convolution, e_c*e_d=e_(c+d), including degree0, and invertible cosh=(e1+e−1)/2 over odd modulus q. Odd-q alternating telescope yields e0+e2q=2e0, so alternating finite e_(2j+1) sum is the actual inverse cosh, coefficients (−1)^i E_i at degree2i. Insert into actual source sum and invert 2^n to obtain λ_j=−((2j+1)^2+1)/2, an integer, and exact a(n) modq alternated finite λ_j^n. n=0 includes 0^0=1 by zeroth coefficient. Euler periods for units and vanishing nonunit modes for n≥r modulo p^r prove eventual φ-period. Nonunits absent for p≡3mod4 and vanish at n≥1 for r=1, so the good prime-power pure period follows.

Bad p-square obstruction: p≡1mod4 implies exactly two linear j roots j0 and p−1−j0, same parity. Write z=2j0+1. Expansion λ_{j0+pt}=λ_j0−2pzt−2p²t² with weight (−1)^j0(−1)^t, and alternating sums 1,(p−1)/2 give contribution (−1)^j0(λ_j0+pz) modp². Twin z'=2p−z has same value modulo p². Their sum therefore is −(−1)^j0((z−p)^2+1). Here |z−p|≤p−1, positive numerator <p² and divisible by p, hence nonzero modp², without an exceptional prime. Shift of n=1 by φ(p²) or any positive multiple removes every nonunit mode and preserves all unit modes. The announced positive sign for difference is correct. p=5,j0=1 gives −5≡20 mod25. Exact integer a(21)=4795850293421766287309338534240208820 verified independently against source.

2-adic argument: differential operator L=(D²−1)/2 exactly realizes source transform on sec at zero. For x=tan² and g=f+2(1+x)f', D(sec f)=sec·tan·g and D²(sec f)=sec[(1+2x)g+2x(1+x)g']. Subtraction and division yield T=x f+(1+x)(1+5x)f'+2x(1+x)² f''. Its monomial coefficients match m(2m−1),2m(2m+1),(m+1)(2m+1). T integral, so a(n)=[x⁰]T^n(1) exact. Mod2 it swaps neighboring even/odd monomials, hence T²=I+2U. Repeated square proves T^{2^j}≡I mod2^j, j≥1. Half-shift for j≥3: T⁴=I+4(U+U²), and if T^{2^{j−1}}= I+2^{j−1}W+2^jE then square ≡I+2^jW mod2^{j+1} because 2j−2≥j+1. Noncommutativity of arbitrary coefficient operators poses no issue because both cross products divisible by sufficient powers of 2. U(x) constant3 and U²(x)342 from stated a(1),a(3),a(5), odd sum345. Thus every half-shift n=1 fails, including separate j1/j2 checks. Since actual sequence purely periodic of period 2^j, any least positive period divides it by difference/Euclidean algorithm (also on n≥1); proper divisor would imply half-period, excluded. Exact least 2^j.

CRT: for odd q>1 and j≥1, φ(q) even, hence φ(2^j q) multiple of 2^j as well as φ(q). Combined good prime-power periods hold pure on n≥1; all mixed cases eventually hold φ(k), onset at most max odd-prime valuations. If bad p² divides k then φ(p²)|φ(k), and n=1 shift failure survives modk. Suppose any positive pure period d existed on n≥1, not necessarily divisor of φ(k). For each n≥1 translate both n and n+φ(k) far beyond onset by a positive multiple of d. Eventual φ(k)-period there then gives the pure φ(k)-period at n. Contradicts n=1. This closes no pure period of any length, not merely lack of totient-divisor period.

Untouched author Python the accompanying dossier independently EXIT0: source81, odd-mode6565,29 bad prime squares,400 power2 controls,8940 mixed. Separate JS the accompanying dossier computes Euler zigzag numbers via Entringer triangle (different from secant recurrence), constructs actual binomial source 84 terms and exact a21, tests 8316 odd-mode values q≤199, 80 primes p≡1mod4 up to1000 with 160 twin root identities and 73,256 signed lift terms, 91 exact polynomial monomial basis parity-swap and T⁴ operator identity controls, U constants 3 and342. Independent BigInt checks all PASS.
Conclusion: full refutation plus corrected pure-period iff and eventual totient period on all positive k, with exact least power-of-two period. No claim of exact eventual least period for all non-powers-of-two, no kernel Lean proof yet, no remote writes.
