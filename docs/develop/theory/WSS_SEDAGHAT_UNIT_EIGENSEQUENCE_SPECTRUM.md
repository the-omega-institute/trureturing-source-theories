# Sedaghat's composite-modulus unit eigensequence conjecture and complete p-adic cycle spectrum

Primary source: H. Sedaghat, Zero-Avoiding Solutions of the Fibonacci Recurrence Modulo a Prime, Fibonacci Quarterly 52 (2014), 39–45, §4 p. 44, https://www.fq.math.ca/Papers1/52-1/Sedaghat.pdf. The conjecture is precisely that the Fibonacci recurrence has an eigensequence in Z_m iff m is divisible by no prime p with z_p=p+1, where z_p denotes Fibonacci rank of apparition. The author explicitly defines composite-ring eigensequences as sequences of units (not merely nonzero terms); see §3 rational map r_{n+1}=1+1/r_n and §4. For any m≥2 this conjecture is affirmatively proved below. Its elementary CRT closure is distinguished from the stronger original prime-power and composite period-spectrum result, which exactly detects WSS depth on admissible primes. No WSS existence/nonexistence is inferred. If the zero ring m=1 is included and its sole element 0=1 is called a unit, there is a unique trivial sequence and the empty factor condition holds.

Library-first: protected trureturing dev D5/S3/Arith/FibonacciAtomic/PrimePhaseGcdSampling.lean (#11750), fetched directly, treats prime phase gcd sampling and uses zeroRank via FibonacciRank.fibonacci_rank_dvd_prime_bound. It does not classify composite/mod-p^e unit ratio cycles. Protected GoldenPrimePowerMatrixPeriod/FibonacciPrimeStepLift and aligned books/example-primer/en/ch02-lucas.md supply the existing p-adic rank/lift vocabulary and distinction of WSS from finite checks. Organization Sedaghat code search empty, PR search only aforementioned #11750, which was inspected. Public searches for Sedaghat eigensequence conjecture composite modulus proof, prime-power eigensequences and CRT returned the original paper/mirrors, OEIS prime eigensequence counts, and unrelated period work, no explicit subsequent resolution or matching full spectrum. This is bounded priority evidence; since the existence proof is an immediate standard CRT argument on Sedaghat's prime theorem, do not assert global-first KPI absent independent priority determination. Full local cycle spectrum and WSS depth readout are additional precise mathematical contributions.

## 1. Exact safe ratio residues over every prime; affirmative composite conjecture

Let F_0=0,F_1=1 and F_{n+1}=F_n+F_{n−1}. For m≥2 set f(r)=1+r^(−1) on units of Z/m. Call a residue r safe iff its entire forward orbit stays in the unit group. The linear recurrence with x_0=1,x_1=r has x_n=F_n r+F_{n−1} for n≥1; its consecutive ratios are all units iff all x_n are units, equivalent to safety. Conversely an arbitrary unit sequence of ratios satisfying f is obtained from any unit x_0 by multiplication, so the conjecture's literal objects are exactly our safe orbits.

Over F_p put A=[[1,1],[1,0]]. Its powers for n≥1 are [[F_{n+1},F_n],[F_n,F_{n−1}]], and det A=−1. Thus A^n is scalar iff F_n=0 mod p, so z_p is the order of [A] in PGL_2(F_p), and p|F_n iff z_p|n. A^n is always invertible. The projective orbit of [0:1] has length z_p, since A^n[0:1]=[F_n:F_{n−1}] is [0:1] iff F_n=0. It follows also z_p≤p+1 (the orbit size is at most the size of P¹). For 1≤n<z_p the unique forbidden initial ratio for x_n=0 is −F_{n−1}/F_n, and these are distinct by projective orbit distinctness (swap coordinates and negate one; denominators nonzero). The residue n=1 forbids r=0; n=z_p−1 forbids r=1 (F_{z_p−2}=−F_{z_p−1}); multiples of z_p have F_{n−1} nonzero and forbid nothing. The forbidden set repeats modulo z_p because A^z is scalar. Thus exact safe residue set

 S_p = F_p \ {−F_{n−1}/F_n:1≤n<z_p},  |S_p|=p+1−z_p.

This also rederives Sedaghat's existence criterion without invoking the detailed prime case theorem. Explicit z_2=3, z_3=4 gives no safe residues for p=2,3; z_5=5 gives S_5={3}. The rule includes p=2, p=5, and every exceptional inert prime with z_p=p+1. For p≠5 odd, z_p|p−χ where χ=(5/p), as already established in protected FibonacciRank; split primes therefore always have ≥2 safe residues, while inert primes can have none.

Prime-power lifting: every lift of any r in S_p to Z/p^k is safe, because recurrence reduction mod p stays within S_p and every intermediate denominator is a unit; conversely safety implies mod-p safety. Hence #safe initial ratios mod p^k = p^{k−1}(p+1−z_p). For m=Π p^k, CRT identifies f with independent component maps; any choice of safe local initial residues lifts to a safe global residue, and any safe global residue projects to safe locals. Therefore

 #safe initial ratios mod m = Π_{p^k||m} p^{k−1}(p+1−z_p).

Existence iff no p|m has z_p=p+1, exactly Sedaghat §4. Number of actual Fibonacci initial pairs (x_0,x_1) giving unit sequences equals φ(m) times this product, since each unit x_0 and safe r fixes x_1=r x_0. All safe orbits are cycles: f is injective wherever defined, with inverse r→1/(r−1); on the finite invariant safe set it is a permutation. This addresses composite rings explicitly, not the different nonzero-only condition.

## 2. Exact local period formula in terms of Fibonacci rank and wild depth

For any safe initial r mod p^k define D=r²−r−1 and s=min(k,v_p(D)), independent of representative (v_p(0)=∞). For t≥1 the literal actual ratio after t iterations is

 f^t(r)=(F_{t+1}r+F_t)/(F_t r+F_{t−1}).

The denominator is x_t, hence a unit by safety. Subtracting r shows

 f^t(r)=r iff F_t D≡0 mod p^k.

If s=k, the period is 1 (fixed root of D). Otherwise the period is exactly the rank z(p^{k−s}) of that prime power.

For completeness, prove lifting of rank for every odd p without assuming Wall's conjecture. Let z=z_p and e=v_p(F_z)≥1. In Z_p, F_{z−1} is a unit by det A^z, and A^z=F_{z−1}(I+C A) with C=F_z/F_{z−1} of valuation e. For any positive t coprime to p, the expansion (I+C A)^t has coefficient of A equal tC mod p^{e+1}; all terms of degree ≥2 have entries divisible by p^{2e}. This can be read as the off-diagonal entry using A_{01}=1; the scalar unit does not affect its valuation. Taking p-th power of I+cA with v_p(c)=h gives off-diagonal valuation exactly h+1: first term pcA, intermediate binomial coefficients divisible p and contributions valuation≥2h+1, and final c^p A^p valuation≥ph≥h+2 for odd p. At every step the matrix is again a scalar unit times I+c'A (by the exact Fibonacci matrix power identity), hence induct. Thus v_p(F_n)=0 unless z|n, and v_p(F_{zt})=e+v_p(t). Consequently for j≥1,
 z(p^j)=z_p p^{max(0,j−e)}.
This covers p=5 as odd, where z_5=5 and e=1. p=2 needs no lift formula since there are no safe ratio classes at that prime or any modulus divisible by it.

So for s<k the exact safe ratio cycle length is
       L(p,k,s)=z_p p^{max(0,k−s−e)}.
This retains every possible exceptional WSS depth e, no generic assumption e=1.

## 3. Complete local cycle histogram

Write N=p+1−z and n_{p,k}(L) for number of safe initial ratios of exact period L (not number of cycles; latter n/L). If N=0, the histogram is empty at all k.

For p≠5 split, D has two distinct roots mod p, both nonzero fixed points and therefore safe. Their derivative 2r−1 is nonzero mod p (D discriminant 5). Hensel lifts each uniquely to every level. The other N−2 safe residues have s=0 at all lifts. The exact count by s is:
- s=0: (N−2)p^{k−1};
- 1≤s<k: 2(p−1)p^{k−s−1};
- s=k: 2.
The middle count comes from p^{k−s} lifts of each level-s root, minus p^{k−s−1} lifts of its unique level-(s+1) root. For s=k put period 1; for all other s put L(p,k,s). Add counts when several s give the same period. This includes z=p−1, where s=0 count vanishes.

For odd p≠5 inert, D never vanishes mod p, so all Np^{k−1} safe residues have s=0. All have exactly period z p^{max(0,k−e)}. If N=0 no such periods exist.

For p=5 all safe ratios are lifts of 3 mod5. Since 4D=(2r−1)²−5 and 2r−1≡0 mod5, D has exact 5-adic valuation 1 for every such lift. At k=1 period 1; at k≥2 period z(5^{k−1})=5^{k−1}. There are precisely 5^{k−1} safe ratios. Hence exactly ONE cycle of length 5^{k−1} at every k, not just Sedaghat's observed k=2 example (3,18,8,23,13). For p=2 and p=3, no safe class.

## 4. Composite cycle spectra and WSS diagnosis

CRT maps independent local safe cycles to their product orbit with period the least common multiple of the chosen local periods. Precisely,
 n_m(L)=Σ_{(L_p):lcm_p L_p=L} Π_p n_{p,k}(L_p),
 cy_m(L)=n_m(L)/L.
Thus the entire set of safe-ratio periods and multiplicities is determined exactly for ANY m, with no search over the global period. This counts ratio cycles, not physical linear-sequence periods, which may be larger by a unit scalar multiplier.

For odd p≠5, e=v_p(F_z)=v_p(F_{p−χ}) since z|p−χ and p∤p−χ; the above lift formula proves this equality exactly. Hence the WSS property is e≥2. Suppose N>0 (otherwise no unit ratio probe exists). For inert admissible p or split p with N>2, some safe residue has s=0 and maximal ratio period mod p^k is z p^{max(0,k−e)}. The first k at which it exceeds z is e+1; equality of the maximal periods mod p and p² occurs iff WSS. If p split and N=2 (z=p−1), all mod-p safe ratios are fixed roots. At k≥2 one has lifts with s=1 and maximal period z p^{max(0,k−1−e)}. The first k≥2 exceeding z is e+2. The equality of maximal periods mod p² and p³ occurs iff WSS. These are exact spectral readouts in actual unit recurrence dynamics, not a WSS decision beyond known arithmetic or a guarantee that an exceptional prime exists.

The inverted Lucas question in Sedaghat §4 is also answered by a classical observation, not a new claim: for odd p, L_n is divisible by p iff z_p is even and n≡z_p/2 mod z_p. Indeed F_{2n}=F_n L_n and L_n²−5F_n²=4(−1)^n exclude simultaneous zeros at odd p. Thus Lucas zero-avoidance iff z_p odd (p=2 exceptional). The literature already records the trichotomy of Lucas-dividing primes; not counted separately.

## 5. Replay

`experiments/sedaghat-fibonacci-unit-spectrum/replay.py` independently traverses the actual map r→1+inv(r) mod m, detects all cycles of the unit-only graph, compares every residue's actual period or exclusion to the exact local valuation formula, verifies histogram convolution by CRT and exact counts. 443 moduli (all 2≤m≤400 plus prime powers p<122 through 25,000), 368,373 per-residue classifications, 399 actual safe cycles, 405 direct Fibonacci ratio identities on actual safe starts; exact integer arithmetic EXIT0. This supports but does not replace all-prime proof. Written mathematics; independent proof and exact replay passed. The classical Fibonacci valuation theorem is credited to Lengyel (Fibonacci Quarterly 33 (1995), 234–239), and the general p-adic homographic minimal decompositions to Fan–Fan–Liao–Wang (arXiv:1305.0762, Adv. Math.). The existence conclusion follows already from the prime theorem and CRT, and the finite spectrum is a scoped synthesis, not a verified global first-solve KPI.