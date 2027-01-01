# Same-parity rank baselines raise unconditional non-Wall–Sun–Sun lower density above 5.58%

## Statement and prior screen
Let W be the Wall–Sun–Sun primes, equivalently (for p>=7) F_{p-(p/5)}=0 mod p^2. For the natural lower density among all primes,
λ = liminf_{X→∞} |W^c ∩ [0,X]|/π(X),
we establish
**λ ≥ 59273/1062147 > 279/5000 = 5.58%.**

The bound improves the existing 22419/457147 >4.9% companion-kernel certificate (trureturing-source-theories #2082, trureturing-experiments #4708) by ~13.8% relatively and the public 35507/872136 bound by ~37.1% relatively. The new input is **unconditional rank defect on SAME-PARITY submatrices for every prime**, including non-WSS primes: these generate nonzero valuation contributions omitted by both earlier global density inequalities. It is not merely a new θ,R,f choice. This result does not settle existence of a WSS prime or Wall's conjecture, and is not an additional globally open-problem KPI.

Primary public input: Yuta Nishibuchi, arXiv:2612.24870v2 (2026-12-24), Theorem 1.2, Lemmas 2.1–2.4, 3.1, especially §2 equations (2.3), (2.4), (2.5), and §3 determinant divisibility. The source is https://arxiv.org/html/2612.24870v2 . Credit Sun and Williams for the harmonic identity and Matsusaka/Bachmann for the determinant technique. Nishibuchi gives the both-parity block only for WSS, and its §3 counts WSS contributions alone. Searches for the arXiv ID plus same-parity submatrix, rank baseline, non-WSS lower density improvement and 5.5% yielded only the existing preprint/indexed mirrors, not this new bound. Organization code search for same parity rank baseline returned unrelated parity items; #2082 explicitly omits non-WSS valuation contributions. Priority screening bounded.

Library-first: protected dev 10e35599c466354e25bb219835c0d8131a4f17e7; actual GoldenPrimePowerMatrixPeriod.lean blob 5b8e0e0c591fd615e699bf97bb85f92f5ba640b1 exposes golden_matrix_prime_power_period; GoldenCubicBlockExponentOne.lean blob 3a4f0a235249475c012dce0e21ce4a4065561ef0 exposes checked_fib_depth_one and checked_wss_test; FibonacciPrimeStepLift.lean blob d5c9c25adbb3b5e3b197f9242299696db3107807 exposes fibonacci_valuation_prime_step. Library/Arith/shi2026second.md blob 75d872fd8749569ebfffd021358262059bf6cba0 records exact golden ranks, initial depths, clocks and limits. trureturing-books commit 910f1bab4fab87aef3d8cb12030f02dcb390d999, books/example-primer/en/ch02-lucas.md blob e4f61e257a32e430fdd2d5f33c9e4005daf77ea5 §The Wall–Sun–Sun question distinguishes finite examples from the general lift. RH repository search for Wall Sun Sun gives no direct result. The current proof uses PNT in fixed arithmetic progressions, not RH, and retains exact arithmetic at the original Fibonacci lift; no RH release premise alters the WSS status.

Prior companion-kernel proof: docs/develop/theory/WSS_COMPLEMENTARY_PARITY_DETERMINANT_DENSITY.md, trureturing-source-theories #2082. We use its nonvanishing and denominator-budget theorem for the two matrices, not a new generic nonsingularity assumption.

## 1. Rank improvement that holds without assuming WSS

Fix θ∈[1/2,1), rational; L=Nn with θL and (1−θ)L integral. Define I of size L by odd indices 1≤u≤2θL and even indices 2≤u≤2(1−θ)L. The two rational matrices K (original Nishibuchi) and C (companion #2082) have the same formula
K_ab, C_ab = 2a(D(a,1)−D(b,1))/(b²−a²) for a≠b, and D(a,2) for a=b,
where D is the appropriate difference of boundary harmonic sums with β=1/3 and either α=1/5 same parity or α'=2/5 opposite parity. Let A be either resulting integer matrix after the corresponding denominator clearing. Both det A are nonzero.

Each prime p≥7 belongs to one of the two classes modulo5. For the original, assign p≡±1 to shape i=1 and p≡±2 to i=2; companion exchanges the assignments. Shape 1 has interval (p/5,p/3), shape 2 (p/3,3p/5). Write T for its even-integer sample set and J⊆I for admissible indices. Shape 1: J consists of odd u<2p/3 and even u<p/5. Shape 2: odd u<2p/5 and even u<p/3. Let J_o,J_e be the odd/even subsets and O=|J_o|, E=|J_e|.

All denominators are p-units on J exactly as shown in Nishibuchi Lemma 2.3 and #2082 §3 respectively. In particular a²−b² is a unit whenever a≠b in J, and m±u are units for m∈T,u∈J. The boundary computation in Nishibuchi (2.4)–(2.5) and #2082 §3 gives, for sign σ∈{−1,+1} of the relevant kernel and every prime p≥7 (no WSS hypothesis here),
Σ_{m∈T} O_{u,j}(m) = σ D(u,j) + (1−(−1)^j) H_{u,j} (mod p),
where H_{u,j}=Σ_{ℓ_p<k<r_p, k≡u (mod2)} k^{-j}, exponent j∈{1,2} and endpoints ℓ_p,r_p are those above. The identity follows by shifting m by ±u: the interior contributions give (1−(−1)^j) H_{u,j}, while the two boundary strips become the rational sums D with the correct sign through the affine substitutions at endpoints p/3 and p/5 or 3p/5; the affine translations used in both cited proofs require exactly the stated residue type, not the vanishing of any harmonic sum.

The product identity is
E_{a,1}(m)O_{b,1}(m)=2a(O_{a,1}(m)−O_{b,1}(m))/(b²−a²) for a≠b,
and equals O_{a,2}(m) for a=b.
When a,b have the SAME parity, H_{a,1}=H_{b,1} identically; for j=2 the entire interior contribution is zero identically. Therefore on each J_o×J_o and J_e×J_e, the exact rational matrix reduction equals σ Σ_{m∈T} E_{a,1}(m)O_{b,1}(m), even if p∉W. No harmonic-zero conjecture or assumption is used. Each principal block factors as a |J_s|×|T| matrix times a |T|×|J_s| matrix, so its rank ≤|T|. Integer diagonal scaling on both sides preserves this upper rank bound (not necessarily equality). The full A reduction has ambient size L. Deleting k rows can lose at most k in rank, and deleting k columns loses at most k as well; thus for a principal submatrix restricted to J_s, rank(A mod p)≤rank(A_{J_s,J_s} mod p)+2(L−|J_s|). Equivalently
L−rank(A mod p) ≥ 2|J_s|−L−|T|.
Taking both parities and nonnegativity gives **unconditional** deficit
B_p=max(0,2 max(O,E)−L−|T|).

If p∈W, the known alternating harmonic identity makes H_{a,1}=H_{b,1} across different parities too. Then the whole principal J block factors and gives
H_p=max(0,2(O+E)−L−|T|).
Clearly H_p≥B_p. The all-prime lower bound is B_p + 1_W(p)(H_p−B_p), strictly different from the previous bound 1_W(p)H_p. The rank-to-valuation statement v_p(det A)≥L−rank(A mod p) holds over the integer matrix: choose unimodular-mod-p row operations making L−rank(A mod p) rows vanish mod p, lift their entries to integers so the row-operation determinant is a p-unit, and factor p from each zero row. Thus these lower bounds are valid even if scaling produces more rank loss.

## 2. Exact continuum profiles

For x=p/L, define
o1=min(θ,x/3), e1=min(1−θ,x/10), t1=x/15;
o2=min(θ,x/5), e2=min(1−θ,x/6), t2=2x/15.
From counting arithmetic progressions with strict endpoints, O=Lo_i+O(1), E=Le_i+O(1), |T|=Lt_i+O(1) with absolute uniform errors (each count differs from the continuous count by at most 2; the max and sum operations preserve O(1)).
Let h_i=max(0,2(o_i+e_i)−1−t_i), b_i=max(0,2 max(o_i,e_i)−1−t_i). Then v_p(det A)≥L[b_i+1_W(p)(h_i−b_i)]−O(1). All profiles are continuous, rational piecewise linear, nonnegative; b_i≤h_i. Set hbar=(h1+h2)/2, bbar=(b1+b2)/2, q=hbar−bbar.

The known determinant upper bound for each matrix is limsup L^{-2} log|det A|≤G, G=∫_0^M g, M=max(5θ,10(1−θ)), and
g=2−1/2 max(0,min(2θ,2x/3,x−2(1−θ),2x−2θ))
−1/2 max(0,min(2(1−θ),x/5,x−2θ))
−1/2 max(0,min(2θ,2x/5,x−2(1−θ),2x−2θ))
−1/2 max(0,min(2(1−θ),x/3,x−2θ)).
This is Nishibuchi Lemma 3.1 plus the exchanged denominator budget in #2082. No strengthening or modification of the proven clearing rule is assumed. Since the shape is exchanged in the companion, for EVERY prime the arithmetic-class dependent profile averages exactly to bbar+1_W q. Summing the determinant valuations through p≤RL (p<7 negligible), dividing by L², and averaging the two nonzero determinants gives
limsup_{n→∞} (1/L) Σ_{p≤RL} [bbar(p/L)+1_W(p)q(p/L)]log p ≤ G.
Uniform O(1) rounding errors contribute O(1/L), using θ(RL)=O(L). The full PNT, applied to the continuous bbar on [0,R], makes the unconditional contribution converge to B=∫_0^R bbar independently of prime type. Accordingly
limsup (1/L) Σ_{p∈W,p≤RL} q(p/L)log p ≤ G−B.
The baseline is subtracted from the budget *before* taking the min with a test function; equivalently, the useful WSS-specific profile is q rather than hbar. The inequality is not obtained by just adding B to the previous numerator with hbar unchanged.

## 3. Density inequality and exact strict rational certificate

Fix R>0 and continuous piecewise C¹ nondecreasing f≥0 on [0,R]. Pointwise for a prime p,
f(p/L)1_{W^c}(p)+q(p/L)1_W(p)≥min(f(p/L),q(p/L)).
Let Θ_c(X)=Σ_{p≤X,p∉W}log p. By ordinary partial summation and PNT, liminf Θ_c(X)/X=λ. Choose L=Nn along a subsequence with Θ_c(RL)/(RL)→λ by rounding the liminf sequence X to a multiple of RN (error O(1) in X, O(log X) in sum). For each ε>0, for all sufficiently large y, Θ_c(y)≥(λ−ε)y. Abel summation with f'≥0 gives on the chosen subsequence
limsup L^{-1}Σ_{p∈W^c,p≤RL} f(p/L)log p ≤ λ∫_0^R f.
In detail, the endpoint term is (Θ_c(RL)/L) f(R)→λR f(R), and the subtracted integral is ≥(λ−ε)∫_0^R x f'(x)dx−o(1); the omitted bounded y region is negligible, and let ε→0. PNT gives the integral of min(f,q) for all primes. Therefore
λ∫_0^R f + G−B ≥ ∫_0^R min(f,q).

Take θ=9/13, R=14, c=11/20, f(x)=min(c,max_{0≤z≤x}q(z)).
The rational breakpoints and values of f are
(0,0), (5/4,0), (24/13,31/130), (40/13,41/78), (339/104,11/20), (14,11/20).
The bbar vertices are
(0,0),(5/3,0),(27/13,8/65),(75/13,0),(14,0).
The q vertices are
(0,0),(5/4,0),(24/13,31/130),(40/13,41/78),(45/13,15/26),(75/13,11/26),(15/2,1/4),(14,1/30).
Exact integration by trapezoid over all rational affine breakpoints gives
G=6671/2028,
B=128/507,
F=∫f=354049/54080,
H=∫min(f,q)=42461/12480.
Thus
λ ≥ (H+B−G)/F = 59273/1062147 > 279/5000,
since 59273·5000−1062147·279=25987>0. All decimal references are only explanatory, not evidence.

## 4. Evidence and boundary
Exact replay constructs original and complementary kernels with rational harmonic entries independently, directly verifies all same-parity product identities for primes 7≤p<120, including 54 nonzero alternating-harmonic intervals, computes full p-local denominator-cleared matrices for four scales L=13,26,39,52, and confirms the new positive unconditional rank defects. Its 22,662 literal factor entries, 216 ambient matrices (45 with strictly positive baseline), 273,780 scaled p-integrality/entry checks and exact piecewise-affine integration all passed. No WSS hypothesis was manufactured or finite scan extrapolated.

The companion same-parity rank lemmas and ambient rank upper bound have native Lean proofs against the compiled, staged preceding companion field/interval modules. Those predecessor modules are not asserted to be merged into protected dev; analytic PNT, original-paper boundary transport and valuation density argument remain written mathematics, not complete kernel formalization. The exact new WSS theorem is a density strengthening, not a claim of existence or global resolution.
