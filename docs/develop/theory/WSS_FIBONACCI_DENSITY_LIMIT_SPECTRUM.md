# All-index asymptotic Fibonacci residue density and discrete candidate limit spectrum

## Result, public question, and prior

Bragman–Rowland, Research in Number Theory 11 (2025) 88, https://doi.org/10.1007/s40993-025-00667-1, introduction (after examples, published lines123–126) asks whether limiting Fibonacci prime-power residue densities may be arbitrarily small and more generally what their limit points are. Our protected prior trureturing-source-theories dev `docs/develop/theory/PERIODIC_TREE.md` blob f00e48fd76275b928be8c175b5f7071c5b57b027 §§FD.1–FD.7, merged trureturing #7708, already proves zero is a limit point by Stewart large-prime-divisor theorem; also exact WSS depth threshold. We credit that and do NOT count it again. Javaheri, Fibonacci Quarterly 60.1 (2022), 48–51, https://mathstat.dal.ca/FQ/Papers/60-1/javaheri01142021.pdf, Thm1 proves global upper asymptotic 3/4 for ordinary residues, Thm2 split upper 3/4, Thm8 exact maximal inert Pisano period size and Cor9 conditional attainment 3/4 for ordinary residues. These are prior. A bounded protected PR/source and primary literature search found no matching full subgroup-index candidate spectrum. This new theorem gives a uniform asymptotic at every subgroup index and an explicit discrete candidate classification for prime-power limiting density, reducing actual positive attainment to the exact unresolved order/Wall-index prime distribution. No claim of full positive limit-point determination, no WSS existence or independent open-problem KPI ahead of review.

Let p>5 prime, ε=(5/p), φ=(1+√5)/2 in Fp if split, Fp² if inert. Let G=Fp× in split case, norm-one subgroup of Fp²× in inert case, cyclic order p−ε. Let H=<φ²>≤G, h=|H|, d=(p−ε)/h, and m_E=2 if h even and 1 if h odd. Let Ω_p actual Fibonacci residues mod p and δ(p) limiting density of residues mod p^k. Put
 A(d,m)=1/(dm)+1/(2d)−1/(2d²m), m=m_E.
Then a uniform bound (independent of p and subgroup index)
 | |Ω_p|/p − A(d,m_E) | ≤ 3/√p + 12/p
holds for all p>5. If Wall index e=v_p(F_{p−ε})=1, also
 |δ(p)−A(d,m_E)| ≤ 3/√p + 15/p.
If e≥2, δ(p)<1/p by protected FD11 (or weak O(1/p) directly from Bragman–Rowland).
Consequently every positive limit point of δ(p), along primes p→∞, belongs
 {1/d−1/(4d²): d≥1, d even or 5∤d} ∪ {3/(2d)−1/(2d²): d≥2 even}.
Zero is a limit point by protected FD. A positive candidate is an actual limit point iff there exist infinitely many primes with e=1 and one of its parameter pairs (d,m_E), with split/inert restrictions below. The set of candidates is discrete away from zero, all rational, and only accumulation among candidate values is zero. Split primes limsup δ≤5/8, inert ≤3/4. The global 3/4 upper for ordinary residues was already Javaheri; new is all-index asymptotic, sharper split maximum, and restricted limit spectrum. We do not assert any positive candidate attained unconditionally.

## 1. Actual even/odd residue images and their fibres

Choose √5 and φ, with conjugate ψ=(1−√5)/2=−φ^{-1}. Binet formula valid mod p. Every even sequence index n=2j gives y=φ^{2j}∈H and F_n=(y−y^{-1})/√5, and every y∈H occurs (cyclic orbit j). Every odd n=2j+1 gives z=φ^{2j+1}∈φH and F_n=(z+z^{-1})/√5. Thus Ω_p=E∪O with E image of first map over H and O second over φH. In split case H⊂Fp× and φH⊂Fp×. In inert case φ^p=ψ=−φ^{-1}, so N(φ)=−1, N(φ²)=1; y^p=y^{-1}, z^p=−z^{-1}, and both displayed ratios belong Fp because √5^p=−√5. Therefore Ω_p literally consists of these two images in Fp, not a substitute over extension.

The even collision equation y−1/y=y'−1/y' factors (y−y')(1+1/(yy'))=0. Its only potential second point is y'=-y^{-1}; it lies in H iff −1∈H (if any y∈H then y^-1∈H). This iff h even since H cyclic. Set m_E=2 when h even, else1. If m_E=2, the involution has at most two fixed points y²=−1; all other fibres have size2. If m_E=1, all fibres size1. Consequently ||E|−h/m_E|≤1.
The odd collision equation z+1/z=z'+1/z' factors (z−z')(1−1/(zz'))=0. The second point z^-1 always in φH since z^-1=φ·φ^{-2}·(z/φ)^{-1} and φ²∈H. At most two fixed points z²=1. Thus ||O|−h/2|≤1.
For mixed image overlap let J number of ordered pairs (y,z)∈H×φH with y−y^{-1}=z+z^{-1}. For each common image value, pair multiplicity is m_E·2 except possibly images of even or odd fixed points (at most four values). At an exceptional value actual multiplicity between1 and 2m_E. Hence
 ||E∩O|−J/(2m_E)|≤4.
Combining gives
 | |Ω_p|−h/m_E−h/2+J/(2m_E) | ≤6.   (1)
No parity assumptions omitted.

## 2. Mixed collision curve over both tori

Algebraic torus T over Fp is split G_m when ε=1, and the norm-one torus of Fp²/Fp when ε=−1. T(Fp)=G. In the inert case the odd coset φT is a norm−1 torsor trivialized by φ ∈Fp² with norm−1. Over Fp algebraic points, define base mixed curve C in T×φT by equality (y−1/y)/√5=(z+1/z)/√5. This is one Fp-valued equation because both numerators anti-invariant under quadratic conjugation as above (split immediate). Thus C defined over Fp. Over algebraic closure k=Fbar_p choose one coordinate of the split torus; y,z independent nonzero coordinates with equality y−1/y=z+1/z. Put t=y/z; polynomial identity gives yz(y−z)=y+z, hence
 z²=(t+1)/(t(t−1)), y²=t(t+1)/(t−1), yz=(t+1)/(t−1).
The affine domain has t not 0,1,−1,∞, and z≠0. This is a smooth affine double cover of the t-line with four omitted branch points. Nonzero char p odd ensures distinct branch points and separable, smooth (2z≠0). Smooth projective normalization has genus1 by Riemann–Hurwitz double cover, tame ramification at t=0,1,−1,∞ only. Denote the unique projective points above them by P_0,P_1,P_{−1},P_∞. The affine curve is precisely the projective curve minus these four points: rational coordinate expressions invert t=y/z, z, and no additional zero/pole of y,z outside them. This is geometric statement; over Fp these four points may have nontrivial descent, but count of omitted rational points bounded by geometric count.

The following orders taken on projective genus1 geometric curve follow from branch index2 and the local square expressions:
(ord_{P_0} y, ord_{P_0} z)=(1,−1);
(ord_{P_∞} y, ord_{P_∞} z)=(−1,1);
(ord_{P_{−1}} y, ord_{P_{−1}} z)=(1,1);
(ord_{P_1} y, ord_{P_1} z)=(−1,−1).
No other zeros or poles.
Also yz is not a square in geometric function field k(C). Its divisor is 2P_{−1}−2P_1. If yz=w², then div(w)=P_{−1}−P_1, impossible: a nonconstant function with exactly one simple pole on smooth projective genus1 curve induces a degree-one map to P¹ and would make genus0. Distinct points are assured by t coordinates. Constant factors over k do not change square status.

## 3. Kummer independence and uniform overlap estimate

Let d divide p−ε, hence p∤d. Consider affine cover C_d defined over Fp by variables v,w∈T, y=v^d, z=φ w^d, with mixed equality above. For rational points y∈H and z∈φH precisely because in cyclic G of order d h, H unique subgroup of order h equals dth-power image. Each pair has exactly d choices of v and d of w in T(Fp). Thus #C_d(Fp)=d² J exactly.

Over algebraic closure k the torus coordinates reduce to ordinary G_m variables and C_d obtained adjoining dth roots of y and z/φ. The latter constant φ is a dth power in k; ignore in Kummer class. Claim classes y,z independent modulo dth powers, i.e. y^a z^b∈k(C)^{×d} with 0≤a,b<d implies a=b=0. Orders at four points yield a−b≡0 and a+b≡0 modd. If d odd, immediate both zero. If d even, only extra possibility a=b=d/2. Then (yz)^{d/2} would be dth power, so for some w, (w²/(yz))^{d/2}=1 in function field. This quotient therefore root of unity in constant field k; since k algebraically closed, absorb its square root and deduce yz is square. Contradiction to §2. Thus independence for every d including d even.

Standard Kummer theory over function field containing μ_d now gives extension degree d² and connected (geometrically irreducible) C_d. More explicitly the group generated by [y],[z] in k(C)×/k(C)×d has d² elements, hence degree d² of simultaneous radicals. The map over affine C is finite étale (both functions units, p∤d), so affine cover smooth, no extra components. Compactification by smooth projective normalization over finite field yields geometrically connected curve of genus g_d. Its map to base degree d² is tame, ramifies only at the four omitted base points since the affine cover étale. Each branch point total contribution Σ(e_Q−1)≤d² (over geometric closure), hence Riemann–Hurwitz gives 2g_d−2≤4d² and g_d≤1+2d² (base genus1). At most 4d² geometric points added for compactification, hence at most that many rational ones. The Hasse–Weil bound for smooth projective geometrically connected curve gives
 |#C_d(Fp)−p| ≤ 1+2g_d√p+4d²
 ≤1+(2+4d²)√p+4d².
Divide by d² and use d≥1:
 |J−p/d²| ≤ (4+2/d²)√p+4+1/d² ≤6√p+5.    (2)
This argument is uniform in d; no unstated fixed-degree hypothesis. It works for inert twists because the morphism and rational fibre count were torus-defined over Fp and irreducibility tested geometrically; no substitution of Fpbar point count for Fp points. No reliance on independence heuristic or character-sum cancellation without proof.

## 4. Uniform asymptotic and split/inert restrictions

From (1) and (2),
 | |Ω_p| − [h/m_E+h/2−p/(2d²m_E)] |
 ≤6+(6√p+5)/(2m_E)≤3√p+8.5.
Since h=(p−ε)/d, replacing h by p/d incurs at most (1/m_E+1/2)/d≤1.5. Thus total ≤3√p+10, so stated looser bound 3√p+12 holds. After division by p the approximation is A(d,m_E) as claimed.

If split, φ² is square in G=Fp×, hence H contained in the square subgroup, so d even (at least2). If inert, φ² is NOT square in G: its only square roots in Fp² are ±φ (p odd), both have norm−1, not +1. Since G cyclic even order, φ² nonsquare means its discrete exponent in a generator is odd. The index d is gcd of that exponent and |G|, hence d odd, and h=(p+1)/d even. Also 5∤d in the inert case: p≡2 or 3 mod5 implies 5∤(p+1)=d h. Therefore m_E=2 in inert case. Split h may even or odd. Write m_E=2 gives f(d)=A=1/d−1/(4d²); split d even or inert d odd with 5∤d, so positive candidate f(d) for positive integers d that are even or not divisible by 5. m_E=1 gives g(d)=3/(2d)−1/(2d²) with d even (split only). These formulas strictly decrease with d within each family for d≥1 or d≥2 respectively, obvious derivative or discrete subtraction. Split max over both is g(2)=5/8 (f(2)=7/16); inert max f(1)=3/4. No claim every index occurs or every candidate distinct across families.

## 5. Prime-power density and precise limit points

Bragman–Rowland Thm1 exact formula δ=N(p)/p^e+Z(p)/(2p^{2e−1}(p+1)), with at most two Lucas-zero indices. When e=1, N(p) differs from |Ω_p| by at most2 since remove at most two indices (each contributes at most one distinct residue), and 0≤Z≤2. Thus |δ−|Ω_p|/p|≤2/p+1/(p(p+1))<3/p. Combine §4 for claimed uniform error. When e≥2, protected FD11 establishes δ(p)<1/p, directly from Bragman formula and prior FD10. Even without this sharper threshold, N≤Pisano period ≤2(p+1) and Z≤2 gives O(1/p), sufficient for limits. Do not apply e=1 approximation to WSS primes.

If a sequence of distinct primes tends to positive limit L, WSS cases cannot occur infinitely often by δ<1/p, so eventually e=1 after discarding any finitely many WSS terms. As d→∞, both f(d),g(d) tend0 and uniform error tends0. Thus d must be bounded eventually on this sequence (otherwise a subsequence d→∞ forces limit0), and after a subsequence d,m_E fixed. Hence L=f(d) or g(d) in displayed spectrum. Conversely, for any fixed allowed parameter pair, along infinitely many primes with that pair and e=1, the uniform error implies convergence to its candidate. A positive candidate which happens equal to another pair's value is attained iff infinitely many primes occur for at least one matching pair with e=1. This is exact reduction of remaining positive-point problem to bounded-index non-WSS prime distribution, not its resolution.
 Every δ(p)>0, zero is not a value but is accumulation point by protected FD3. Since candidate f,g are strictly decreasing tending zero, no other accumulation of candidate values away from zero. Consequently actual set of limit points contains zero and is a closed subset of the displayed explicit countable rational spectrum. Positive limit points cannot form an interval or be irrational. In particular split-prime limsup δ≤5/8 and inert ≤3/4. Global max 3/4 is prior for ordinary residues (Javaheri Cor9); here 3/4 for limiting prime-power density iff infinitely many inert p with d=1 and e=1 (because only f(1) has that value). d=1 inert means φ² full order p+1, hence Pisano period 2(p+1), since any period must even det and then minimal even exponent is twice h. This last condition adds non-WSS to Javaheri's mod-p attainment.

## 6. Exact finite replay and scope

Replay enumerates actual Fibonacci recurrence modulo p, actual field arithmetic for split/inert with φ and norm-one torus, verifies even/odd coverage and fibre sizes, mixed pairs, rational-point cover count d² times pair count on controlled prime range; tests uniform bounds using integer squaring (no approximate real arithmetic). It also tests all d Kummer class residue congruences a±b=0 modd; the exclusion of the last square case is a mathematical genus1 divisor argument above, not finite enumeration. The large-prime-order infinitude and WSS absence/existence are not established. No Lean formalization of Hasse–Weil/Kummer theorem here.

### Set accumulation versus sequence subsequence
The conclusion also holds for the ordinary topological accumulation points of the SET of density values {delta(p): p prime}, not just subsequential limits along distinct primes. In fact any positive real L occurring as a subsequential limit along distinct primes is rational by the proved candidate classification. A fixed positive rational L=A/B in lowest terms cannot occur as delta(p) for infinitely many p. For WSS p, delta(p)<1/p excludes sufficiently large p. For non-WSS p, Bragman–Rowland gives p L=N(p)+Z(p)/(2(p+1)), with N(p) an integer and 0<=Z<=2. If B>1 and p>B is coprime to B, the fractional part of pL is at least 1/B, while the right-hand side has fractional part in [0,1/(p+1)], contradiction. If B=1, then a positive integer L is at least1, impossible for all sufficiently large p by the already proved upper limsup 3/4. Thus every positive candidate attained by infinitely many primes is approached by infinitely many DISTINCT density values; a finite set of distinct values converging to L would force eventual equality and infinitely many repetitions. Conversely any topological accumulation point of the set arises from distinct values, hence distinct primes tending to infinity after subselection. Zero is positive-prime limit by protected FD3 and never itself a density value, so both definitions agree there too. The candidate attainment statement is therefore valid for the published set-limit wording. This fixes the set/subsequence convention without changing formulas or claiming any actual positive attainment.
