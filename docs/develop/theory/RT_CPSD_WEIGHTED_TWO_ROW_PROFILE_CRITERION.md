# Complete real/complex CPSD rank criterion for every weighted bipartite signless Gram with a two-vertex part

Companion to /agent_notes/dec31-cpsd-order5-rank6-proof.md. This closes the structural question for the entire K_{2,q} weighted family, not a second global-first KPI. The previous public witness and generic-rank theorem are unchanged.

## Theorem

For any nonzero entrywise nonnegative real matrix W of shape 2×q, define the order q+2 CP matrix G(W)=sum_{ij} W_ij(e_i+e_{2+j})(e_i+e_{2+j})^T. Then
[
\operatorname{cpsd-rank}_{\mathbb R}(G(W))
=\operatorname{cpsd-rank}_{\mathbb C}(G(W))
=\min\left\{\sum_h m_h:\ \text{the conditions below hold}\right\}.
]
The conditions are a finite family of linear constraints once the integer rank profiles are fixed:
- positive integer block dimensions m_h;
- a_h in Z_{>=0}^2 and b_h in Z_{>=0}^q with sum a_h=sum b_h=m_h;
- nonnegative block contributions X_h (2×q matrices) and scalars lambda_h>=0;
- row sums of X_h equal lambda_h a_h; column sums equal lambda_h b_h;
- sum_h X_h = W.

Therefore the real and complex ranks coincide on this whole family. For rational W the criterion is an exact finite algorithm using only linear feasibility over Q: enumerate possible dimensions from 1 to number e of positive entries of W (edge-diagonal upper bound), enumerate the finitely many rank-profile lists of each dimension, and solve the indicated rational linear systems with nonnegativity. There is no efficiency claim in q or e. The zero matrix may be handled separately according to the convention CPSD rank zero or one.

## Proof

**Necessity.** In the main theorem we proved the following elementary fact for any complex or real PSD Gram factorization of G(W): the two factors in the left partition and the q factors in the right each sum to the same PSD matrix S, because the squared Hilbert–Schmidt norm of their difference is zero. Within either partition distinct factors have trace product zero and thus orthogonal ranges. After restricting to supp S, write left factors S P_i and right factors S Q_j, where each P_i and each Q_j is its support projection, and each family separately resolves the identity. Both families commute with S. Splitting by positive eigenvalues s_h of S, their ranks on the h-th eigenspace are a_h,b_h as above and dimension m_h. The cross block decomposes as X_{h,ij}=s_h^2 Tr(P_{i,h}Q_{j,h}), with the required marginal sums and nonnegativity. This remains true with zero entries of W (individual factor ranges may be zero). The total dimension is at most the original factor dimension. Thus every real/complex CPSD representation provides an admissible rank-profile list.

**Sufficiency, over the real field.** Fix any proposed block with m,a,b,lambda,X satisfying the linear constraints. If lambda=0 then X=0 by nonnegativity and zero marginals; discard the block. Otherwise put Z=X/lambda. The first row z_{1j} obeys 0<=z_{1j}<=b_j, because the column sum is b_j and the second row is nonnegative. Choose coordinate projections Q_j on R^m of ranks b_j, on disjoint consecutive blocks of coordinates (take Q_j=0 when b_j=0). Let r in [0,1]^m be the vector whose entries on the j-th block all equal z_{1j}/b_j if b_j>0. Its sum is a_1. It is majorized by the length-m vector (1,...,1,0,...,0) with precisely a_1 ones: for each k the sum of its k largest entries is at most min(k,a_1), exactly the corresponding partial sum of the target eigenvalue vector; totals agree. By the real Schur–Horn theorem (Horn 1954 orthostochastic realization), there is a **real symmetric orthogonal projection** P_1 of rank a_1 with diagonal r (take a real symmetric matrix with those eigenvalues and that diagonal, hence idempotent). Put P_2=I-P_1; this is an orthogonal projection of rank a_2. We now have
Tr(P_1 Q_j)=sum_{coordinates in j-th block} r_i=z_{1j},
Tr(P_2 Q_j)=b_j-z_{1j}=z_{2j}.
Set A_i=sqrt(lambda) P_i and B_j=sqrt(lambda) Q_j. These are real PSD factors with cross products exactly X_ij, within-part offdiagonal trace products zero, and squared norms Tr(A_i²)=lambda a_i, Tr(B_j²)=lambda b_j. Direct sums over the blocks yield exactly G(W), including its prescribed diagonal entries. The total real factor dimension is at most sum m_h, with equality if no zero block is discarded. This is sufficient for every admissible linear profile, and proves the displayed real/complex equality and minimization formula.

For rational W, each fixed profile produces a rational polyhedron in the entries of the X_h and lambda_h. A nonempty rational polyhedron has a rational point (e.g. via exact Fourier–Motzkin elimination followed by back substitution). This justifies exact finite LP feasibility and does not assert all resulting PSD factors have rational entries. The latter, stronger arithmetic property is separate and not needed here.

## Sparse masks and all dimensions of K2,3

The generic rank argument from the main theorem extends to ANY fixed nonempty mask E⊆{1,2}×{1,...,q}. On that mask, assume weights strictly positive and zero outside. The ambient coordinate subspace has dimension e=|E|. For dimensions d<e, the necessity argument puts W in a finite union of rational subspaces of dimension at most d; intersections with the coordinate subspace are still proper there. The same integer basis cofactor argument applies to any fixed ordering of the e active coordinates, with zero coordinates outside E. Thus a generic edge-weighting on any such masked bipartite graph has real and complex CPSD rank exactly e. This gives an exact graph-conic connection without imposing graph connectivity, all rows nonzero, or a uniform weighting.

In the complete 2×3 positive-weight chamber, every rank r in {3,4,5,6} is attained (no lower r can occur because the three nonzero right-side PSD factors have pairwise orthogonal ranges, and no higher r occurs by the six-edge upper bound). Explicit examples:
```
rank3: W=(1,4,4;8,5,5)
rank4: W=(9,16,4;16,9,9)
rank5: W=(10,16,4;16,9,9)
rank6: W=(1,5,3;2,5,2)
```
For rank3 take one size3 block S=3I, P_1=v v^T, v=(1,2,2)/3, P_2=I-P_1, and coordinate Q_1,Q_2,Q_3. Then W columns are (1,8),(4,5),(4,5). For rank4 take one size2 block S=5I, P_1=v v^T with v=(3,4)/5, P_2=I-P_1, Q_1,Q_2 coordinate projections and Q_3=0; this yields the first two columns (9,16),(16,9). Append two size-one blocks contributing respectively 4 and 9 to the first and second entries of the third column (S=2 and S=3). Rank5 uses these same four dimensions plus one size-one block of weight 1 contributing to W_11. The indicated real PSD projections are rational and all real factors in these upper constructions are rational; the exact replay checks each actual factor Gram matrix with Fraction arithmetic. Lower ranks for these W are excluded by the necessary rank-profile subspaces already derived: dimension H_2 excludes the rank3 example, H_3 excludes the rank4 example, H_4 excludes the rank5 example, H_5 excludes rank6; all checks are exact. This is not merely attainment of three feasible ranks; each example's minimum is certified.

The rank-profile LP theorem is stronger than the original existence witness but is in the same research family, not a separately posed public problem. We credit real Schur–Horn as the key sufficiency theorem. It is also a reason this approach cannot simply be copied to bipartite graphs with three or more nonzero rows: one binary partition projection can prescribe its diagonal by Schur–Horn, whereas several simultaneous projection diagonals are significantly more constrained.

Replay /agent_notes/dec31-cpsd-two-row-profile-replay.py (standard-library Python Fraction): exact profile spans plus three literal rational real PSD factor Gram identities and all lower-dimension exclusions. Written mathematical proof and exact replay, no Lean claim. Independent audit requested.
