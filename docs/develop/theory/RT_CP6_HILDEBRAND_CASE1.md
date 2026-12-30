# Full rational factorization for the native order-six exception Case 1

## Statement and supplier

Every rational completely positive matrix A of order six exposed by a positive diagonal scaling and permutation of Hildebrand's actual Case 1 exceptional extreme matrix has a nonnegative rational Gram factorization. No rank, strict-entry, or pure-minimal-ray premise on A is needed.

Here Case 1 refers precisely to Table 1 and §5 (p20 of the preprint) of Roland Hildebrand, *The extreme rays of the 6×6 copositive cone*, https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf, not a new self-defined support chart. Its normalized matrix is

```
 1   -1   -1   -1       1           1
-1    1    1    1      -1          c2
-1    1    1    1      c2          -1
-1    1    1    1     -c1          c12
 1   -1   c2  -c1      1          -c2
 1   c2   -1  c12     -c2          1
```

where c1=cosφ1, c2=cosφ2, c12=cos(φ1+φ2), φ1,φ2>0 and φ1+φ2<π; all three cosines lie strictly between −1 and 1. The minimal zero supports are exactly the five pairs 12,13,14,25,36 and the triple456. All assertions below survive a positive diagonal scaling because the zero support pattern is unchanged. Denote the normalized exposing matrix by S; the original is DSD with D=diag(d_i)>0. A is kept in its original rational coordinates.

## 1. Actual compatible zero supports, with no omitted mixtures

An arbitrary nonnegative Gram factor column of A is a zero of DSD by nonnegative summands of the exposing trace. On normalized coordinates y=Dx its support J has S_J PSD, since a strictly positive zero on those coordinates can be varied in every signed direction. Such zeros are nonnegative sums of the inclusion-minimal rays: the nonnegative kernel of this PSD block is a polyhedral cone, and a nonminimal-support vector cannot be extreme (perturb it by a smaller supported zero). This is also the standard minimal-zero decomposition in Hildebrand's 2014 *Minimal zeros of copositive matrices*.

The triple456 ray cannot combine with any of the pair rays e_i+e_j. To see this, for p on one of the five pairs the following actual coordinate k of S p is strictly positive:
* p12: k=6, (S p)_6=1+c2;
* p13: k=5, (S p)_5=1+c2;
* p14: k=5, (S p)_5=1−c1;
* p25: k=4, (S p)_4=1−c1;
* p36: k=4, (S p)_4=1+c12.

In each case k belongs to the positive triple support, so their copositive cross pairing is strictly positive (all other coordinates of S p nonnegative). A sum with both coefficients positive cannot be a zero.

For pair-only mixtures the pair edges form the actual tree on six vertices E={12,13,14,25,36}. Any two disjoint edges in this set are incompatible. Indeed a unit-diagonal PSD block represents its rows as unit vectors and each pair entry −1 forces antipodality. The five disjoint edge pairs exhaust the possibilities; the literal ±1 cross entries force the contradictions below:
* 12 and 36: S13=−1 forces S26=−1, whereas S26=c2.
* 13 and 25: S12=−1 forces S35=−1, whereas S35=c2.
* 14 and 25: S12=−1 forces S45=−1, whereas S45=−c1.
* 14 and 36: S13=−1 forces S46=−1, whereas S46=c12.
* 25 and 36: S23=1 forces S56=1, whereas S56=−c2.

This uses the actual entries, not any false general assertion that disjoint minimal pairs must be incompatible. Thus all edges appearing in a pair-only zero have a common vertex: a pairwise intersecting edge family in a tree is a star (a counterexample would be a triangle). Conversely the relevant stars have PSD sign-Gram blocks in S, as seen directly from their ±1 entries; the converse is not needed for necessity but confirms the coefficient support graph below. Every pair-only zero uses at most one vertex of {4,5,6}, since each of 4,5,6 has a distinct incident edge (14,25,36), pairwise disjoint.

## 2. Extract the entire triple contribution rationally

All columns on the triple are scalar multiples of its strictly positive minimal ray (one-dimensional kernel, from consecutive angle Gram). The contributions to A45,A46,A56 come exclusively from these columns, by §1. If none is active all three products vanish and nothing is removed. Otherwise all three are positive; the total rank-one Gram contribution is

B=α ggᵀ, α=A45 A46/A56, g4=1, g5=A56/A46, g6=A56/A45, g_i=0 for i=1,2,3.

All quantities rational and positive where required. This reconstructs the entire original grouped contribution, including the diagonal entries, not an arbitrary subtraction. The remaining R=A−B is rational CP and every original residual column is pair-only. If R=0 we are done.

## 3. Rational bipartite scaling without changing the original Gram law

Let σ_i∈{−1,+1} be a bipartition sign of the tree E. For every pair ray of the original exposing matrix, the signed vector ℓ=(σ_i d_i) annihilates it. Thus ℓ annihilates all actual pair-only factor columns and lies in ker R. Its signs are all strict. Since R is rational, its real kernel has a rational basis, and rational points are dense there. Choose a rational vector ℓ' in ker R with the same signs. Put d'_i=σ_i ℓ'_i>0 rational and D'=diag(d'_i).

Every actual factor x of R is in range R, so ℓ'ᵀx=0. Its support is a star from §1. In normalized coordinates y=D'x the center has one sign and all leaf vertices the opposite, hence signed balance implies that the center coordinate equals the sum of leaf coordinates. Therefore y can be written as a nonnegative sum of the integer edge generators p_e=e_i+e_j of exactly those star edges (coefficients are the leaf coordinates; for a singleton edge choose either endpoint). No assumption that D' agrees with the irrational original D, or preserves each original individual ray, is necessary; the actual column support and new kernel balance suffice.

## 4. A rational lower-order edge Gram problem

Let P be the 6×5 integer matrix of the five p_e. It is injective: in any column relation, a leaf vertex has only one incident edge and kills that coefficient, then remove it and induct on the tree. Choose any rational left inverse L of P. The normalized residual R'=D' R D'=P T Pᵀ with T=Σ a aᵀ, where a are the actual nonnegative star coefficient vectors. Thus T=L R' Lᵀ is rational, PSD and entrywise nonnegative. It has no offdiagonal entries except between edges sharing a tree vertex. In the order (12,13,14,25,36) that coefficient graph is a K3 on the first three and leaves 25 at 12, 36 at 13.

For a nonnegative rational PSD matrix with a leaf index i whose only possible offdiagonal entry is to j, if T_ii=0 then its row vanishes by PSD and can be removed. If T_ii>0, subtract the rational weighted nonnegative rank-one term T_ii (e_i+(T_ij/T_ii)e_j)(e_i+(T_ij/T_ii)e_j)ᵀ. The residual zeroes row i and leaves the Schur complement PSD; the only altered other entry is the j diagonal, which remains nonnegative because PSD. Every offdiagonal remains unchanged and nonnegative. This works even for T_ij=0 and singular matrices. Eliminate the two leaves and the remaining rational DNN core has order at most three. The classical DNN=CP for n≤4 and rational factor theorem for order≤4 (Shaked-Monderer–Dür–Berman 2018; also Berman–Shaked-Monderer, *Completely Positive Matrices over Sets*, 2025 Theorem2.7(b), https://cot.mathres.org/issues/COT202523.pdf) give a rational Gram factor for that core. Reinsert the leaf rank-one terms, replacing each rational weight by four rational squares. Map every column through the rational nonnegative map (D')^{-1}P; it gives the actual original R. Add the extracted rational triple term, also using four squares.

This proves the theorem for every genuine Case 1 diagonal/permutation, including arbitrary missing rays and singular/zero-entry A.

## Scope

Eriksson Dec28 2026 v2 §7 item2 asks the unresolved order-six rational CP question. Case 1 is one of the 19 native six-dimensional exceptional support families; this is a complete answer on its exposed face but not a separate solution to the entire public problem. It uses the actual primary extreme classification, and the already-known order≤4 rationality, not a new conjecture or a numerical certificate.
