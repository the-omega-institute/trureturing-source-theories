# Weighted acyclic ML parity-classifier joint prefix theorem

<a id="generic-v1"></a>

## Source and scope

The underlying two-site ML rule is the nonwapping line classifier of G. Hasslinger, U. Schachner and R. Hoffmann, arXiv:2612.39311v1, §§2.3–2.6 and 4.2–4.6 (https://arxiv.org/abs/2612.39311v1). Research #277 (https://github.com/the-omega-institute/trureturing-research/issues/277) supplies the uniform actual-change Pfaffian and fair mixture. Research #357 (https://github.com/the-omega-institute/trureturing-research/issues/357) supplies the unmarked nonuniform attempted-time prefix and exact Markov representation separation; its request #3313 explicitly covers the unmarked prefix. Research #480 (https://github.com/the-omega-institute/trureturing-research/issues/480) concerns expected work under biased fixed schedules. Its later rate-ratio and rate-class comments have already solved their stated questions and are not results of this extension.

This note proves a weighted jump-count law for arbitrary independent site biases and a **joint** finite-prefix law marked by work and initial positive-site parity. It extends (does not repeat) the above laws. The actual dev supplier D5/S0/Certificates/Combinatorics/NormalizedPfaffian.lean, blob c07447c986954d418eabc85b8166931f67f254ed, defines the commutative-ring normalized matching Pfaffian and canonical pair listing; request #2945 explicitly points to this supplier. No Lean compilation or claim of historical novelty is made here.

## 1. Definitions

Use sites 0,...,N, N≥1. At each attempted update independently choose i∈{1,...,N} with fixed probability p_i>0, Σ_i p_i≤1. The leftover probability 1−Σ_i p_i is an optional inert attempt; choosing i replaces bits (x_{i−1},x_i) by (x_{i−1} XOR x_i,0). Let A count all attempts through the first row with all positive sites zero and T count actual bit changes through that time. A=T=0 for an initially classified row. Positive-site bits are independent Bernoulli variables of probabilities θ_i∈[0,1], with no restriction on the initial bit at zero (its value is immaterial to T,A). Let P∈{0,1} be their initial parity. Thus the final bit at zero equals x_0 XOR P. Write S⊂{1,...,N} for occupied positive sites, J_i S for the active successor, q_S=Σ_{i∈S}p_i, and R(S)=Σ_{i∈S}i.

For i∈S, the active update clears i and toggles i−1 if positive; R decreases by 1 if i−1 is vacant or zero, and by 2i−1 if occupied. Thus T≤D=N(N+1)/2 and absorption occurs almost surely: every active holding time has a geometric waiting time with strictly positive success probability q_S and there can be at most D active moves. The first active site has distribution p_i/q_S, because summing the geometric sequence of inactive attempts gives p_i Σ_{r≥0}(1−q_S)^r=p_i/q_S. This also handles additional inert attempts. For actual changes alone replace p by any common positive multiple without changing the law.

Encode S as the even ordered set E(S): adjoin 0 exactly when |S| is odd. In the encoded state an active move i toggles i and i−1. Collision deletes the two coinciding points, including collision with the marker at zero; movement to an unoccupied zero inserts the marker. Site zero is never a source.

Use the ordinary matching-expansion Pfaffian of an even ordered index list: each pairing is oriented in increasing order and its sign is the sign of that flattened pair listing; ordering entire pairs does not change the sign. This agrees with the actual normalized supplier (and the usual skew-matrix convention). Empty Pfaffian equals one.

### Collision lemma

For a sorted list with adjacent repeated coordinates, assign their mutual upper entry one and assign equal entries from each of the coinciding coordinates to every outside coordinate, with the usual upper/lower sign. In the matching expansion, terms that pair the two repeated coordinates to each other contribute the Pfaffian of the remaining list: deleting adjacent paired coordinates has sign +1. Terms pairing them separately cancel in pairs by swapping their partners. One way to see the sign reversal exactly is to transpose the two adjacent indices in the pairing's flattened permutation; each partner remains on the same side of each repeated index because adjacency excludes an outside index between them. Their paired upper entries are unchanged, but the permutation sign changes. Swapping whole oriented pairs if needed preserves sign. The repeated-index Pfaffian is therefore the Pfaffian after deleting the two. The array's diagonal is not changed, and collision value one is used only in this extended repeated-list evaluation. Moving i to i−1 cannot cross any other index; the only possible order issue is precisely this collision. This lemma also applies to a collision at zero.

## 2. Weighted actual-change kernel

For 0≤a<b≤N define upper entries K_{0b}(z)=z^b and, for a>0,

    (p_a+p_b)K_{ab} = z(p_a K_{a−1,b}+p_b K_{a,b−1}).

When b=a+1 the second term uses collision value K_{aa}=1. The skew matrix itself has zero diagonal and lower entries minus upper entries. Increasing a+b defines the unique polynomial kernel. With p_0=0, the zero-boundary also obeys p_b K_{0b}=z p_b K_{0,b−1}, using K_{00}=1 only in the b=1 collision.

**Theorem.** F_S(z)=E_S[z^T]=Pf(K_{E(S)}).

Proof: multiply each matching product by q_S and distribute q_S over its pairs as p_a+p_b (p_0=0). Apply the pair equation in the corresponding factor. Regroup by the moved endpoint. Each matching for the resulting ordered list of indices has the same sign before the move since order is preserved, except that adjacent repeated endpoints can be evaluated by the collision lemma. Thus the right side is z Σ_{i∈S} p_i Pf(K_{E(J_iS)}). The empty value is one. These are exactly q_S F_S=z Σ_{i∈S}p_i F_{J_iS}, uniquely solved by strict rank descent. This proves the theorem, including all zero- or single-site boundary cases. The degree is at most R(S)≤D, by the literal work bound.

## 3. Product initial law and parity tag

Index the full upper triangle by consecutive integers 0,...,N, with an appended dummy N+1 exactly when needed for even size. Extend K with zero entries against the dummy. For positive i set u_i=1−θ_i and v_i=θ_i. Set u_0=1, v_0=y; dummy u=1, v=0. For i<j define

    M_{ij}(K)=u_i u_j+(-1)^{j−i−1} v_i v_j K_{ij},

and skew-complete M.

**Theorem.** E[z^T y^P]=Pf(M(K)).

Proof: expand each matching product in its two types of edges. The set U of endpoints of kernel edges has even cardinality 2r; its complement is paired with base entries u_i u_j. No term with the dummy in U survives. Factoring the two independent matchings produces shuffle sign (-1)^{Σ_{i∈U}i−r(2r−1)}, from moving the sorted U to the front; modulo two this is (-1)^{Σ_{i∈U}i−r}. The extra edge signs sum across kernel edges to the same exponent mod 2, since j−i−1 ≡ j+i−1. They cancel. The remaining base Pfaffian is ∏_{j∉U}u_j because the skew array with every upper entry one has Pfaffian one (induction by first-row expansion; alternating sum of 2k−1 signs equals one, including empty convention). Each even U without dummy is exactly E(S) for a unique positive set S. Its prefactor (∏_{i∈U}v_i)(∏_{j∉U}u_j) is the product Bernoulli mass of S times y if and only if |S| is odd. The expansion thus proves the claim. No division by θ_i or 1−θ_i was made, so all deterministic initial laws are included. Taking y=0 gives the even-parity part and y=1 gives their sum; the odd part is the difference. The convention y^0=1 applies at y=0 as a polynomial identity.

## 4. Attempt deadline and actual work jointly

For m≥0 let C_{S,m}(z)=E_S[z^T 1_{A≤m}], a cumulative prefix polynomial (not an expectation of truncated work). Extend the process after classification by inert attempts only. The empty state has C_{∅,m}=1 for every m, and nonempty S has C_{S,0}=0. Conditional on one attempted update,

    C_{S,m+1} = (1−q_S) C_{S,m} + z Σ_{i∈S} p_i C_{J_iS,m}.

Define H_S(t;z)=e^{−t} Σ_{m≥0} C_{S,m}(z)t^m/m!. In the formal power series ring with coefficients in R[z], H_∅=1, H_S(0)=0 for S nonempty, and differentiation gives

    H'_S = z Σ_{i∈S} p_i H_{J_iS} − q_S H_S.

The derivative equation and initial values determine every coefficient by recursion. Note that the inert-attempt mass appears in 1−q_S, and disappears after the e^{−t} transform. This uses a total attempt clock of rate one with optional inert marks; if starting from unnormalized rates a_i, one must normalize by their total plus the inert rate for a discrete attempt count.

Define G_{ab}(t;z) for 0≤a<b≤N by the initial conditions G_{ab}(0;z)=0 and

    G'_{ab}= z p_a G_{a−1,b}+z p_b G_{a,b−1}−(p_a+p_b)G_{ab}.

Set p_0=0, omit the first term at a=0, and use collision series G_{aa}=1 only in this recurrence. Again the skew diagonal is zero.

**Theorem.** H_S(t;z)=Pf(G_{E(S)}). Indeed differentiating the matching expansion gives the pair-ODE contribution for each paired endpoint exactly once. Regroup the positive terms by moved endpoint using the collision lemma and the negative terms by −q_S. The empty set is the empty Pfaffian one; a nonempty even marked set has at least one factor and all upper entries vanish at t=0. Thus initial conditions and differential equations agree, proving equality coefficient by coefficient.

The product-mixture proof of §3 applies unchanged in the formal power series ring. Consequently

    C_m(z,y):=E[z^T y^P 1_{A≤m}]
             =m! [t^m] e^t Pf(M(G)).

In particular C_0=∏_{i=1}^N(1−θ_i), with no parity mark because the already classified positive set is empty. The exact mass polynomial for A=m is C_m−C_{m−1}, with C_{−1}=0. Recover each joint probability of A=m,T=k,P=j by coefficient extraction or by taking y=0,1 and subtracting. All variables count observable attempts and actual changes, not rates of a hypothetical compressed chain.

This generalizes the unmarked prefix in #357 at z=1 and fair starts, and the weighted actual-change polynomial in §2 is the limit m→∞ coefficientwise. The finite deadline statement is explicitly polynomial in the numeric deadline M, not its binary encoding, and supplies no compact infinite rational generating function or all-attempt Markov realization. It does not challenge the cubic/exponential exact representation result in #357. Static independent attempt choices are essential; no adaptive-scheduler claim.

## 5. Exact polynomial computation

Assume rational inputs with integer weights cleared to positive integers w_i for the change-only kernel; let L be a bound on total input bit length. Evaluate at distinct integer z=0,...,D and y=0,1. At each z fill K in increasing a+b (O(N²)), form M (O(N²)), and compute its Pfaffian in O(N³) rational operations using skew Schur complement. To justify pivots: if a nonempty active skew block is identically zero, its Pfaffian is zero. If it has a nonzero upper entry move its endpoints to the front by a simultaneous row/column permutation, account for the permutation sign, then eliminate by the leading 2×2 nonsingular block. The identity Pf([[B,C],[-C^T,E]])=Pf(B)Pf(E+C^T B^{-1} C) follows from congruence by the block unipotent elimination matrix; Pf(P^T A P)=det(P)Pf(A) follows directly by alternating multilinearity of the normalized matching sum, or by expanding the top exterior power. This pivot procedure proves the stated cost even when deterministic biases produce zero leading pivots. Recover coefficients by Newton interpolation on the integer grid (O(D²)). Total O(N⁵) rational operations.

Bit lengths: let Q=∏_{1≤a<b≤N}(w_a+w_b), empty product one. Every K entry at integer z is a finite sum of paths of decreasing a+b, each with at most 2N divisors drawn from factors of Q; hence the denominator divides Q^{2N}. For z≤D, the nonnegative recursion implies |K_{ab}|≤max(1,D)^{a+b}; all coefficients and evaluations thus have polynomial bit length in N,L. Include the product of Bernoulli denominators to clear all M entries. For a rational matrix with a common polynomial-bit denominator, every principal Pfaffian has polynomial bit length by the matching expansion (at most (d−1)!! terms for d≤N+2). Each surviving skew entry after elimination equals a ratio of a bordered principal Pfaffian to the pivot Pfaffian (repeated Schur complement identity), and the pivot product is a principal Pfaffian up to sign. Reduced rational arithmetic keeps polynomial bit sizes. Grid interpolation uses factorial denominators and bounded differences; polynomial bit complexity follows.

For an integer deadline M₀ compute truncated G mod t^{M₀+1} at each z=0,...,D by the pair recurrence in coefficient order; only O(N² M₀) rational operations. Form the polynomial matrix M(G^{≤M₀}) (entry degree≤M₀). Its full Pfaffian as a polynomial in t has degree≤dM₀/2 for even matrix dimension d≤N+2, and its low coefficients through M₀ agree with the formal series Pfaffian because multiplication is compatible with truncation. Compute the full polynomial by scalar evaluations at t=0,...,dM₀/2 and scalar pivoting elimination, then interpolate in t. This avoids noninvertible pivots inside a truncated series ring. Form e^t truncated to M₀ and multiply, then evaluate m! coefficients and interpolate the z-polynomials through their degree bound D. All counts are polynomial in N,M₀ and input bit length.

For the bit bound let B be a common denominator for the normalized probabilities including the idle mass. If g_m=m![t^m]G_{ab}, then its derivative recursion gives denominator dividing B^m and |g_m|≤(D+2)^m for z=0,...,D: the sum of absolute scalar rates is at most D+1 (p_a+p_b≤1); collision derivatives equal one at m=0 and zero thereafter, so the slightly looser bound covers all. A common denominator for truncated entries is B^{M₀}M₀! times the product of all bias denominators. At t-grid points polynomial values have polynomial bit length: factors t^m, factorials and the previous derivative bound contribute at most polynomial in M₀,N,L. The preceding minor/Schur complement bounds and grid interpolation apply unchanged. The output itself contains polynomially many rational coefficients with polynomial-sized operands. This is an exact finite-prefix algorithm, not a logarithmic-deadline algorithm.

## 6. Independent exact replay and limitations

The separately written Python 3 standard-library script `weighted_ml_prefix_replay.py` builds full polynomial coefficient vectors using sparse ordinary (t,z)-coefficients and literal bit masks including bit zero. It tests deterministic and unequal biases, rational positive rates with and without inert mass, both parity-tag evaluations, all actual initial bit states in the tested sizes and finite attempt prefixes. It does not use pair paths in its direct state oracle.

Fixed seed 290235, N=1,...,5, random numeric deadlines 0,...,7:

- 328 mixed actual-change coefficient vectors equal exactly;
- 3,440 conditional actual-change coefficient vectors equal exactly;
- 1,524 mixed joint cumulative-prefix coefficient vectors equal exactly;
- 3,260 conditional joint-prefix coefficient vectors equal exactly.

The replay validates these finite instances, not the general theorem by enumeration. The proof above supplies the general result. The original Dreamer independently used BigInt rational evaluations (3,292 mixed actual-change evaluations, 13,280 fixed-state controls and 1,150 joint prefix coefficients). The root separately audited the weighted matching-mixture sign identity on 200 arbitrary signed integer matrices. No separate priority, Lean, or #2945/#3313 full completion claim.

## 追加锚（本行以下为增补区）
