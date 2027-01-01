# Exact all-depth polynomial lifting and finite branch budget for FiboLaplace p-adic valuation trees

Primary: Flórez–Higuita-Diaz–Ramírez arXiv:2610.37356v1, §4.1 pp. 13 and §4.2 p.14 explicitly leave multiple-root branch continuation needing higher-order information, while §5 handles simple roots only; authors already gave the terminal conclusion for the entire p971,a=194 even residue class (Proposition 3.1) as a counterexample to Givens–Moll's question and p3 odd counterpart. Givens–Moll, Fibonacci Quarterly 58 (2020), 261–273, equations (1.13),(1.14), Prop.1.4 pointed out exceptional central prime p=97 with v_97(e_194)=2 and stated the number of branches modulo p remained open. Their Lemma3.1 gives a truncation of order modulus M. We do not re-claim their counterexamples or their open initial-branch COUNT. New result: explicit Gauss-content higher-order polynomial decision recursion, sharpening truncation from exponential p^N to O(pN), and exact uniform finite width/multiplicity budget with no simple-root assumption, plus complete central p97 branch. Search targeted FiboLaplace higher-order/p-adic Tate series found only these papers; organization FiboLaplace search empty, aside from sibling direct decorated path work. Standard p-adic analytic series arguments credited (Strassmann/Weierstrass), including the generic singular subtree degree budget of Kopp–Randall–Rojas–Zhu (arXiv:1808.10531) and subdivision-count subadditivity of Tonelli-Cueto (arXiv:2203.07016). Givens–Moll Proposition 1.4 already gives v97(e194)=2; the new central specialization is the all-depth law. no global-first problem KPI.

## 1. Exact analytic interpolants, compact precision complexity

Let e_n be the FiboLaplace values. At positive integer n,

 A(n)=e_{2n}/n = Σ_{k≥0} Π_{j=1}^k(n−j)(n+j),
 B(n)=e_{2n+1} = Σ_{k≥0} Π_{j=0}^{k−1}(n−j)(n+j+1).
These sums are actually finite at integers due to the factor n−j (A n≥1, B n≥0). Write P_k,Q_k for the respective products, with empty product1. Interpolate A,B at every p-adic x by the same series; actual even e_{2n} is interpolated as E(x)=xA(x).

For every x in Z_p the two factors in each product run along two strings of k consecutive residues, so for every s≥1 each string contains at least floor(k/p^s) factors divisible by p^s. Counting each factor with multiplicity (even if both coincide), pointwise valuations v_p(P_k(x)),v_p(Q_k(x))≥2Σ_{s≥1} floor(k/p^s)=2v_p(k!). Thus uniform pointwise convergence, and for precision p^N the tail starting at k=p ceil(N/2) is zero uniformly. This improves the earlier M-term (M=p^N) truncation to O(pN) terms, without assumptions on n.

More important for lifting, take any p-adic disk x=a+p^r t (r≥1), t in Z_p. Among the linear factors of each product in t, coefficients are all divisible by p^s for every s≤r when the constant residue is zero mod p^s. Hence their Gauss valuations satisfy
 v_Gauss(P_k(a+p^r t)),v_Gauss(Q_k(a+p^r t)) ≥ 2Σ_{s=1}^r floor(k/p^s) ≥ 2floor(k/p).
This is coefficientwise, not only on values; the infinite sums converge in the Tate algebra Z_p⟨t⟩. For E multiply the first series by a+p^r t, which retains the bounds. For a disk and any precision N, truncate k≥p ceil(N/2) and calculate polynomial coefficients modulo p^N. Further, the coefficient of t^j is divisible by p^{rj} because every polynomial product was obtained by substitution x=a+p^r t into integer polynomial, and limits are coefficientwise. Consequently terms j≥ceil(N/r) can be discarded even during multiplications. The sharper cutoff min{k:2Σ_{s≤r}floor(k/p^s)≥N} is also available; no division, no exponential n range, all primes including 2.

## 2. Effective general polynomial gate for singular branches

Take F=A,B or E, a specific disk D=a+p^r Z_p, and denote the Tate expansion F(a+p^r t)=Σ c_j t^j. It is not identically zero: choose any sufficiently large positive integer in D; the corresponding original recurrence value is positive (A and E with even index, B odd). Thus the Gauss content ν=min_j v_p(c_j) is finite. It is effectively determinable: increase precision N until one coefficient is nonzero modulo p^N, using §1 finite truncation and finite coefficient rank. Alternatively one actual positive-integer value gives a finite upper bound on ν. Form the nonzero polynomial

 G_D(t)= Σ (c_j/p^ν mod p)t^j ∈ F_p[t],
 d_D=deg G_D ≤ floor(ν/r).

For a digit b∈F_p with G_D(b)≠0, the entire child disk has valuation exactly ν. If G_D(b)=0, pass to child D'=a+p^r b+p^{r+1} Z_p and apply the same gate. This is exact for singular roots at arbitrary depth, no first derivative or numerical root solve required. In particular ν increases by ≥1 for every continued child. For a fixed positive integer n this process terminates after at most v_p(F(n))+1 continued children, since ν≤v_p(F(n)) and ν strictly increases. The resultant leaf gives the exact valuation. For a genuine p-adic zero it continues forever; conversely if a nested chain never terminates, its unique limiting p-adic point is a zero by continuity and increasing ν. The method may temporarily retain a child that ultimately has constant valuation larger than its parent's content, so retained children are exact higher-valuation candidates, not asserted to be all infinite branches.

Special second-order case: when r=1, c0 divisible p² and c1 divisible p² (multiple root that survived to p²), write
 F(a+pt)/p² mod p = c0/p² + (c1/p²)t + (c2/p²)t²
unless all three coefficients vanish; coefficients j≥3 vanish automatically. This explicitly gives higher-order lifting at precisely the cases deferred in the 2026 paper. If the quadratic discriminant is nonzero, each of its zero digits is simple in this normalized series and hence produces exactly one straightforward Hensel-lifted p-adic zero, or none if discriminant nonsquare. If the polynomial is linear, same simple-root analysis. If repeated or identically zero use the general gate, not an unjustified uniqueness claim.

## 3. Strong uniform branch-width budget, including repeated roots

Let b be a root of G_D of algebraic multiplicity m_b. Expand p^(−ν)F(a+p^r(b+y)) as a Tate series in y. Translation by integral b preserves convergence; its reduction is exactly G_D(b+y). Therefore its coefficient of y^{m_b} is a p-adic unit, lower coefficients divisible by p. Substituting y=p z gives the child normalized series. Its content increment ν'−ν satisfies 1≤ν'−ν≤m_b because the degree-m_b coefficient now has exact valuation m_b. Every higher degree j>m_b has valuation at least j, hence cannot survive child reduction. Thus d_{D'}≤m_b. Summing over all root digits,

 Σ_{continued children D'} d_{D'} ≤ Σ_{b root} m_b ≤ d_D.

This is independent of depth, singular multiplicity and whether a reduced polynomial vanishes as a function on the entire residue field. Consequently the total degree budget of candidate branches can NEVER increase, and number of genuinely nonconstant disks at each depth is bounded by the finite sum of reduction degrees at depth1. Nonroot child disks have constant valuation, and degree-zero reduction likewise yields constant valuation. Every infinite root chain contains a nonconstant disk at all depths (positive integers exist in it and F has a zero); thus the number of infinite chains and of actual p-adic zeros is bounded by that same computable initial degree budget. This strengthens mere existence of a lifting recursion by proving uniform finite branching width over arbitrarily high levels. It does not determine a simple closed formula for the initial number of residue roots as p varies.

At each actual p-adic zero α, on its enclosing disk the Tate power series is nonzero and after translation by α has some least nonzero coefficient of order m≥1. For sufficiently small neighborhood of α higher powers are strictly smaller in p-adic norm than the first, hence the valuation is exactly m v_p(x−α)+constant there. Together with the finite zero count and compactness, this describes the eventual full tree: finitely many zero-centered infinite rays with explicit integer slope, and valuation locally constant off those rays. No assertion that every zero is rational or simple, nor that finding exact rationality is algorithmically decidable.

## 4. Literal exceptional branches and evidence

At p=971, reproducing the paper's established entire a=194 even residue class and deriving the reflected a=777 class, both have Gauss content 1 and constant reduction [473]. Thus for every n≡194 or777 mod971, v_971(e_{2n})=1, not just first example. Reflection follows also from A(−x)=A(x) and derivative content. This is not a second independent counterexample KPI.

At p=97 central disk x=97t, A(97t) has content1 and constant reduction [65]. This can be checked solely by the finite Gauss rule modulo97², and also follows from known single value v_97(e_194)=2 plus the even symmetry: A(97t) is independent of t mod97². Consequently v_97(e_{2n})=v_97(n)+1 for EVERY positive n divisible by97; the E(97t) disk has content2, normalized reduction 65t, exactly one infinite zero branch despite mod-p singularity. Explicit uniform branch beyond prior single n=97 value.

Exact source replay `experiments/fibolaplace-singular-valuation/replay.py`: 3,522 interpolation checks against independent literal factorial quotient formulas, 346 Gauss-tree nodes, 110 child multiplicity budget tests, 3,168 sampled terminal valuations, explicit p971 reflected and p97 central reductions; all EXIT0. All-depth theorem comes from the analytic bounds, not finite tests.

Separate exploratory exact integer recurrence scan over every odd prime p<30000, all noncentral even initial residues a≠0 and all odd residues, found precisely the known terminal singular cases p=3 odd a=1 and p=971 even a=194/777; none of these had valuation≥2 at the root. This is finite evidence only, not a claim that no noncentral singular surviving root exists. Source theorem and Gauss recursion remain valid regardless of any such future case. No remote writes or Lean compilation.
Independent proof and untouched exact replay passed; no public first-solve or generic root-lifting novelty claim.
