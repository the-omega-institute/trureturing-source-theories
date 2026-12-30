# Exact Marques–Lengyel prime case p=23977, affirmative

Primary source: Bilu, Luca, Nieuwveld, Ouaknine, Worrell, On the p-adic zeros of the Tribonacci sequence, Math. Comp. 93 (2024), 1333–1353, DOI 10.1090/mcom/3893, https://people.mpi-sws.org/~joel/publications/tribonacci22.pdf#page=19, §9 printed p.1351 explicitly states that their method cannot decide Conjecture 1.2 at p=23977 (and separately affirms it for 25121). This is the original integer-center eventually exact valuation conjecture, not an unrestricted WSS claim. Companion rational-center Conjecture 1.6 follows from the affirmative integer-center formula for the same prime, not another KPI.

Let T(0)=0, T(1)=T(2)=1 and T(n+3)=T(n+2)+T(n+1)+T(n) for every integer n. Put p=23977, q=23347, S={0,-17,-4,-1}. The complete all-integer formula is
 v_p(T(n))=1+v_p(n-a) if n≡a (mod q) for a∈S, and 0 otherwise.
Use v_p(0)=infinity. Four congruence classes are distinct. This proves Conjecture 1.2 at p exactly, including every positive n and even all negative n.

Proof. The integer companion A=[[0,1,0],[0,0,1],[1,1,1]] has determinant 1; v_a=(T(a),T(a+1),T(a+2))^T and e=(1,0,0) give T(a+qt)=e A^(qt) v_a for every integer t. Inversion or direct backwards recurrence gives v_0=(0,1,1), v_-17=(0,56,-47), v_-4=(0,-1,1), v_-1=(0,0,1). Thus e v_a=0 at all anchors.

The accompanying independent exact BigInt replay calculates A^q modulo p² as
 [[303299773,40161475,237516162],
  [237516162,540815935,277677637],
  [277677637,515193799,243597043]].
Modulo p this equals sI, s=14700, with s³=1 and s!=1, hence C=A^q=sI+pE, E integer, and the four e E v_a modulo p are respectively 11581,11850,8231,9906, all nonzero. These values are equivalently T(a+q)/p modulo p. Prime is certified by trial division through sqrt(p). Direct modular recurrence scans all 23347 indices 0≤n<q; the only zeros are 0,23330,23343,23346, precisely S modulo q. As C is a unit scalar modulo p, this zero census covers every integer index, not only a finite interval.

For any positive integer t and anchor a, expansion of eC^t v_a yields first nonzero term t s^(t-1) p(eEv_a) with valuation 1+v_p(t). Every higher j≥2 term has valuation ≥j+v_p(binomial(t,j))≥v_p(t)+j-v_p(j)≥v_p(t)+2, because j binomial(t,j)=t binomial(t-1,j-1) and v_p(j)≤j−2 for p≥3. Consequently the sum has valuation precisely 1+v_p(t). Negative t uses C^{-1}=s' I+pE' with integer scalar s' congruent s^{-1} mod p. The exact congruence C C^{-1}=I modulo p² gives E'≡-s^{-2}E+scalar*I modulo p; multiplying by e and v_a eliminates scalar and e E' v_a is again nonzero modulo p. Apply the positive argument to |t| and C^{-1}. At t=0, T(a)=0. Since p∤q, v_p(t)=v_p(n-a). The nonzero residue charts were covered in the census, proving the asserted formula for all integers. No p-adic interpolation hypothesis or unproved analytic extension.

Exact replay: 23347 modular recurrence positions, four literal anchor slopes, actual matrix via binary powering, scalar order, all 48 signed controls covering t=±1,±2,±17,±p,±p²,±7p³. EXIT0 / status PASS; no use of floating point.

Priority and library-first check: current protected native recurrence D5/S0/Tower/Tribonacci/Names.lean (blob 3ec1898c587de6d091a1b75797167da2dab17c51 as separately verified in preceding p163/p2621 task). Exact prime p23977 and Tribonacci/Marques issue searches org:the-omega-institute returned no matches; search across recent primary literature including exact prime + author's names, exact prime + arXiv/Dagstuhl and 2025 thesis yielded the original §9 source only. Sept2026 arXiv:2609.22364 examines p11 and explicitly different consecutive-zero problem; no new p23977 result found. STACS2026 On the p-adic Skolem Problem examples p47,103,199 not this prime. This is defensible candidate first settlement of a publicly named specific prime case, not absolute global priority certified by search. Existing broader third-party results must still be credited. Written-level theorem with exact independently reproduced arithmetic, not a native p23977 compilation claim.
