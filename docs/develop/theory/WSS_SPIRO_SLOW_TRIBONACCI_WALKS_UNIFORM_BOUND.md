# An affirmative solution of Sam Spiro's Question 3.3: the number of slow Tribonacci walks is uniformly bounded

## Original question and scope
Sam Spiro, *Problems that I would like Somebody to Solve*, 17 May 2021, §3.2 (printed p.4), Question 3.3. Primary URL: https://mathweb.ucsd.edu/~sspiro/Research/Problems2Solve.pdf#page=4. The exact question asks whether there exists an absolute c such that, for every n, the number p(n) of n-slow Tribonacci walks is either infinite or at most c. A walk is an ordered positive-integer triple (w1,w2,w3), with w_k=w_(k−1)+w_(k−2)+w_(k−3) for k≥4. It is n-slow if it attains n at the maximum possible index among all such triples. The question is an exact, global bound, not a limiting density assertion. The source gives p(1)=p(2)=∞, p(3)=1, p(61)=9. Related broader primary source: Chung–Graham–Spiro, *Slow Fibonacci walks*, J. Number Theory 210 (2020), 142–170, Question 8.5, https://mathweb.ucsd.edu/~ronspubs/20_01_fibonacci.pdf#page=29; arXiv:1903.08274. Spiro's attached 2021 lecture slide also lists slow Tribonacci walks as an open direction. The proof below settles the explicit 2021 question; it is not a full classification of slow walks or a sharp bound.

**Theorem.** p(1)=p(2)=∞ and for all positive integers n≥3,
1 ≤ p(n) ≤ (14,155,777)^2 = 200,386,022,473,729.
The constant is deliberately conservative. The proof establishes the sought uniform finiteness, rather than claiming the best constant. The mechanism is a uniform covering radius and transverse lower singular bound for an exact rank-two integer lattice coming from the inverse Tribonacci companion matrix.

## 1. Exact representation and one-step extension
Let
A = [[0,1,0],[0,0,1],[1,1,1]],
B = A^(-1) = [[−1,−1,1],[1,0,0],[0,1,0]].
Both are integer matrices and direct multiplication gives AB=BA=I. For x=(w1,w2,w3)^T>0, n is its (k+1)-st term precisely if
u_k x=n,  where u_k=e1^T A^k.
The definition uses w1 at index 1, so k≥0 is exactly index minus 1. For n≥3 there is a positive triple (1,1,n−2) reaching n at index 4. Every positive triple is componentwise at least (1,1,1); its terms are thus bounded below by the all-ones-initial walk, whose terms from position 4 onwards strictly increase unboundedly. Hence the maximum index exists, and its k is at least 3. All three u_k entries are then positive, so the count at that index is finite and nonzero. For n=1 or 2, index 4 is impossible (sum at least 3) and index 3 is attainable, with the first two coordinates arbitrary positive; thus infinitely many triples. This also handles the possibility of repeated values in the first three positions.

A positive solution x=(a,b,c) can be extended *one index earlier* if c>a+b: the triple Bx=(c−a−b,a,b) is then positive integral and A(Bx)=x. Accordingly e1^T A^(k+1) Bx=e1^T A^k x=n, producing index k+2, which contradicts maximality of k+1. No extension hypothesis is imposed on the original arbitrary slow walk; it will suffice to exhibit some other positive solution at the same index inside this strict cone.

For k≥0 the full integer fibre of u_k x=n is
{B^k (n,s,t)^T : s,t∈Z},
by unimodularity, with no missing congruence condition. Its difference lattice is precisely B^k({0}×Z²). The corresponding real affine fibre is given by the same parametrization with real s,t. This enables actual real-to-integer rounding on the exact fibre, not an approximation to n or to the recurrence.

## 2. Exact root bounds and lattice geometry
The characteristic polynomial of A is f(z)=z³−z²−z−1. The derivative has roots −1/3 and 1; f(−1/3)=−22/27 and f(1)=−2, so both extrema are negative. The polynomial has exactly one real root α, with 1<α<2, and two distinct nonreal conjugate roots β and β̄. By Vieta αββ̄=1, hence |β|=|β̄|=α^(−1/2).

For each root z, v(z)=(1,z,z²)^T is an eigenvector (using z³=z²+z+1), so the Vandermonde matrix V=[v(α),v(β),v(β̄)] is invertible and A=V diag(α,β,β̄)V^(-1). All norms below are the vector infinity norm over C³, and the induced matrix infinity norm (maximum absolute row sum). Since 1<α<2 and |β|<1, the three row sum bounds are respectively 3, <4 and <6, so ||V||∞≤6. The discriminant of f is −44, so |det V|=√44>6. Each entry of V is bounded in absolute value by 4, hence each cofactor by 2·4²=32. Every entry of V^(-1) thus has absolute value less than 32/6 and the row sums are <16. Consequently ||V^(-1)||∞≤16.

For all nonnegative k,
||B^k||∞ ≤ 6·16·α^(k/2) = 96 α^(k/2),
because the diagonal eigenvalues of B^k have moduli α^(−k), α^(k/2), α^(k/2).

The essential *lower* restriction is as follows: for z=(0,s,t)^T∈C³, put q=V^(-1)z and M=max(|q_β|,|q_β̄|). The first row of V is all ones, therefore q_α+q_β+q_β̄=0 and |q_α|≤2M; hence ||z||∞≤6||q||∞≤12M. On multiplying by B^k, its two stable-coordinate moduli both expand by α^(k/2) and so
||B^k z||∞ ≥ ||V^(-1) B^k z||∞/16 ≥ α^(k/2) M/16 ≥ α^(k/2)||z||∞/192.
This is a uniform transverse bound on the literal lattice basis plane z_1=0, not a lower bound for B^k on the whole 3-space (that would be false due to the contracting Perron line).

## 3. Positive row bounds
Every entry u_(k,j) is a nonnegative recurrence sequence obeying the Tribonacci sum recurrence by Cayley–Hamilton. At k=0,1,2 the rows are e1^T,e2^T,e3^T. Since α^k satisfies the same recurrence and initial upper bounds, 0≤u_(k,j)≤α^k for every k≥0. At k=3,4,5 the rows are (1,1,1), (1,2,2), (2,3,4), respectively. Every entry is at least 1, and α^k<2^k≤32 for these indices. Induction on the common recurrence from these three base cases now gives u_(k,j)≥α^k/32 for all k≥3. Thus
α^k/32 ≤ u_(k,j) ≤ α^k   (k≥3, j=1,2,3).
These bounds are exact algebraic inequalities, not numeric root approximations.

## 4. Rounding inside the extension cone bounds every maximal index
Let n≥3 and k+1 the maximal index. Assume for contradiction n>1152 α^(3k/2). Let H=u_(k,1)+u_(k,2)+4u_(k,3)>0, set r=n/H and x*=r(1,1,4)^T. Then u_k x*=n exactly; from H≤6α^k,
r ≥ n/(6α^k) > 192 α^(k/2).
Write A^k x*=(n,s*,t*)^T. Round s*,t* independently to nearest integers s,t, with any tie convention, and let x=B^k(n,s,t)^T. Thus x is integral and u_k x=n exactly. Its sup-norm error from x* is bounded by
||x−x*||∞ ≤ ||B^k||∞ · max(0,|s−s*|,|t−t*|) ≤ 48 α^(k/2).
Even the weaker bound E=96 α^(k/2) therefore holds. Our strict inequality r>2E implies all three x_i>0 (each x*_i≥r), and
x_3−x_1−x_2 ≥ 2r−3E > 0.
By §1, Bx is a positive integer triple reaching n at index k+2, contradiction. Therefore every maximal k obeys
n ≤ 1152 α^(3k/2).

## 5. Uniform count, not asymptotic
For any positive integer solution x at maximal index k+1, each coordinate is bounded by n/(min_j u_(k,j)) ≤ 32 n/α^k ≤ 36,864 α^(k/2). Fix any one such positive solution x0. All x and x0 have coordinates in (0,36,864 α^(k/2)], so
||x−x0||∞≤36,864 α^(k/2).
By the integer-fibre parametrization, z=A^k(x−x0)=(0,s,t)^T with (s,t) integer and distinct x producing distinct pairs. Applying the transverse lower estimate of §2 to x−x0=B^k z yields
||z||∞ ≤192·36,864 = 7,077,888.
The number of possible integer pairs (s,t) is thus at most (2·7,077,888+1)^2 = (14,155,777)^2. This is independent of n and k, hence the full quantified Question 3.3 is answered affirmatively. No assumption of a generic n, asymptotic density, or random model is used.

## 6. Exact replay and priority boundaries
A separate script implements the actual unimodular matrices and exact BigInt rational rounding without evaluating α or β. For each k=3..120 it computes the exact integer bound on the second and third columns of B^k, chooses n from six positive offsets above a sufficient exact threshold, takes exact nearest-integer coordinates in y-space, and checks both strict cone membership and the literal index extension equality. 708 exact constructive extensions pass. Dynamic programming on the positive-triple coefficient equations independently evaluates 99,998 n=3..100000, all with finite count. Source controls p(3)=1 and p(61)=9 (maximum index 7) pass. Largest observed count in this finite range is 11 at [5970,14508,14589,14738,15012], not a claim of universal optimum.
- Primary source explicit question 3.3 and original 2020 Question 8.5 read by indexed PDF text. Searches "slow tribonacci walks", "slow tribonacci solution Spiro", "tribonacci maximal index representations", and exact question number/author produced the 2020 primary paper and 2021 problem sheet/slides, not a later solution.
- Prior Jones–Kiss *Representation of integers as terms of a linear recurrence with maximal index* (1998), https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AAPASM_25_from21to37.pdf, and Englund–Bicknell-Johnson *Maximal Subscripts within Generalized Fibonacci Sequences*, FQ38(2) (2000), https://www.fq.math.ca/Scanned/38-2/englund.pdf, address two-term Fibonacci initial pairs, not the three-term ordered positive triples. Earlier two-term bounds are also explicitly acknowledged by Spiro. No claim to invent the matrix/characteristic-root techniques themselves.
- Actual protected repository-first search: native dev at 34655ff12aa7cec8b4b9e07338a618258841ff06 and source-theories dev at 2e4f894e13a215692197abfc29a6cbda2ebcddd5 were grepped for slow Tribonacci, Tribonacci walks, Spiro, and Problems2Solve. No matching proof was found. The actual dossier aliabadi-2026-slow-recurrence-question-6-2 and CriticalSet theorem address a distinct two-term competing-walk leading-constant question, not the three-term uniform count.
- No kernel/compiler claim. This is an unconditional analytic proof with exact integer replay. The explicit constant is not sharp; no WSS-prime existence/nonexistence statement is made.

## Independent review
An independent reviewer verified the exact public question and prior literature, the two norm estimates, exact positivity and extension, and integer-fibre counting at every index; the original 708 rounded extensions and 99,998 targets passed independently. Further independent replay tests 1,313,400 ordered triples (sum ≤200), reproduces p(61)=9 at position 7, performs 312 exact Fraction floor extensions and 1,950 exact inverse-lattice controls. A bounded literature and actual protected-library check found no prior equivalent solution. No assertion of worldwide absolute priority.
