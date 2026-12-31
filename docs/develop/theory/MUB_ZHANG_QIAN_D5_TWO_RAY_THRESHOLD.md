# Zhang–Qian §XI(2): a global dimension-five upper bound below S_star

## Source and exact scope
Teng Zhang and Lilong Qian, *The complementary quantum correlations conjecture: Counterexamples and sufficient conditions*, arXiv:2608.14806v4 (Dec 5, 2026), https://arxiv.org/html/2608.14806v4. Section XI, Open Problem 2 asks whether S<=S_star for every orthonormal pair in C^5; Eq. (21) defines S_star = 4−(8/log 2)((3/2)log(4/3)−h(1/sqrt2)). The previous arXiv v2 §11(3) likewise explicitly asks for any such upper bound. Theorem B.2 attains (14+2sqrt5)/5 and does not establish global maximum. This is the actual sufficient-bound open question, distinct from finding its exact sharp constant and from general CQC (already false at 2x5).

We prove the strictly stronger bound S<=153/40=3.825 < S_star, for any pair of mutually unbiased orthonormal bases Q,R in C^5 and any orthonormal u,v. In particular their original equal-prior orthogonal two-ray qubit–ququint family always satisfies CQC with a positive uniform gap, by Theorem VII.3. No general 2x5 CQC claim and no exact Smax claim.

Prior screen: organization PR search with "CQC qubit qutrit Qian", no hits; general ECQC pure counterexample #12975 unrelated. Dedicated web searches for "ququint" "triangular discrimination", "two-ray" "3.826" and arXiv:2608.14806 with "two-ray" "5" "upper bound" returned original text and literature indexes, not an answer. Evidence Press Nov 4 candidate (https://www.evidencepress.org/releases/qutrit-complementary-discrimination/) solves the sharp qutrit question and every-pair general counterexamples from dimension four; it explicitly leaves sharp dimension-five constant and makes no claim solving this source sufficient-bound question on its results page. Its PDF was not accessible by web tool. Search is bounded, not global priority assurance.

The order-five complex Hadamard uniqueness theorem of Haagerup allows us to reduce arbitrary MUB pair to computational basis and Fourier; this well-known theorem is stated as Theorem 2.1 with Haagerup attribution in https://ericmoorhouse.org/pub/mub5.pdf and in Szollosi's dissertation https://www.etd.ceu.edu/2012/szollosi_ferenc.pdf . Column and row phases, permutations, and common unitary changes preserve the score and allowed pairs. We invoke the classical theorem, not claim a new classification.

## 1. TV threshold and exact subspace classification
For each basis let p_j=|<e_j,u>|², q_j=|<e_j,v>|². Let Delta(p,q)=sum_j (p_j-q_j)²/(p_j+q_j), with zero if denominator zero, and S=Delta_Q+Delta_R. TV(p,q)=1/2 sum|p_j-q_j|=max_A(p(A)-q(A)). Choose maximizing subsets A in Q and B in R. Write their orthogonal projections P_A,P_B and H=P_A+P_B. Put T=TV_Q+TV_R=<u,Hu>-<v,Hv>, E=2−T. We have S<=2T. If T<=153/80, the claimed bound follows. For the rest assume T>153/80, equivalently E<7/80.

We classify H using its exact eigenvalues. For two projections of ranks r,s with no common range, the principal angles give nontrivial eigenvalues 1±singular values of the cross matrix between their orthonormal spanning sets. Additional eigenvalues are 1 on unmatched dimensions and 0 on the orthogonal complement of both ranges. This follows by pairing singular vectors a,b with positive overlap t<1: H(a±b)=(1±t)(a±b). Zero singular values give orthogonal vectors of eigenvalue 1. When r+s<=5 and Fourier cross norm<1, there is no common range. If r+s<5, spectral diameter is 1+t_max; if r+s=5 and t_max>0, diameter is 2t_max.

If either subset empty or full its TV is zero and T<=1. Otherwise complement both subsets and exchange u,v when necessary; T and S are unchanged, and r+s<=5. Interchanging bases is also harmless. For r+s<=4, if rank 1 on a side then t_max² equals the other rank divided by 5, at most 3/5. For rank 2+2, a normalized Fourier 2x2 block has Gram diagonal 2/5 and off-diagonal magnitude 2|cos(pi k/5)|/5 for k=1,2,3,4 (distinct rows/columns imply k nonzero modulo5). Thus t_max² <= (5+sqrt5)/10 < 0.724, so diameter <1.851 and cannot yield high T. For r+s=5, rank 1+4 gives diameter 2sqrt(4/5)<1.79. Only rank 2+3 remains; write |A|=2, |B|=3 after exchanging Q,R if needed.

Let K=F[A,B^c] be the complementary 2x2 Fourier block. P_A P_B P_A restricted to range A equals I−KK*, where KK* has eigenvalues (2±2|cos(pi k/5)|)/5. They are strictly between zero and one. If |cos(pi k/5)|=cos(2pi/5), then maximum eigenvalue of I−KK*=(5+sqrt5)/10<0.724 and diameter <1.702. In the only remaining high-T case, |cos|=cos(pi/5), the two eigenvalues of I−KK* are
s²=(7+sqrt5)/10 and s_2²=(5−sqrt5)/10.
Consequently H has simple largest 1+s, simple smallest 1−s, and other eigenvalues 1+s_2,1,1−s_2. The gaps from the extreme eigenvalues to the next ones are both s−s_2. Complement projections onto A^c,B^c also have norm overlap s (replace H by 2I−H, then derived principal-angle spectrum). Exact rational bounds below imply 961/1000<s<9611/10000, s_2<526/1000 and s−s_2>435/1000.

## 2. Extreme eigenvector flatness on the two small groups and stability
The left and right singular vectors for K's smaller singular value have equal absolute coordinate magnitudes 1/sqrt2, since KK* and K*K each have equal diagonal entries and nonzero off-diagonal entries. Let a unit vector in range A be the corresponding left singular vector, b=P_B a/s, and c=P_(B^c) a/sqrt(1−s²). Then a,b unit with <a,b>=s, c unit and equals the right singular direction of K (up to phase, when embedded in basis B^c). The extremal normalized eigenvectors are u_+=(a+b)/sqrt(2(1+s)) and v_-=(a−b)/sqrt(2(1−s)). Therefore P_A u_+=sqrt((1+s)/2) a and P_(B^c) v_-=sqrt((1+s)/2)c. Every coordinate of u_+ in the two-element set A, and of v_- in two-element set B^c, has amplitude sqrt((1+s)/4)>7/10.

Set E_u=2−<u,Hu>, E_v=<v,Hv>; E_u+E_v=E. Since H has extrema 1±s, both E_u,E_v>=1−s. Thus E>=2(1−s)>389/5000=0.0778. The combined Rayleigh defect from extrema is E−2(1−s)<7/80−389/5000. Each individual defect is nonnegative and at most this bound. By the gap >435/1000 and spectral decomposition,
1−|<u,u_+>|², 1−|<v,v_->|² < (7/80−389/5000)/(435/1000) <23/1000.
For example select a phase so the overlap is positive. Since sqrt(977/1000)>988/1000, the squared Euclidean distance to the phase-adjusted extremal vector is less than 24/1000, hence distance <155/1000. The same holds for v. Consequently
p_i>1/4 for i in A (Q basis), and q_j>1/4 for j in B^c (R basis),
because corresponding amplitudes exceed 7/10−155/1000>1/2.

Every favorable-subspace error of either vector is bounded by its sum E_u or E_v. Each sum is less than E−(1−s)<7/80−(1−9611/10000)<1/20. Accordingly q(A)<1/20 and p(B^c)<1/20, so their individual coordinate probabilities are also <1/20.

## 3. A two-angle lower bound on the small-group errors
For a unit state z and two orthogonal projections P,Q, let x=1−||Pz||², y=1−||Qz||². If projection overlap norm ||PQ||=s, then
sqrt((1−x)(1−y))−sqrt(xy) <= s.
Indeed normalize Pz and Qz if nonzero; their overlaps with z are sqrt(1−x), sqrt(1−y). Decomposing each along z and its orthogonal complement and applying Cauchy gives the displayed lower bound on their absolute inner product, while the projection-overlap norm is an upper bound. If either projection zero, the displayed statement is trivial. Squaring the equivalent nonnegative inequality sqrt((1−x)(1−y))<=s+sqrt(xy) gives 1−s²−(x+y)<=2s sqrt(xy).

Apply this to u with favorable projections P_B,P_A and to v with favorable P_(A^c),P_(B^c). In both cases the overlap norm is s, by Section 1. Let x_1=q(A), y_1=q(B), x_2=p(B^c), y_2=p(A^c), and X=x_1+x_2. All probabilities in their respective bases. Then x_1+y_1+x_2+y_2=E. Summing the two angle inequalities and Cauchy on the square roots gives
2(1−s²)−E <= 2s (sqrt(x_1 y_1)+sqrt(x_2 y_2)) <= 2s sqrt(X(E−X)).
The left is positive: using sqrt5<2237/1000 and E<7/80 gives it >651/10000. Hence X(E−X)>[(651/10000)/(2*9611/10000)]². This exceeds (2/125)(7/80−2/125) exactly by integer cross multiplication. If X<=2/125, then X(E−X)<=X(7/80−X)<=(2/125)(7/80−2/125) since the latter quadratic increases on [0,2/125]. Contradiction. Thus X>2/125.

## 4. Triangular-discrimination deficit and entropy threshold
Pointwise
|p−q| − (p−q)²/(p+q) = 2 min(p,q) |p−q|/(p+q),
with both sides zero when p+q=0. In the two-element Q group A, p_i>1/4 and q_i<1/20. Thus min=q_i and |p_i−q_i|/(p_i+q_i)>2/3. In the two-element R group B^c, q_j>1/4 and p_j<1/20, hence min=p_j and same ratio bound. Summing these entries in both bases and retaining nonnegative contributions elsewhere, 2T−S >= (4/3)X (strict if X>0, which it is).
Therefore 4−S = 2E+(2T−S) > 2*(389/5000)+(4/3)*(2/125) > 7/40. This proves S<153/40 in the high-T region. Combined with low-T trivial bound, S<=153/40 globally.

For completeness the exact source S_star satisfies S_star>153/40. With g(t)=sum_{k>=1} t^k/[2k(2k−1)], h(1/sqrt2)=log2−g(1/2), this comparison is equivalent to
(3/2)log(4/3)+g(1/2) < (327/320)log2.
Use 20 positive terms of log(z)=2 sum_{j>=0} w^{2j+1}/(2j+1), w=(z−1)/(z+1), and upper remainder 2 w^{41}/[41(1−w²)] for z=4/3,2. Use first 20 terms of g(1/2) and upper remainder 2^(-20)/(42*41). Exact rational comparisons certify the displayed strict inequality, as in companion replay.

## Verification and scope
Exact companion script /agent_notes/dec31-zhang-qian-d5-S-threshold-replay.js validates all rational constants and entropy comparator without floating arithmetic. This is full analytic proof of the primary sufficient-bound question, conditional only on the established exact order-five Hadamard classification and standard spectral facts; not numerical optimizer inference. The source's separate proposed sharp value (14+2sqrt5)/5 remains open. Neither general 2x5 CQC nor 2x3 CQC is changed.
