# No rank-two nonbinary fourfold unbiased measurements at any outcome number

## Theorem and physical scope

For every integer n>2, there is no algebraic 4-fold unbiased measurement family of four complete n-outcome projective measurements of positive common complex rank two (on C^{2n}). By heredity this excludes every k-UM with k≥4 in the same rank; the established spectral/algebraic equivalence transfers the statement to spectral k-UM. This resolves the entire rank-two nonbinary branch, not unrestricted arbitrary higher rank. The binary n=2 case exists: four trace-zero pairwise anticommuting Hermitian Pauli involutions on C⁴, e.g. σ_x⊗I, σ_z⊗I, σ_y⊗σ_x, σ_y⊗σ_z, give rank-two binary PVMs P=(I±Γ)/2; the fully symmetrized product of three distinct settings is 3!/2³ times I plus a real linear combination of other-setting involutions, whose compression to the anchor outcome is zero by anticommutation. This verifies the algebraic 4-UM and is the classical Clifford construction, not new. Designolle–Farkas already exclude n=3 at all ranks; Rupawalla's Nov 6 2026 arbitrary-rank n=4 theorem is prior, and the present proof does not count that parameter as a separate contribution. Designolle–Farkas arXiv:2609.20728v1 §VI asks unrestricted higher-order existence; this is a full rank-specific solution in that direction, not a claim to solve all arbitrary-rank existence.

Dependencies: actual rank-two common quaternionic modal chart and projected fourth-cycle tensor identity in protected source #2165; all group no-shared-axis, uniform cell partitions and nonzero product norm in the squarefree rank-two source; the independently written general equal-kernel no-go dossier (its signed Davenport derivation and all zero-coordinate/equality branches). The prior results at squarefree, prime-square, n8, n9, n12 are subsumed, not counted multiple times. Below are new exact weighted trace, strict geometry and global summation arguments. No numerical result is used.

## 1. Actual chart and product norm identity for arbitrary n

It suffices to treat n≥5 (the n=3,4 all-rank prior exclusions are as above). In the actual modal chart an anchored quartet provides real n×(n−1) orthonormal centered contrast bases U,V,W, proper orthonormal quaternionic axis triads (a_i,b_i,d_i=−c_i), and a partition of mode indices into groups with the same three corresponding unoriented axis lines. There are at least two groups, because the actual one-group flatness contradiction excludes n>2. The previous single-edge theorem says distinct groups share no corresponding axis line. Within each group G of m_G modes, axes may be sign-aligned and joint orthogonal rotation inside G leaves physical transitions unchanged. In each real chart the group space S_G plus constants is exactly the functions constant on a uniform partition with h_G=m_G+1 cells, and partitions of distinct groups are pairwise independent.

For any two modal indices p,q in distinct groups and any chart, the pointwise product of the corresponding columns is centered (orthogonality), and is orthogonal to both group spaces: for f_p,z in the same group their pointwise product lies in constants+that group, orthogonal to f_q. Thus the product tensor has no coefficients in either of the two groups. Its squared norm is exactly 1/n, by uniform independent partitions (each individual squared contrast has average 1/n, and pair independence gives the product average 1/n²). Parseval gives

 Σ_r U_{pqr}²=Σ_r V_{pqr}²=Σ_r W_{pqr}²=1/n.          (1)

For each r, the six projected fourth-cycle equations share the same three real scalar coefficients, by symmetric tensors:
 (a_q·b_r) U_{pqr}+(a_p·d_r) V_{pqr}−(b_p·d_q) W_{pqr}=0
and all six permutations of (p,q,r).
We write u=U_{pqr}, v=V_{pqr}, z=−W_{pqr} (temporary scalar coefficient z, not a quaternion coordinate). Then these are the all-plus-convention weighted equations u(a_q·b_r)+v(a_p·d_r)+z(b_p·d_q)=0. At nonzero coefficient vectors, r belongs to a distinct third group. A vector with exactly one nonzero coordinate is impossible: then the whole corresponding coefficient column vanishes, forcing one color's three axis lines equal, since each of its vectors would be perpendicular to all three axes of another color, which span at least two dimensions. Thus only three nonzero or exactly two nonzero coordinates need consideration.

Signs of weights may be normalized to positive when needed by proper diagonal sign flips at the third frame r only: if the desired three kernel signs are ε_u,ε_v,ε_z, use that group's axis signs (ε_u ε_v, ε_u ε_z, ε_v ε_z) for (a,b,d) respectively. When that group is at position r in a permutation the three term signs are (ε_u ε_z, ε_v ε_z, 1); at q they are (ε_u ε_v,1,ε_v ε_z); at p they are (1, ε_u ε_v, ε_u ε_z). These are the desired kernel sign triple times the common signs ε_z, ε_v, ε_u respectively. The product of the three axis sign factors is +1, so the frame remains proper. Fixed pair p,q remains unchanged. The inequality below depends only on u²,v²,z². For the exact scalar-zero summation we will retain the actual signed coefficients instead of normalizing.

## 2. Weighted midpoint equations and polynomial trace form

Fix two proper frames F_p,F_q representing the distinct mode groups and their relative quaternion Q. Suppose all four quaternion coordinates are nonzero. Choose scalar w>0 by global quaternion sign, vector norm √(1−w²), axis n_vec=(a,b,c) unit with abc≠0, 0<w<1. Denote s=w², t=1−s, P=abc, P2=a²b²+a²c²+b²c², P3=P², and T=s+tP2, A=sP2+tP3, B_i=s n_i²+t n_j²n_k² for cyclic (i,j,k). Thus T=Σ B_i. Use the same geodesic midpoint frame as general equal-kernel proof: F_p=Rot(n_vec,−θ/2), F_q=Rot(n_vec,+θ/2), R=F_r, w=cos(θ/2), S0=wI+(1−w)n_vec n_vecᵀ. Let L=diag(ℓ_i) for u,v,z>0, with ℓ1ℓ2=u, ℓ1ℓ3=v, ℓ2ℓ3=z; all ℓ positive. Put D=ℓ1ℓ2ℓ3 and p_i=(z²,v²,u²)_i (opposite pair weight squared). Then ρ_i=ℓ_jℓ_k/ℓ_i=p_i/D, Dℓ_i=√(p_jp_k), and D²=√(p1p2p3).

Taking sums and differences of the same six literal weighted equations gives, for each cyclic (i,j,k),
  (S0 e_i)ᵀ R L(e_j+e_k)=−2t ρ_i n_j n_k,
  (n_vec×e_i)ᵀ R L(e_j−e_k)=2w ρ_i n_i.
For example i=1, before dividing by ℓ1 the two coefficients of R e2 and R e3 are u and v; the constant term has weight z. For i=2 they are z,u and constant v; for i=3 they are v,z and constant u. This is an exact scaling of the midpoint equations, with no separate quaternion gauge for each physical row.

Define S=2w diag(1/n_vec)−1·(w/n_vec+(1−w)n_vec)ᵀ, S'=P S as in the general equal-kernel proof. Apply the six linear-combination identities fixing the symmetric part to R L, with the new right sides multiplied by ρ_i. Put K=Σ p_i B_i. The symmetric part C=(S' R L+(S' R L)ᵀ)/2 is
  C_ii=(K−2p_i B_i)/D,
  C_ij=p_k J_k/D, J_k=t n_i²n_j²−s n_k².
Therefore tr(S' R L)=K/D, or tr(Ltilde S' R)=K, where Ltilde= D L=diag(√(p_jp_k))=diag(uv,uz,vz). In particular the i-th diagonal contribution
  (Ltilde S' R)_ii = K−2p_i B_i.                      (2)
All quantities D,L positive; no division by signs, and no derivative of the physical equations used.

The previously proved S' invariants strengthen to: each row squared norm is A; the i-th column squared norm of adj S' is 4sP²(T−B_i). For the latter use adj S'=2wP diag(n_vec)(1 hᵀ−I), h_i=w+(1−w)n_i². Its i-th column norm² divided by 4sP² is h_i²−2h_i n_i²+n_i²=(1−n_i²)(s+t n_i²)=T−B_i. The former follows directly by expanding S'=2w diag(bc,ac,ab)−1(w(bc,ac,ab)+(1−w)P n_vec)ᵀ. Hence with Q_p=p1p2+p1p3+p2p3, P_p=p1p2p3,
 ||Ltilde S'||²_F=A Q_p,
 det(Ltilde S')=−4sP² P_p,
 ||adj(Ltilde S')||²_F=4sP² P_p(T Σp−K).
The adjugate relation is multiplicative; adj(Ltilde) is diagonal with squared entries P_p p_i. These are polynomial identities in the indicated positive variables.

The signed singular value Davenport determinant expansion from the general equal-kernel theorem now reads
 f(λ;p)=det(λ I−H(Ltilde S'))=(λ²−A Q_p)²
                    +16sP² P_p(2λ−T Σp+K).            (3)
Its largest eigenvalue is the maximum of tr(Ltilde S'R) over proper rotations R. Because s,P²,P_p>0, if 3K>TΣp then f(λ)>0 for every λ≥K, contradicting tr(Ltilde S'R)=K. Thus every feasible positive-weight kernel satisfies
 3 Σ_i p_i B_i ≤ T Σ_i p_i.                            (4)
When equality holds, f(λ)>0 for λ>K; hence K is attained as the largest eigenvalue and f(K)=0, which requires K²=A Q_p. The largest eigenvalue is simple because ∂_λ f(K;p)=32sP² P_p>0.

## 3. Envelope derivative proves equality rigidity

Regard H(Ltilde(p) S') on the entire open positive p-octant, with the fixed Q and S' coefficients (no assumption that perturbed p remains an actual kernel). Its entries are smooth, since Ltilde is the positive square root of pair products. At an equality point from (4), K is a simple largest eigenvalue separated from the other three. The smooth local eigenvalue λ(p) is the maximum for all sufficiently nearby p by spectral continuity; implicit differentiation of (3), at the equality point where both the squared and linear terms vanish, gives
  ∂λ/∂p_i = (T−B_i)/2.
Indeed ∂_p f=16sP²P_p(−T+B_i) and ∂_λ f=32sP²P_p.

Alternatively the simple eigenvalue derivative is rᵀ(∂H/∂p_i)r for a unit maximizing quaternion r. This follows differentiating normalized eigenvector/eigenvalue equations locally, or by the elementary envelope theorem; the sign of quaternion is irrelevant because the proper rotation is unique. Holding the attaining R fixed, this derivative is the trace derivative of Ltilde (S'R). Only its two diagonal factors Ltilde_jj,Ltilde_kk depend on p_i, each derivative is its own value divided by 2p_i. By (2) their sum of contributions is (K−(K−2p_i B_i))/(2p_i)=B_i. Comparing gives B_i=(T−B_i)/2 for all i, so
  B_1=B_2=B_3=T/3.                                    (5)
This is an exact differentiability argument at a simple eigenvalue, not a numerical search or differentiation along a fictitious physical family.

## 4. Equality with uniform matching sums

Let α0=s and α_i=t n_i² denote the four strictly positive squared quaternion coordinates, sum 1. Then B_i=(α0α_i+α_jα_k)/t. Equation (5) says the three pair-matching sums in four variables are equal. Differences factor:
 m1−m2=(α0−α3)(α1−α2), m1−m3=(α0−α2)(α1−α3).
At least three α are equal by the elementary cases in the general equal-kernel proof. We can gauge the exceptional quaternion coordinate to scalar by a proper diagonal axis sign at the second reference frame. This permutes quaternion coordinates by a Klein-four double transposition and preserves matching sums being equal; changing third-frame signs re-normalizes positive weights. Hence equality (4) still holds (all B_i uniform), and we may suppose n_i²=1/3. If all four are equal, Q is a signed cyclic permutation (zero diagonal); set this case aside. Otherwise denote B=(1+2s)/9, J=(1−4s)/9≠0, A=(1+8s)/27. These follow by substitution n_i²=1/3; the S'S'ᵀ off-diagonal entries equal J/3 and diagonals A.

Normalize Σp=1 (all weighted equations homogeneous in weights). Then K=B and equality gives Q_p=B²/A=(1+2s)²/[3(1+8s)]. The maximizing R satisfies M=L S'R symmetric (first variation against arbitrary real skew K0 gives tr(MK0)=0). Let N=D M. Its diagonal entries are B(1−2p_i) by (2). From C=sym(S'RL)=sym(L^{-1} M L), the off-diagonal N_ij is
  2p_k√(p_i p_j) J/(p_i+p_j).
Moreover N²=D² L S'S'ᵀ L, off-diagonal ij is p_k√(p_i p_j)·J/3. Evaluating the lhs using N_ii+N_jj=2p_k B and dividing by nonzero p_k√(p_i p_j)J gives
 4B p_k/(1−p_k)+4J p_i p_j/[(p_i+p_k)(p_j+p_k)]=1/3.
Since p_i p_j=Q_p−p_k(1−p_k), the second fraction is 1−p_k/(Q_p+p_k²). Thus each p_k is a root of the cubic
 F(x)=(4J−1/3)(1−x)(Q_p+x²)+4B x(Q_p+x²)−4Jx(1−x).
The cubic leading coefficient (1+8s)/3 is positive. The sum of its three roots counted with multiplicity is (32s−5)/[3(8s+1)], equal to 1 only if s=1 (excluded). Hence the three p_i cannot all be distinct. If two are equal b,b,1−2b, then Q_p=2b−3b² and exact substitution gives
 F(b)=−2b(8s+1)(b−1)(3b−1)/9.
Since 0<b<1/2, b=1/3. Thus Q_p=1/3, which equals (1+2s)^2/[3(1+8s)] only for s=0 or 1, both excluded. Therefore no equality for positive-weight kernels unless Q is cyclic. We have proved that for any full-coordinate noncyclic relative Q, every positive-weight kernel satisfies the strict inequality (4).

## 5. Exactly two nonzero weights: independent exact boundary

Suppose u=0, v,z>0 (other zero cases follow by color relabeling). The six equations become v a_i·d_k+z b_i·d_j=0 for cyclic permutations and their swaps. Set h=v/z. For cyclic (i,j,k), write a_i·d_j=X_i and a_i·d_k=Y_i. Then b_i·d_j=−h Y_i and b_i·d_k=−h X_i. Their plane projections in d_i⊥ have oriented determinant h(Y_i²−X_i²)=Δ, where Δ=det(d_1,d_2,d_3) in common orientation (because proper triad). The squared d-overlap difference
 (d_i·d_j)²−(d_i·d_k)²=(1−h²)(Y_i²−X_i²)=(1−h²)Δ/h
 is constant over cyclic i. Summing these differences yields zero, so either Δ=0 or h=1.

If Δ=0, then Y_i²=X_i², so all three squared pairwise d-overlaps coincide. The d lines are distinct; gauge their signs to make all pair overlaps the same signed r. Such sign gauge always exists for three lines: choose r with sign equal to product of the three pair signs (zero case all zero would imply independent d's), then solve the three compatible pair sign equations. A common flip of all d vectors toggles parity, so choose even sign-flip parity. Choose a,b sign factors with proper frame products equal d sign factors; the two-term equations are preserved up to per-row sign, since the product of three d sign factors is +. The Gram matrix of the three d vectors then has eigenvalues 1−r (twice),1+2r and rank two; distinct lines exclude r=1, hence r=−1/2. Their sum is zero. In their common plane let t_i be the unit tangent perpendicular to d_i with a common orientation, e the common plane unit normal. Projecting d_j,d_k onto d_i⊥ gives opposite vectors along t_i. The two-term equation fixes a_i·t_i=(z/v)b_i·t_i. Proper orientation fixes each (a_i,b_i) as the same orthogonal pair in the (t_i,e) plane up to simultaneous sign. Thus after proper diagonal signs the relative rotations are rotations in the d-plane about the same e, which is perpendicular to each d_i. Their rotation quaternion has a zero vector coordinate in the corresponding d_i direction. Diagonal signs on reference frames permute quaternion coordinates up to sign, so this is incompatible with a full-coordinate pair. This eliminates Δ=0 when our fixed pair Q has all four quaternion coordinates nonzero.

If Δ≠0, v=z so p1=p2>0,p3=0. All squared d-overlaps equal by the formula; use the same even gauge to take common signed overlap r∈(−1/2,1). If r=0, d axes are orthonormal. Set S_d=d1+d2+d3. For cyclic i,j,k, the two-term equation makes (a_i−b_i)/√2 parallel to the projected sum d_j+d_k−2r d_i, and (a_i+b_i)/√2 parallel to d_j−d_k; both vectors nonzero. Normalize them:
 u_i=(S_d−(1+2r)d_i)/√[2(1−r)(1+2r)],
 v_i=(d_j−d_k)/√[2(1−r)].
The sign factors aligning these two axes with the actual (a−b)/√2 and (a+b)/√2 have a product constant across cyclic i (from det(d_i,d_j,d_k)=Δ). Individual simultaneous signs in a,b do not affect squared relative rotation entries. For pair i,j in these (u,v) coordinates,
 u_i·u_j=(1−2r)/2, v_i·v_j=−1/2,
 u_i·v_j=ε√(1+2r)/2, v_i·u_j=−ε√(1+2r)/2
 with ε a common orientation sign. These follow expanding the Gram with d_i·d_j=r; the third coordinate d_i overlap is r. Returning by 45° to (a,b), the relative pair rotation has
 R12²+R21²=1+r²/2,
 R13²+R31²+R23²+R32²=2(1−r²)
 (indices here 1-based a,b,d; the second equality by row and column unit norms). When r=0, the normalized sum/difference in orthonormal d coordinates yields a_i,b_i as signed choices of the two other d axes, so all three frames share the unordered axis set and the relative rotations are cyclic signed permutations.

For a pair quaternion w+√t n we have R_{jk}²+R_{kj}²=8t B_i for each cyclic (i,j,k), from literal quaternion rotation matrix. Thus for fixed noncyclic full pair, r≠0 and 2B3>B1+B2. Since p1=p2>0 and p3=0, this says exactly 3K<TΣp. Therefore the strict inequality (4) holds for every feasible nonzero kernel with exactly two weights as well (after color permutation). We need no weighted derivative or positive-weight division in this boundary.

## 6. Exclude every full-coordinate noncyclic modal pair by summation

For fixed p,q of such a pair, all nonzero coefficient vectors across r satisfy strict inequality (4), by §§2–5, and the zero vector gives equality. There is at least one nonzero by (1). Sum inequalities over r. Because p_i here are the squared actual signed tensor entries in their color correspondence, (1) gives Σ_r p_i=1/n for each i. Hence Σ_r 3K=3T/n and Σ_r TΣp=3T/n, contradiction to strict inequality. Thus no actual distinct group pair has all four quaternion coordinates nonzero unless it is cyclic. This argument does not require absolute tensor norms equal separately on any third group, only the exact full pair-product norm identity, resolving the general unequal-kernel issue.

## 7. Exclude every zero-coordinate modal pair by direct Cauchy summation

Fix distinct groups p,q whose relative quaternion has a zero coordinate. Gauge it to scalar zero via proper diagonal signs on one group; signs of actual tensor coefficients remain whatever results, with their squared norms (1) unchanged. The absence of shared axis lines implies pure rotation axis n_vec=(a,b,c) with abc≠0: two or more zero quaternion coordinates would be a rotation sharing at least one corresponding coordinate line (a scalar/one-vector rotation or a pure axis lying in a coordinate plane, whose orthogonal missing coordinate is mapped to its negative). In midpoint coordinates w=0, for every third mode r use the actual signed coefficients u,v,z. The weighted E_i equations before any division by weights reduce, with l=Rᵀ n_vec unit and k_i=2 n_j n_k/n_i=2P/n_i², to
 u l2+v l3+k1 z=0,
 u l1+z l3+k2 v=0,
 v l1+z l2+k3 u=0.
These follow directly from S0=n_vec n_vecᵀ and weighted sums of literal equations; they include zero coefficients and signed weights. Multiplying respectively by z,v,u and adding gives
 k1 z²+k2 v²+k3 u²=−2 l·(uv,uz,vz).
Sum over r and use (1); r in either original group has all coefficients zero. Take absolute values and Cauchy:
 |k1+k2+k3|/n ≤2 Σ_r √(u²v²+u²z²+v²z²)
 ≤(2/√3)Σ_r(u²+v²+z²)=2√3/n.
But k1+k2+k3=2P2/P. For unit n_vec, the elementary squared inequality P2²≥3P² follows because with x=a²,y=b²,z=c² and x+y+z=1,
 (xy+xz+yz)²−3xyz(x+y+z) = 1/2[(xy−xz)²+(xy−yz)²+(xz−yz)²]≥0.
Thus 2|P2/P|≥2√3; all inequalities must be equalities. The scalar inequality √(u²v²+u²z²+v²z²)≤(u²+v²+z²)/√3 is equality exactly if u²=v²=z² (sum of squares of their pairwise differences). Therefore every nonzero tensor coefficient vector encountered in (1) is an equal-modulus kernel for its three distinct group frames. At least one such vector exists by (1). This contradicts the general equal-kernel local theorem (including its scalar-zero case). Hence no zero-coordinate pair.

## 8. Final global closure

By §§6–7, every relative rotation between distinct modal groups is a signed cyclic permutation, i.e. all four unit quaternion coordinates have equal absolute values 1/2, and all three relative rotation diagonal entries are zero. In particular all groups have the same unordered set of three axis lines; no two corresponding labeled lines can coincide. There can be at most three groups (their first labeled axis lines must be distinct). At least two groups were required. If there were only two, the product of nonzero contrasts from those groups would have no coordinate in constants or either group by §1, yet has exact nonzero norm, contradiction. Thus exactly three groups G,H,K.

Pair independence and cell-algebra closure imply the product map S_G⊗S_H→S_K has scaled-isometry inner products: for x,x'∈S_G, y,y'∈S_H,
 ⟨xy,x'y'⟩=⟨xx',yy'⟩=⟨x,x'⟩⟨y,y'⟩/n,
 because xx' and yy' belong to the respective constants+group spaces and the groups orthogonal. Hence m_G m_H≤m_K, and similarly cyclic. Multiplying gives (m_G m_H m_K)²≤m_G m_H m_K. Each m positive integer, so all three equal one. Thus n=4. At the sole triple of three mode groups, actual pair product norms force all three scalar tensor entries to have absolute value 1/√4, creating an equal-modulus kernel, excluded by the local theorem (and consistent with the known arbitrary-rank four-outcome prior). Contradiction.

This proves all n>2, not merely squarefree or prime-square or selected finite values. The proof combines actual physical chart, exact rank-two group partition geometry, general weighted quaternion Davenport spectral inequality, eigenvalue differential rigidity and a global pair-product norm summation. It does not prove unrestricted higher even rank and does not assume an unavailable rank-two chart for arbitrary rank.

## Priority and verification boundary

Prior Designolle–Farkas arXiv:2609.20728v1 §VI poses the genuinely higher-order nonbinary problem; no general rank-two arbitrary outcome no-go found in bounded primary searches for quaternionic rank-two 4-fold unbiased measurement nonexistence. Rupawalla Nov6 2026 proves arbitrary-rank n=4 alone; the earlier local and squarefree contributions are credited above. Exact symbolic replay checks literal weighted midpoint/equation scalings, adjugate invariants and polynomial, the simple eigenvalue derivatives, equality cubic, zero-weight plane geometry, and aggregate Cauchy identity. Full mathematical proof is analytic plus exact verification, pending independent peer audits and native formalization where applicable; not claimed machine-checked end-to-end or a global first priority certainty.
