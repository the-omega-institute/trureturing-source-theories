# Exact all-depth alternating-interval criterion for the actual golden exponent

Library-first actual source-theories checkout commit a725d66399b521bcc166c762af2d24da2adfa3b7, docs/develop/theory/WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 31d89e0a5c003de02fc3ff67cd5ca76b796ef618 §§17.1–2, actual normalized Fibonacci/asinh analytic value and signed Bernoulli measure. Native checkout 3de4d2b96092e89c9561f174127f68c67a51e838, D5/S3/Arith/CyclotomicFields/GoldenAnalyticMoment.lean blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8 and GoldenNormChain.lean blob 221923e53d68ad16660ecf2e9d89c956bd5063f0 give exact signed distribution and finite logarithmic chain; the new proof uses the literal signed measure, not a synthetic model. No native proof yet.

Current literature Yuta Nishibuchi, Infinitude of non-Wall-Sun-Sun primes: At least 4.07% of primes are non-Wall-Sun-Sun primes, arXiv:2612.24870v2 24 Dec 2026, https://arxiv.org/html/2612.24870v2, Lemma2.1 credits earlier Z.-W. Sun for two alternating interval formulas for the Fibonacci quotient modulo p. His Theorem1.1 importantly already gives unconditional positive lower density of non-WSS; this is third-party, not ours. New exact bridge: the same two interval readouts at every modulus p^k, with p-nonunits removed, recover the actual golden exponent with exact equality, by a purely finite composite-modulus fold identity and the actual protected golden measure. Targeted public searches for the prime-power interval formulas found the prime-level Sun/Nishibuchi results and unrelated higher harmonic congruences, not this literal lift. Organization search for Nishibuchi/harmonic finds #39202; inspected matching comments, no competing all-depth interval formula located. Not a new public conjecture solution or WSS-prime occurrence claim, no absolute priority claim.

## Finite theorem on any odd modulus M coprime to 15

Let M>1, gcd(M,30)=1. For rational 0≤a<b≤1 set H(a,b)=Σ_{aM<j<bM,gcd(j,M)=1} j^-1 in Z/M, and A(a,b)=Σ_{same j}(-1)^j j^-1. Let B=H(0,1/2), S=H(1/5,2/5). (All internal fractions used have denominator dividing 30, hence no endpoint ties.) Let χ(m)=(m/5) and w_m be the actual signed weight table:
m=1: (0,0,-1,0,+1)
m=2: (0,0,0,-1,+1)
m=3: (0,+1,-1,0,0)
m=4: (0,+1,0,-1,0).
Define L_M=Σ_{1≤b<M,gcd(b,M)=1} w_{M mod5}(b mod5)/b mod M.

Then the exact equalities are
 A(1/5,1/3)=A(1/3,3/5)=S=(5/(2χ(M)))L_M in Z/M.

Proof first signed measure link. Substitute b=[5j]_M, 1≤j<M a unit. The map is a permutation since gcd(M,5)=1, b=5j−kM with k∈{0,1,2,3,4}. Thus b mod5=−k(M mod5), and inverse b^-1≡(1/5)j^-1. The table gives w_m(-km)=χ(m) for k=1, −χ(m) for k=3, zero otherwise. Hence L_M=(χ(M)/5)(H(1/5,2/5)−H(3/5,4/5)). Reflection j→M−j preserves unit status, negates inverse, sends latter interval to first; L_M=2χ(M)S/5. All denominators 2,3,5 in this proof are units.

For alternating sums reflection preserves the signed term because M odd, (-1)^(M−j)/(M−j)≡(-1)^j/j. Thus A(a,b)=A(1−b,1−a). Also H(0,1)=0 by reflection. Splitting signs into even indices minus odd, A(0,c)=H(0,c/2)−H(0,c), since even indices j=2k run exactly over units k in (0,cM/2), and 2/j=1/k. In particular A(0,1)=B; A(0,2/5)=−S. The central interval H(2/5,3/5)=0 by reflection and H(3/5,4/5)=−S, so A(0,4/5)=−H(2/5,4/5)=S. Consequently A(0,1/5)=A(4/5,1)=B−S.

The triplication fold gives A(0,1/3)=B. Partition unit k in (0,M/2) into intervals (0,M/6), (M/6,M/3), (M/3,M/2), and on these intervals send k respectively to y=3k, M−3k, 3k−M. The three images partition units y in (0,M/2), with y residue classes 0, M, −M modulo3 respectively, distinct by gcd(M,3)=1. Inverse maps are integer and preserve units. Their contributions to B are (1/3)H(0,1/6), −(1/3)H(1/6,1/3), +(1/3)H(1/3,1/2) because y≡±3k mod M. Therefore 3B=2H(0,1/6)−2H(0,1/3)+B, giving H(0,1/6)−H(0,1/3)=B=A(0,1/3).

Subtract A(0,1/5) from A(0,1/3) to get first interval S. Reflection gives A(0,3/5)=B−A(0,2/5)=B+S; subtract A(0,1/3)=B for second interval S. This proves the full finite identity.

## Actual Fibonacci consequence for all p≥7, k≥1

Take M=p^k and L_M=H_{p,k} of protected §17.2. Put χ=χ(p), q=p−χ, G=F_q, d=ν_p(G)≥1. Protected §17.1 gives exact valuation ν_p(L_p(1,χ5))=d−1 and protected §17.2 gives L_M residue of that p-adic L-value. Therefore each alternating interval residue equals
  (5χ/(2χ(M))) (G/p) Σ_{j=0}^{k−1} (-1)^j binom(2j,j)5^j G^{2j}/(16^j(2j+1))  mod p^k,
with rational denominators evaluated after p-integral cancellation. This is exact, not approximation. In particular either interval vanishes mod p^k iff d≥k+1, and the additive annihilator is the same actual golden exponent group p^{max(0,k−(d−1))} Z/p^k as in protected §17.2.

At k=1, χ(M)=χ and only j=0 survives, precisely the cited Nishibuchi/Sun 5/2 Fibonacci quotient formula. At higher k this is a genuinely exact prime-power version using unit-only summation, not naive use of 1/j for nonunits. Does NOT imply any hypothetical prime exists, that deeper determinant rank lifts, or that all WSS primes are excluded. Nishibuchi's determinant proof depends on a,b,m±u all p-units for its prime-sized window; replacing p by p^k loses these conditions, so one cannot simply claim stronger density bounds from this identity. The exact obstruction is that omitted nonunit poles depend on row/column offsets. This is the genuine next structural issue.

Exact replay experiments/wss-nishibuchi-all-depth/harmonic-replay.py executed locally EXIT0: 20 composite-inclusive modulus panels and 29 actual fixed prime-power panels (eight fixed p, up to p^5), 220342 exact modular unit summands per primary pass, direct folded multiplication map, signed weight identity, both alternating sums, and exact independent Fibonacci/asinh truncation via Fraction and modular denominator cancellation. These finite controls are not prime searches.
