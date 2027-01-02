# Complete effective all-prime ratio-density decision for standard-seed cubic recurrences

Companion theorem extending the general-order equal-slope result in `jan03-general-order-standard-seed-equal-slope-density-proof.md` (previously sealed source SHA986ab57840f89b2cb8fe894663db8ffcbb5bda3430d328a82e6151abbeb71b01). This completes the **entire standard-seed k=3 sector**, not arbitrary initial seeds k=3 or all-order Sanna Question1.3.

## Exact classification

Let x_0=x_1=0,x_2=1 and x_{n+3}=a x_{n+2}+b x_{n+1}+c x_n with integer a,b,c and c≠0. Fix a prime p. Let roots counted with multiplicity of P(X)=X³−aX²−bX−c have p-adic valuations sorted s1≤s2≤s3 (all nonnegative).

* If s1=s2=s3, density iff the companion has infinite projective order, by sealed general-order equal-slope theorem. It is a terminating integer test C^N non-scalar with N=lcm(1,...,2·3^4).
* If s1<s2, nondense by its unique-minimal-root theorem.
* It remains s=s1=s2<s3. Let λ1,λ2 be the two minimal roots, and μ the unique larger root, in Q_p by valuation invariance. If λ1=λ2, dense. If distinct and α=λ1/λ2 is torsion, nondense (including the potentially delicate exact dominant-cancellation branch). If distinct and α non-torsion, use the equal-slope order-two arbitrary-seed density decision of protected WSS_ORDER_TWO_ARBITRARY_SEED_RATIO_DENSITY.md on the dominant two-term sequence defined below. Its answer is the answer for the cubic raw sequence. This includes p|c with positive/fractional minimum slope and zero-free dominant orbit where the finite unit-coset test is necessary.

Thus all primes for standard-seed cubics are classified by finite arithmetic with algebraic Q_p numbers. Not a claim of efficient complexity. No additional whole-open-problem KPI.

Primary Sanna 2017 Q1.3 (arbitrary seeds and orders), Antony–Barman 2023 Bull. Aust. Math. Soc. 108,19–28 Thm1.3/Cor1.4 and arXiv:2408.06949v1 Thm1.2–1.4/1.6 discuss selected Pisot, irreducible, integer-root and repeated-root cubic cases at good primes. Exact latest core search found protected WSS_ORDER_TWO_ARBITRARY_SEED_RATIO_DENSITY.md source index c4264a35e689b59c188d63587a14c78acfe00b72, the genuinely complete k2 decision used here; no existing complete cubic standard-seed arbitrary-prime decision located. Targeted public searches for cubic bad-prime two-unit-root and mixed slopes returned those special results and earlier uniform distribution work, not this full decision. Bounded priority only.

## 1. Dominant two-root decomposition

Assume s1=s2=s<s3=v_p(μ)=z. Let K be Q_p if λ1,λ2 split, or the quadratic local field in which they are conjugate (repeated roots are in Q_p). Since μ is simple and fixed by local Galois, μ∈Q_p. All these objects are algebraic over Q. Standard seed generating function is zeta²/[(1−λ1 zeta)(1−λ2 zeta)(1−μ zeta)]. For distinct λ1≠λ2 ordinary partial fractions give
 x_n=d_n+C_μ μ^n,
 C_μ=1/[(μ−λ1)(μ−λ2)]≠0,
 d_n=A λ1^n+E λ2^n,
 A=1/[(λ1−λ2)(λ1−μ)], E=−1/[(λ1−λ2)(λ2−μ)].
 Both coefficients nonzero, and d_n∈Q_p by Galois or subtraction of μ term. Equivalently
 d_n=A λ2^n(α^n−η), α=λ1/λ2, η=(λ1−μ)/(λ2−μ).
 Both α and η units; in nonsplit case both have norm one. The subdominant term has slope z>s. For repeated λ, Hermite partial fraction gives
 d_n=λ^n[n/(λ(λ−μ))−1/(λ−μ)^2],
 C_μ=1/(μ−λ)^2.
 For example this follows by differentiating λ^n/(λ−μ) with respect to λ; equivalently take the limit of the two simple-root terms. All identities are literal for each n≥0.

## 2. Repeated minimum and non-torsion with a normalized zero

Repeated minimum λ∈Q_p and d_n exponential times a linear factor with simple root n_*=λ/(λ−μ)∈Z_p^×. Let T clear the rational slope and make λ^T/p^{sT} sufficiently near identity; choose residue j mod T so n_*∈j+T Z_p (take its residue mod p^{v_p(T)} among 0≤j<T). Then after normalization d_{j+Tt}=p^{sTt} f(t), where f is analytic on Z_p, has a simple zero at t_*=(n_*−j)/T. This gives density of actual x_n by fixed-gap lemma below. Notice the normalized root belongs to p-adic domain because λ has strictly smaller valuation than μ.

Distinct α non-torsion. The closure H_α of powers α^n in K^× is a finite union of compact principal cosets. The normalized dominant term has a zero on the p-adic orbit iff η∈H_α. Choose T also so λ_i^T/p^{sT} and α^T lie in 1+p² O_K, with sT integral. Existence: clear s denominator and use the finite unit quotient mod p² O_K. Then f_j(t)=A λ2^j exp(t log(λ2^T/p^{sT}))(α^j exp(t log α^T)−η) is normalized d_{j+Tt}, Q_p-valued by continuity and density of nonnegative integers. If η∈H_α there exist j∈{0,...,T−1} and t_0∈Z_p with α^j (α^T)^{t_0}=η, by compactness and density of powers Z_{≥0} in Z_p. Its derivative at t_0 nonzero due injectivity of log on 1+p² O_K and α infinite. Thus f_j has a simple zero.

The criterion η∈H_α is effective here also directly. In quadratic nonsplit field, both units norm one; log near1 lands in trace-zero Q_p line (trace log equals log norm), and log α^T nonzero. If split, K=Q_p itself gives one-dimensional log space. Let e=v_p(α^T−1)≥2 (finite, possibly half-integral); v(log α^T)=e. For each j, γ=η α^{-j} belongs to closure of α^T powers iff v(γ−1)≥e: forward clear by log with z∈Z_p, converse γ sufficiently close to1 and logγ/logα^T∈Q_p by common line, its valuation nonnegative, so exponent in Z_p. Finite exact algebraic valuation comparison decides the zero case. This is not needed to decide projective finite cases below.

For any analytic normalized dominant subsequence d_{j+Tt}=p^{M t}f(t), M=sT≥0 integer, with a simple zero t_*, choose N such that g(y)=f(t_*+p^Ny)/(f'(t_*)p^N) is restricted analytic with g(y)≡y and g'(y)≡1 modp, unique zero0. If M=0, its image contains a ball at zero; take sequences of nonnegative integers t_i→t and also t_i→∞ in the ordinary sense. The actual x terms approach the normalized dominant values since μ^{j+Tt_i}→0. Hence actual value closure includes the ball, ratios dense.

If M>0, take any nonzero target r∈Q_p and positive integer h=p^N h' with Mh>v(r). Set β=p^{Mh}/r∈pZ_p\{0}. Solve βg(y+h')−g(y)=0 by Hensel (reduction −y and derivative −1). Neither argument is zero because h'≠0. At t=t_*+p^N y, we get f(t+h)/f(t)=r/p^{Mh}. Approximate t_i→t by nonnegative integers tending ordinarily to∞. Then
 x_{j+Tt_i}/d_{j+Tt_i}→1 and x_{j+T(t_i+h)}/d_{j+T(t_i+h)}→1:
 the normalized dominant values tend to nonzero constants and normalized errors from μ have valuation growing like (z−s)Tt_i. The actual ratio therefore tends to r, with the exact p^{Mh} factor compensated. This proves density at all s, including strictly positive fractional slopes, for both repeated minimum and non-torsion normalized-zero cases.

## 3. Non-torsion zero-free sector: exact transfer of all order-two decisions

Assume α non-torsion, η∉H_α. Compactness gives 0≤v_p(α^n−η)≤W uniformly in n, because the compact orbit closure avoids η. Hence v_p(d_n)=s n+O(1), and x_n/d_n→1 as n→∞ in ordinary indices. For s=0, actual nonzero valuations bounded, so nondense.

For s>0, use the protected exact order-two arbitrary-seed decision, on the recurrence for d_n:
 a'=λ1+λ2∈Z_p, b'=−λ1λ2∈Z_p\{0}, seeds d0,d1∈Q_p.
 These coefficients and seeds are algebraic elements of Q_p, not necessarily rational integers; multiply both seeds by a fixed p-power if needed to make them integral (ratios invariant). The exact protected proof extends without change: it is based on valuation-normalization of two-step matrix, integral unit-determinant projective orbit, exact residue arithmetic and finite Möbius ball cover. Every used operation (matrix entries, valuations, residues, finite matrix orders) is available by exact finite local algebraic arithmetic. In particular its normalized trace (a'^2+2b')/p^{v_p(b')} and determinant b'^2/p^{2v_p(b')} remain in Z_p with unit determinant, not relying on ordinary integrality in Z. Its nonzero rows and orbit centers are in Q_p; the proof only requires denominators be p-units after common p-power scaling, not rationality. We invoke the actual donor [order-two arbitrary-seed decision] §2–4: the compact projective orbit (also every tail) is finite union of exact projective balls; in zero-free positive slope its criterion enumerates finite eligible gaps for each valuation and tests unit-ball coverage, periodic via a finite modular matrix order. All arithmetic over algebraic Q_p requires only finite first nonzero p-adic valuation (exact equality is decidable in finite number fields), or bounded precision congruences, and finite modular powers. Thus this is an effective decision for d_n, not a new black-box analytic assumption.

If d ratios dense, that donor proof realizes every target valuation-shell point by ratios with both indices arbitrarily large: its projective orbit is equally covered by every tail, and positive or negative fixed gaps are permitted after taking a sufficiently late tail. The uniform x_n/d_n→1 therefore gives actual cubic density. Conversely, if d ratios nondense, some open ball of a fixed nonzero valuation t is missing from their closure. At that fixed valuation, actual pairs with both indices sufficiently large are also d ratios of the same valuation and have ratio relative error tending uniformly to zero. Membership in the clopen missing ball cannot appear for such pairs, because valuation t is fixed and arbitrary deep relative precision is available. For either index in finite initial segment, the other index is bounded on this valuation shell (v_p(x_n)=s n+O(1) eventually), giving only finitely many exceptions. A nonempty open p-adic ball minus finitely many isolated points is still not covered densely. Thus cubic ratios nondense iff d ratios nondense in this sector. This transfer is essential: just comparing normalized value sets, or saying every high-order recurrence inherits density from one term, would be false.

## 4. Torsion minimum without exact cancellation

Now α has finite order h. If η∉<α>, there are no dominant zeros. If s=0, valuations bounded as above, nondense. If s>0, write each n=r+h i. Then d_n=D_r A_0^i with D_r=d_r≠0, A_0=λ2^h∈Q_p (in nonsplit case α^h=1 implies conjugate λ1^h=λ2^h), a_0=v_p(A_0)=hs∈Z_{>0}. On each branch x_n/d_n→1. At a fixed valuation t, the difference i−j between two large ordinary branches is forced to at most one value for each residue pair. The corresponding ratios converge to one limit; early exceptions finite. The closure in the clopen shell is countable, not dense, by same argument as unique-minimal case. No misleading normalized value-only inference.

## 5. Exact dominant-cancellation torsion cases: only three local shapes

Suppose η=α^{r0}∈<α>. Neither η=1 nor η=α possible because μ≠0 and λ1≠λ2. The equation η=(λ1−μ)/(λ2−μ) yields
 μ/λ2=(α−η)/(1−η).
Its valuation z−s is strictly positive, and is integer or half-integer since K degree≤2. Decompose α,η into prime-to-p torsion and p-power torsion. They have the same residue because v(α−η)>v(1−η)≥0. For a root of unity of order divisible by part prime-to-p, its prime-to-p part injects in residue field; roots of order p^u have v(ζ−1)=1/(p^{u−1}(p−1)). Hence α/η is a nontrivial p-power root of unity; possible cyclotomic degrees in K (≤2) force p=2 or3. At p=3, only p-power order3 possible; at p=2 only ≤4. We list and justify all possibilities:

* If α has nontrivial prime-to-p part, η has same, so v(1−η)=0 and z−s=v(α/η−1). For p=2, prime-to-p part exists only in unramified quadratic K (residue F4) and is order3. K cannot contain primitive fourth root since v(i−1)=1/2 but valuations in unramified quadratic are integers, so p-power order at most2. Thus h=6, α primitive6, r0=4 (same tame class, changed 2-part), gap z−s=1. For p=3, residue F3 in the ramified quadratic K containing ζ3, so tame order2, h=6, r0=3 or5, gap z−s=1/2. (If unramified, ζ3 impossible because v(ζ3−1)=1/2.) Split local fields cannot supply additional cases: Q2 residue F2, Q3 has no ζ3.
* If α pure p-power, η has order at most order α, and if r0 divisible by p then α/η has full order, forcing v(α−η)≤v(1−η), impossible. Thus η has full order too; α/η must have smaller order, and positive valuation difference <1. At p=3 no smaller nontrivial p-power order possible. At p=2 the only case is α order4, η=α³, α/η=−1, v(α−η)−v(1−η)=1−1/2=1/2. This exhausts cases by degree≤2 and μ/λ2 nonzero.

For s=0, gap must be integer z, so only p2 unramified h6 r0=4. Here δ=v(λ1−λ2)=0 (α tame nontrivial), A,C_μ units, and v(α^r−η)=0 for r≠1,4 mod6, equals1 for r=1, and infinity for r=4. Thus ordinary branches r≠4 have eventually valuation0 or1, pure branch n≡4 mod6 has x_n=C_μ μ^n and v(x_n)=n because z=1. At any sufficiently large positive ratio valuation t, ordinary/ordinary impossible and ordinary/pure impossible; pure/pure valuations multiples6, pure/ordinary with ordinary denominator sufficiently late valuations ≡4 or3 mod6. For e.g. large t≡1 mod6 the only other ratios use some finite initial denominator and a uniquely determined pure index, so finitely many. Cannot be dense. This handles s=0 cancellation without pretending all d_n nonzero.

## 6. Positive minimum slope cancellation: exact cyclic coset obstruction

For remaining three shapes s>0. Put A_0=λ2^h, B_0=μ^h in Q_p, a_0=hs∈Z_{>0}, b_0=hz∈Z_{>a_0}, g=gcd(a_0,b_0). Let ordinary r≠r0 have D_r=d_r≠0 and large x_{r+hi}/(D_r A_0^i)→1; pure residue r0 has x_{r0+hj}=E_0 B_0^j exactly, E_0=C_μ μ^{r0}≠0. The valuation of ordinary/pure raw terms therefore equals v(D_r)+a_0 i eventually and v(E_0)+b_0 j exactly.

Fix shell t∈Z. Ordinary/ordinary pairs have only one possible gap for each residue pair and converge to single limits; pure/pure gives at most one ratio; initial exceptional pairs finite since all branch valuations grow. Cross pure numerator / ordinary denominator on branch r solves
 b_0 j−a_0 i=t−δ_r, δ_r=v(E_0/D_r), for sufficiently large indices. Existence iff g|(t−δ_r); choose b_0 u−a_0 v=g, n=(t−δ_r)/g, j0=u n,i0=v n. All large solutions i=i0+(b_0/g)ℓ,j=j0+(a_0/g)ℓ, ℓ→∞; asymptotic normalized unit ratio lies in one coset of the compact cyclic unit closure
 H=closure<γ>, γ=B_0^{a_0/g}/A_0^{b_0/g}∈Z_p^×.
 Indeed center p^{-t} E_0 B_0^{j0}/(D_r A_0^{i0}) multiplied by γ^ℓ is approximated relatively by actual ratios uniformly as ℓ→∞. Reverse orientation ordinary/pure has eligibility g|(−t−δ_r) and one inverse coset. Thus per target residue t modg, there are K_t cross cosets, with Σ_{t=0}^{g−1} K_t=2(h−1), counting duplicates/orientations generously. If some shell has K_t strictly less than the index of H's image in any finite unit residue quotient, its cross limit cosets miss a nonempty open unit residue ball. Actual cross ratios are eventually arbitrarily close to those cosets, hence eventually avoid that open ball, and finitely many exceptional cross points plus the finitely many ordinary/ordinary convergent sequences and pure/pure points cannot be dense in it. This argument is rigorous on a clopen shell and avoids the invalid statement that an arbitrary countable set cannot be dense: the other sequences have only specified finite limits and are compact after their limits are added. To prove nondensity it suffices to show index > average 2(h−1)/g.

Write μ=p^z w with w∈Z_p^×, z integer. Evaluate λ2^h directly from λ2=μ(1−η)/(α−η) in the three shapes (no extra arithmetic assumptions):

* p=2, h=4, η=α³: α²=−1, λ2=μ(1+α)/(2α), (1+α)^4=−4, so A_0=−μ^4/4, a_0=4z−2,b_0=4z,g=2. Unit γ=w^{-4} because b_0/g=2z even. Its image mod16 is identity (odd fourth power≡1 mod16), so index 8>2(h−1)/g=3.
* p=2, h=6, η=α⁴=−α: α²−α+1=0, λ2=μ(1+α)/(2α), (1+α)^6=(3α)^3=−27, so A_0=−27μ^6/64, a_0=6(z−1),b_0=6z,g=6. Unit γ=(−27)^{−z}w^{−6} reduces to 1 or5 mod8, hence image index at least2>10/6.
* p=3, h=6, η=α³=−1 or α⁵=1−α. For η=−1, λ2=2μ/(α+1), A_0=−64μ^6/27. For η=1−α, λ2=μα/(2α−1), (2α−1)^2=−3, A_0=−μ^6/27. Thus a_0=6z−3,b_0=6z,g=3. Unit γ is a sixth power: w^{-6}u^{-2z} for u=64 or1, the sign cancels because b_0/g=2z even. Its image mod9 is identity by group order6, index6>10/3.

In each case there is some t modg with fewer eligible cross cosets than this finite unit residue index. Thus nondensity. This completes all finite α cancellations, including the all-nonunit positive slope cases. The number theoretic restriction to three local torsion shapes and raw valuation-shell missing-coset bound are essential; neither finite projective order of the dominant pair alone nor a statement about normalized values alone proves nondensity for the perturbed cubic.

## Evidence

The exact replay checks the rational dominant decompositions, repeated-root and non-torsion positive/negative fixtures, literal unramified/ramified cyclotomic cancellation cases and unit-coset counting over finite modules. The full order-two finite decision is reused from protected source and exact donor replay. This is written proof plus exact arithmetic, not kernel-formalized or all-order arbitrary-seed Sanna closure.
