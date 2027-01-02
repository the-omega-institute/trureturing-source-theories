# Robust triangle-free CPSD-to-CP sparsity and exact closure slice

Jan 2 RT, companion to quantitative extreme-DNN exclusion. No order-eight global closure claim and no separate public first-solve KPI. Works both real symmetric and complex Hermitian PSD factorizations of arbitrary size.

## 1. Result and prior

Let G=(V,E) be any finite simple triangle-free graph, |V|=n and maximum degree Δ. For an actual finite CPSD Gram Y_ab=Tr(A_a A_b) with PSD factors A_a, define M=max_a Y_aa, and let ε=max_{a≠b,{a,b} notin E} Y_ab (zero if that index set is empty). There exists a classical CP matrix Z (finite nonnegative factorization), with exactly the same diagonal as Y, all nonedges zero, and for each edge
  0≤Y_ij−Z_ij≤2 sqrt(Δ(Δ−1)) M^(3/4) ε^(1/4).
Here Δ(Δ−1) is zero if Δ=0 or1. In particular
  ||Y−Z||_F² ≤ 8 |E| Δ(Δ−1) M^(3/2) sqrt(ε)
                   + (n(n−1)−2|E|) ε².                (1)
Zero rows and isolated vertices are permitted; if M=0 both Gram matrices are zero. No assumption of positive factors, nonzero edge contacts or positive diagonal is needed.

Consequently, writing S_G for the closed linear pattern of symmetric matrices with off-diagonal nonedges zero,
  cl(CPSD_n)∩S_G = CPSD_n∩S_G = CP_n∩S_G.             (2)
The same approximation bound (1) also holds for every Y∈cl(CPSD_n), with Z∈CP_n: pass to a sequence, use bounded diagonal and entry bounds for the CP approximants and CP closedness. This is a uniform Hölder-type distance estimate for near-sparse CPSD Grams, not a claim that general CPSD8 is closed.

Classical comparison matrix theorem (Drew–Johnson–Loewy 1994, as cited Laurent–Piovesan SIAM J. Optim. 25 (2015), https://ir.cwi.nl/pub/24065/24065A.pdf Thm3.4) says a nonnegative symmetric triangle-free matrix is CP iff its comparison matrix is PSD. Their Lemma3.5 and Thm3.7 prove exact CPSD=CP on bipartite/cycle supports respectively. The more general CPSD-graph classification (arXiv:1604.07199) asks whether every DNN realization is CPSD, a different question from our slice statement. Burgdorf–Laurent–Piovesan ELA 32 (2017), https://ir.cwi.nl/pub/25654/EJLA6623.pdf Thm5.6 asserts bounded tracial ultraproduct representation of closure; applying orthogonal support-projection argument to such representation would give (2) qualitatively, as does the elementary finite support proof below for CPSD (when ε=0). We explicitly distinguish that possible implication from the robust new finite dimensional quantitative estimate. Bounded primary searches for triangle-free CPSD closure and explicit near-sparsity rates found only the above older results, no matching bound. Org PR search "triangle-free CPSD" empty. No claim of global historical first. Our proof uses only finite matrices with unnormalized trace, robust to unbounded dimensions, and avoids relying on the bounded-factor inference in BLP's ultraproduct argument.

## 2. Elementary discrimination lemma with no dimension or rank hypothesis

For an arbitrary finite collection of PSD matrices B_1,...,B_s, put
  T=Σ_l B_l², W=T^(-1/2)
where reciprocal square root is on the positive support and zero on its kernel. Define E_l=W B_l² W, the standard pretty-good measurement effects. Each is PSD and Σ E_l=W T W is the support projection, in particular 0≤E_l≤I. Define the (nonnegative) errors
  e_l=Tr(B_l²(I−E_l)).
They satisfy
  Σ_l e_l ≤ Σ_{l≠h} ||B_l B_h||_1.                   (3)
This version is valid even if T is singular or some B_l=0, and has the following short finite proof.

Let R=[B_1 ... B_s] denote the rectangular block row, so RR*=T. The matrix K=R* W R is PSD and K²=R*R, because W T W is the support projector of T, equal to the projection onto range R. Thus K=sqrt(R*R). Its blocks are K_lh=B_l W B_h. The diagonal block of K² is B_l², so
  Tr B_l² = Σ_h ||K_lh||_2².
Also Tr B_l²E_l = Tr(B_l W B_l)^2 = ||K_ll||_2². Therefore Σ e_l=Σ_{l≠h}||K_lh||_2². Set D=diag(B_1,...,B_s), a PSD block matrix. Its offdiagonal blocks are zero, hence
  Σ e_l ≤ ||K−D||_2² ≤ ||K²−D²||_1
       = ||R*R−diag(B_l²)||_1 ≤ Σ_{l≠h}||B_l B_h||_1.
The second inequality is the finite Powers–Størmer square-root estimate proved directly in the companion: for P,Q PSD, Δ=P−Q, J=sign Δ, cyclic trace gives Tr J(P²−Q²)=Tr|Δ|(P+Q)≥TrΔ², then trace duality. The last inequality follows by decomposing into single offdiagonal block embeddings, whose singular values are those of the original blocks (plus zeros). This proves (3). The same proof works over either field. It establishes exactly the discrimination estimate needed, without external PGM performance theorem.

For PSD B,C, the elementary Schatten contact bound
  ||BC||_1 ≤ (Tr B² · Tr C²)^(1/4) sqrt(Tr BC)       (4)
holds, including vanishing diagonal cases. To see it from trace duality and twice Hilbert–Schmidt Cauchy, for any *not necessarily Hermitian* contraction H,
  |Tr(H B C)| ≤ ||C^(1/2) H B^(1/2)||_2 ||B^(1/2) C^(1/2)||_2.
The first square norm =Tr(B H* C H) ≤||B||_2||C||_2 by the Hilbert–Schmidt Cauchy–Schwarz bound and contraction multiplication; the second =sqrt(Tr BC) as a norm. Taking a unitary/contraction realizing trace norm of BC proves (4). This is also the Schatten Hölder 4,2,4 estimate.

## 3. Independent neighbor sets and allocation

For each vertex i with neighbors N(i), apply the discrimination lemma to the tuple {A_j:j∈N(i)}. Denote the resulting effects by E_j^(i), and errors e_j^(i)=Tr(A_j²(I−E_j^(i))). Because G is triangle-free, any two distinct neighbors j,k of i are nonadjacent. Hence Y_jk≤ε, their norm squares are ≤M, and (3)–(4) give
  Σ_{j∈N(i)} e_j^(i) ≤ |N(i)|(|N(i)|−1) sqrt(M ε)
                     ≤ Δ(Δ−1) sqrt(M ε) =: η.
For zero neighbors no allocation is needed; for one neighbor the error bound is exactly zero.

For each oriented graph edge define nonnegative diagonal allocation
  d_ij=Tr(E_j^(i) A_i²).
Since Σ_j E_j^(i)≤I, Σ_{j∈N(i)} d_ij≤Y_ii.
Now take edge {i,j}, and put D=E_j^(i), F=E_i^(j). We claim
  Y_ij ≤ sqrt(d_ij d_ji)+sqrt(Y_ii e_j^(i))+sqrt(Y_jj e_i^(j)).       (5)
Indeed subtract Tr(D A_i F A_j) from Tr(A_i A_j); the difference splits into Tr((I−D)A_i A_j) + Tr(D A_i(I−F)A_j). Cyclic trace, Cauchy–Schwarz, and 0≤D,F≤I bound the first term in modulus by ||A_j(I−D)||_2 ||A_i||_2≤sqrt(e_j^(i) Y_ii), since (I−D)²≤I−D. The second is bounded by ||A_i(I−F)||_2 ||A_j D||_2≤sqrt(e_i^(j)Y_jj). Finally |Tr(D A_i F A_j)|≤||D A_i||_2||F A_j||_2≤sqrt(d_ij d_ji), because D²≤D and F²≤F. The trace on the inserted product need not itself be real or positive; absolute-value bounds account for this. Thus (5) holds for complex as well.

As e_j^(i),e_i^(j)≤η, the error in (5) is at most 2 sqrt(M η)=2 sqrt(Δ(Δ−1)) M^(3/4) ε^(1/4).

## 4. Classical CP reconstruction and exact closure

Keep Z_ii=Y_ii, put Z_ij=Z_ji=min{Y_ij,sqrt(d_ij d_ji)} on edges, and put all nonedges zero. For each undirected edge {i,j} take a matrix supported on coordinates i,j with 2×2 block
  [[d_ij, Z_ij],[Z_ij,d_ji]].
It is entrywise nonnegative and PSD by determinant, hence has an explicit nonnegative rank-one sum: if d_ij>0, take vector (sqrt(d_ij),Z_ij/sqrt(d_ij)) and leftover axis with coefficient sqrt(d_ji−Z_ij²/d_ij); if d_ij=0 then Z_ij=0 and only the second axis needed. Embed these vectors by zeros. Add residual diagonal axes with squared weights Y_ii−Σ_j d_ij≥0. This is an actual finite nonnegative Gram representation (at most 2|E|+n columns; duplicate axes could be merged, but no minimal-rank claim). It proves Z∈CP with same diagonal and support of G. By (5) edge difference is as stated; nonedge difference is at most ε. Counting ordered edge and nonedge entries gives (1).

For Y in CPSD with support in G, ε=0 and Z=Y; this recovers exact CP membership without even needing a separate finite support-projection argument. If X belongs to cl(CPSD)∩S_G, take Y^k finite Gram converging to X. Their M bounded, ε_k→0. Resulting Z^k∈CP∩S_G satisfy ||Z^k−Y^k||_F→0, hence Z^k→X. CP is closed (normalized nonnegative outer generators compact, conic Carathéodory, or standard), so X∈CP∩S_G. Reverse inclusion follows by diagonal PSD factors. More generally for Y in closure with nonzero ε, the Z^k are bounded (same diagonal and PSD); a convergent subsequence gives the same estimate by continuity of all constants, establishing the quantitative version on closure.

A further quantitative corollary: let X be any nonnegative triangle-free target whose comparison matrix C(X) (offdiagonal minus signs) has a negative eigenvalue −δ<0. Then X is positively separated from cl(CPSD). If ||Y−X||_F≤s, nonedge ε≤s, M≤max diag X+s, and construct Z∈CP∩S_G as above. Its comparison matrix is PSD, either by the exact 2×2 block allocation (negate each offdiagonal; own block remains PSD) or Drew–Johnson–Loewy. Since comparison sign changes preserve Frobenius norm, δ≤||C(X)−C(Z)||_op≤||X−Z||_F≤s+the right-hand-square-root in (1) with these bounds. Any positive rational s for which this upper bound is <δ excludes all finite Gram Y and gives positive quantitative closure separation. In rational X this can be certified from a rational vector with negative comparison quadratic and rational upper estimates; no factor search.

## 5. Exact replay
Companion jan02-triangle-free-cpsd-closure-robust-replay.py checks literal real/complex Hermitian rank-one PGM examples (2,3,4 states, exact block-square and trace error), actual triangle-free odd cycles with edge-supported diagonal blocks and noncommuting two-row contamination, exact diagonal allocations, each local PSD determinant and fourth-power edge error inequality. Analytic proof covers arbitrary finite G and all factor dimensions, not interpolation from cycle panels or numerical evidence. No public first-solve notification outside the established scope.
