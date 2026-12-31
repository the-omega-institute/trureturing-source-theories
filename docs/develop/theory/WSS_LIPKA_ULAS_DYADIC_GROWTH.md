# Lipka–Ulas Question 5.7: exact growth via dyadic matrix blocks

## Original public question and priority
Eryk Lipka and Maciej Ulas, *A Fibonacci type sequence with Prouhet–Thue–Morse coefficients*, arXiv:2109.15243v1 (30 September 2021), Question 5.7, printed pp. 28–29, https://arxiv.org/pdf/2109.15243, asks the true order of magnitude of |h_n| and explicitly whether lim |h_n|^(1/n) exists. Their numerical prediction is approximately 1.152. They define t_n=(-1)^{s_2(n)}, h_0=0, h_1=1, h_n=t_n h_(n−1)+h_(n−2) for n≥2. The following theorem is an affirmative answer, including an exact rapidly convergent expression, rigorous rational bracket and O(log n) logarithmic error.

Repository-first priority screening: organization-wide issue/PR searches for exact arXiv ID 2109.15243 and both author names returned an unrelated Miska–Ulas Hankel issue, not this theorem. Public exact title/author/Question 5.7/growth limit and 1.152302 search returned the original paper and indexed copies. In particular Yufeng Liu's subsequent Hexagon 2612.01887, version 4 (https://hexagonmath.org/2612.01887v3, latest page advertises version 4), resolves neighboring Conjectures 5.2, 5.5, 5.6 with Lean, but does not resolve Q5.7. Search includes prior author results, arXiv, aiXiv/Hexagon indices. No matching solution identified; priority remains bounded, not absolute. Credit the original Lemma 2.1 odd-index identity; we also derive it directly. An independent review additionally identified the general uniform-cocycle background of Damanik–Lenz (arXiv:math/0403190), without a matching explicit aligned-block quantitative solution to this sequence; our direct proof below does not require those general results.

## Theorem and proof
Define H_n=−h_(2n) for n≥0. The relations t_(2n)=t_n and t_(2n+1)=−t_n give, for n≥1,
 h_(2n+1)=−t_n h_(2n−2).
Indeed substitution into the defining recurrence cancels its h_(2n−1) term. Therefore for n≥2,
 H_n=H_(n−1)−t_n t_(n−1) H_(n−2).
The binary carry from n−1 to n changes digit sum by 1−v_2(n), so t_n t_(n−1)=−(−1)^{v_2(n)}. Hence H_n=H_(n−1)+(−1)^{v_2(n)}H_(n−2). Also H_0=0, H_1=1, H_2=1.

For k≥1 let (x_k,y_k)=(H_(2k),H_(2k−1)), and define the artificial seed (x_0,y_0)=(0,1). For each k≥1 put a(k)=1+(−1)^{1+v_2(k)}∈{0,2} and B(a)=[[a,1],[1,1]]. Directly for k=1 and by the H recurrence for k≥2,
 (x_k,y_k)^T=B(a(k))(x_(k−1),y_(k−1))^T.
In fact H_(2k−1)=H_(2k−2)+H_(2k−3) because 2k−1 is odd. All entries are nonnegative, y_k>0, x_k>0 for k≥1. The ratio r_k=x_k/y_k satisfies r_0=0 and r_k=(a(k)r_(k−1)+1)/(r_(k−1)+1); hence 0≤r_k≤2 for all k, and 1/3≤r_k≤2 for k≥1. Moreover 1≤y_k/y_(k−1)=1+r_(k−1)≤3.

### Exact aligned-block identity
For m≥0 set P=2^m and M_m=B(0) B(a(P−1)) ... B(a(1)), where P=1 means just B(0). Write bottom row (c_m,d_m). For any aligned block of indices iP+1,...,(i+1)P, i≥0, interior valuations v_2(iP+j)=v_2(j) for 1≤j<P; the last symbol may change but bottom row of its B matrix is always (1,1). Thus the actual block product has exactly bottom row (c_m,d_m), regardless of i. In particular
 y_((i+1)P)/y_(iP)=c_m r_(iP)+d_m.
Since all matrices are nonnegative and the bottom row of B(0) is positive, c_m,d_m>0. For P≥2 the first factor applied B(a(1))=B(0) has column one entrywise ≤ column two; every subsequent left multiplication by a nonnegative matrix preserves this ordering. The P=1 case is immediate. Hence 0<c_m≤d_m, and for every aligned block:
 d_m≤y_((i+1)P)/y_(iP)≤2c_m+d_m≤3d_m.

### Limit, exact expression, quantitative growth
For fixed m write K=qP+s, 0≤s<P, and bound the last s multipliers between 1 and3. Consequently both liminf and limsup of log(y_K)/K lie in
 [log(d_m)/P, log(2c_m+d_m)/P].
They are finite (all individual multipliers lie in [1,3]); this interval's width is at most log(3)/P. Sending m→∞ proves existence of λ=lim log(y_K)/K, with exact enclosure in every such interval. In particular λ=lim_m log(d_m)/2^m.

There is a useful stronger estimate. Partition [1,K] into aligned dyadic blocks using the binary expansion of K, taking sizes in decreasing order. Each starting offset is a multiple of its block size because it is a sum of larger powers of two. There are at most 1+floor(log_2 K) blocks. Since λP and each block's log-multiplier both belong to the interval [log d_m,log(2c_m+d_m)], their discrepancy is at most log 3. Summing and using y_0=1 proves
 |log y_K−λ K|≤(1+floor(log_2 K))log 3    (K≥1).

By the odd-index identity and positivity,
 |h_(4k−2)|=|h_(4k+1)|=y_k,
 |h_(4k)|=|h_(4k+3)|=x_k    (k≥1).
The ratio x_k/y_k lies in [1/3,2], so all four residue classes obey log |h_n|=(λ/4)n+O(log n). Thus the answer to Q5.7 is affirmative:
 g = lim_n |h_n|^(1/n) = exp(λ/4)
   = lim_m d_m^(1/(4·2^m)),
 d_m^(1/(4·2^m)) ≤ g ≤ (2c_m+d_m)^(1/(4·2^m)).
This is an exact positive structural expression with logarithmic enclosure width ≤log3/(4·2^m). It also gives |h_n|=g^n exp(O(log n)). It is not a claim of constant-factor asymptotics or an algebraic closed form.

At m=14, P=16384, integer replay establishes
 115229^(4P) < d_m·100000^(4P),
 (2c_m+d_m)·100000^(4P) < 115232^(4P).
Hence exactly 115229/100000 < g < 115232/100000. This proves the authors' predicted three-decimal approximation rather than relying on finite numerical data. The inequalities are finite integer certificates; the limit proof is analytic and independent of the replay. No WSS prime-existence or density claim.
