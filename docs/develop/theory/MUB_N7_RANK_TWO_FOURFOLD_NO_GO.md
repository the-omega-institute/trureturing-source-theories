# No seven-outcome rank-two four-fold unbiased measurement: exact modal graph and quotient-trace obstruction

## Theorem and scope

There is no algebraic 4-UM with seven outcomes and positive common complex rank two (Hilbert space C^14). This is the full rank-two seven-outcome slice, independent of scalar-pair, Weyl, stabilizer, prescribed phase, or genericity assumptions. By heredity it also excludes rank-two k-UM for every k≥4 at n=7. It does not exclude other ranks, n=6 or all n≥8, three-setting seven-outcome 3-UM, or the authors' unrestricted higher-order existence problem. The all-order algebraic/spectral equivalence already established in the protected source transfers the conclusion to the spectral definition.

**Prior and exact dependencies.** Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1) §VI leaves genuinely higher-order n>2 existence open. Rupawalla [Nov6 four-outcome arbitrary-rank obstruction](https://www.danielrupawalla.com/research/fourfold-unbiased-measurements/v2/paper.pdf) is n4, not this theorem. Protected source #2047 gives the necessary simultaneous quaternionic rank-two gauge for actual 4-UM; #2157 gives balanced determinant and the quaternionic gauge from all actual triples at n≥5. The preceding complete n5 rank-two no-go dossier *No five-outcome rank-two four-fold unbiased measurement: real quaternionic modes and the prime partition obstruction* (source [PR #2165](https://github.com/the-omega-institute/trureturing-source-theories/pull/2165) Ready for normal checks at this writing, docs/develop/theory/MUB_N5_RANK_TWO_FOURFOLD_NO_GO.md blob e178dc36c3f3c10d8b68c0390cd2d8a0eedaadab; exact author proof SHA256 adf0b6de0d9872831783d0bbc1e1eb421d046c73b04a4d58f42bda103010b588; companion experiment #4795) proves the common-mode normal form, literal fourth-order tensor relation, relative-rotation determinant and two-color path lemma used below. Those are not re-counted as new n7 work. This proof adds the uniform partition trace, disjoint-square support product bound, exact finite graph elimination, and two- and three-mode quotient obstructions. Bounded protected and public priority checks on Jan2 for seven-outcome rank-two fourfold measurements and common-mode quaternionic reductions found no matching n7 result. This is a genuine but scoped exclusion; no global-first certainty or public-open-problem KPI claimed.

## 1. Imported actual chart and tensor constraints

For an assumed four-setting rank-two 4-UM at n=7, the protected gauge makes it four quaternionic rank-one ray bases. Fix one ray A0. In positive real gauge relative to A0, the actual transition matrices among the remaining bases B,C,D have form

    T_BC=J/n+X, T_CD=J/n+Z, T_BD=J/n+Y,
    X,Z,Y purely imaginary, XX*=X*X=ZZ*=Z*Z=YY*=Y*Y=P=I−J/n,
    XZ=Y.

Each centered physical entry has squared norm (n−1)/n². Here J is the all-ones matrix. The n5 proof §§1–3 establishes **common** real n×m contrast matrices U,V,W (m=n−1) with orthonormal columns spanning 1^⊥ and unit imaginary axes a_i,c_i perpendicular, b_i=a_i c_i=a_i×c_i, such that

    X=U diag(a_i)V^T, Z=V diag(c_i)W^T, Y=U diag(b_i)W^T.

For each physical outcome triple j,k,l, write x=X_jk,z=Z_kl,y=Y_jl. The literal fourth-order compression identity gives x·y+z·y−x·z=0. Define the symmetric real centered multiplication tensors, e.g.

    U_{pqr}=Σ_j U_jp U_jq U_jr.

Projection of the fourth dot identity into the common modes yields

    (a_q·b_r)U_{pqr}+(b_p·c_q)W_{pqr}−(a_p·c_r)V_{pqr}=0.    (1)

All three tensors have trace identities Σ_i T_{pii}=0 (their contrast basis is orthonormal, with row squared norm m/n and column mean zero). This exact relation is important here.

As in the n5 proof §§6–7, group modes by their triple of unoriented labeled axis lines (a,b,c). Distinct groups share at most one of those lines. Any pair with no shared line has all three repeated coefficients T_{ppr}=0 across the groups, because the determinant of (1) on the three permutations of (p,p,r) is 16(w²x²y²+w²x²z²+w²y²z²+x²y²z²), in relative rotation quaternion coords, positive unless a corresponding line is preserved. If distinct groups share a,b,c respectively, their forbidden tensors W,V,U respectively have zero repeated coefficients across the groups. These statements apply for either repeated index. Triad signs inside a group can be aligned as in the n5 proof, allowing common arbitrary real orthogonal rotation of its modes without changing the actual quaternionic transition matrices. Thus square identities for group members can be polarized for all vectors in their group span.

For any three distinct groups containing a two-edge axis-sharing path of different colors (shared labeled lines), all U,V,W coefficients on their three distinct mode indices vanish. This is the n5 proof's exact path lemma, obtained from the determinant −2 sin²α sin²β of three equations (1) after rotating neighboring triads about their two different shared axes; both sines nonzero for distinct groups. It includes arbitrary signed axes and no genericity assumption. The graph geometry also gives: every triangle monochromatic; fourth distinct group meets at most one vertex of a monochromatic triangle unless sharing its common color with all; no alternating two-color 4-cycle. Proofs of these geometric facts are in n5 §§9 and are independent of n. The four-cycle proof uses that two distinct b-axis lines have only one common perpendicular line, forcing coincident a lines and hence coincident groups. These are the only geometric filters used by the finite enumeration below.

One group is impossible at any n>2: if all a_i parallel, each centered physical X entry equals ±√(n−1)/n times one fixed unit axis. The off-diagonal row product in XX*=P requires the integer sign dot product to equal −n/(n−1), impossible at n=7. Hence there are g=2,...,6 distinct triad groups, of positive mode sizes summing to six.

## 2. Uniform partition obstruction at a prime number of outcomes

For a tensor T, form the allowed edge graph on triad groups by deleting edges whose color forbids T, and writing no edge for groups without a shared line. Let S_G be the real span of its contrast columns for group G in this tensor. Suppose a group G is isolated in the allowed graph. All repeated coefficients across it vanish in tensor T. By rotation within G and polarization, the square and pointwise product of vectors in S_G have no component outside R·1+S_G; thus E=R·1+S_G is a unital pointwise subalgebra of R^n. As in n5 §8, such an algebra is exactly the space of all functions constant on a partition: distinguish the position equivalence classes by one generic linear combination and polynomial interpolation in its values gives the corresponding indicators.

There is a stronger uniformity property. For v∈S_G, the trace of pointwise multiplication by v on the orthogonal complement E^⊥ is zero: in its orthonormal basis of outside contrast columns t_i, each diagonal coefficient equals Σ_j v(j)t_i(j)^2 and is zero by the repeated coefficient restriction (the vector v is a linear combination inside G). This restriction of multiplication is well-defined because E is closed under multiplication by v and that multiplication operator is real selfadjoint. Write partition cell sizes n_1,...,n_h and v_j its value on the j-th cell, with Σ_j n_j v_j=0. The orthogonal complement E^⊥ is the direct sum of zero-sum functions on the individual cells, so its multiplication trace is

    Σ_j (n_j−1)v_j = −Σ_j v_j.

It must vanish for every v in the weighted-zero-sum cell space. Therefore (n_1,...,n_h) is proportional to (1,...,1): every cell has equal size, and h=dim S_G+1 divides n. At prime n=7 any nonzero proper group span has 2≤h≤6, impossible. Hence each triad group must have an incident allowed edge for each of the three tensors. Equivalently each vertex must meet at least two different edge colors.

The same argument applies to any proper union of groups whose span plus constants is closed under pointwise multiplication and whose allowed graph has no edges from that union to its complement: the outside diagonal coefficients still vanish. This optional connected-component closure filter will be included in the exact enumeration; the main reported exclusion counts from product support already suffice.

## 3. Disjoint-square support yields an injective product map

Fix tensor T and groups i,j. The square of every vector in S_i lies in constants plus the direct sum of S_l over the set

    Q(i)={i} ∪ {l: edge i,l is permitted for T}.

This follows from the repeated coefficients and group rotation polarization, as above. If Q(i) and Q(j) are disjoint, the only common component of v² and w² for v∈S_i,w∈S_j is the constant component; because the contrast basis is orthonormal, the constant value of the constant component of v² is ||v||²/n. Hence

    ||v w||² = <v²,w²> = ||v||² ||w||²/n.             (2)

Here products are ordinary entrywise multiplication of real outcome functions. Since S_i⊥S_j, their product has zero mean. For fixed nonzero v, (2) says multiplication by v is injective on S_j, and vice versa. The allowed support of v w lies among the following groups P(i,j):

* i or j may be in P only if their edge is permitted, by repeated-coefficient polarization;
* for l outside {i,j}, it may be in P only if the triple i,j,l does not contain a two-edge path of different colors (otherwise the path lemma kills that coefficient).

These are necessary support conditions, not asserted sufficiency. Therefore for disjoint Q(i),Q(j) one must have

    Σ_{l∈P(i,j)} dim S_l ≥ max(dim S_i,dim S_j).      (3)

This is a real bilinear product dimension obstruction, including cases where P is empty. It will eliminate many graphs without any numerical optimization.

## 4. Finite exhaustive graph certificate, all mode sizes

At g distinct groups, sharing a given axis line is an equivalence relation, hence a partition of the ordered vertex set {0,...,g−1}. Encode each of the three partitions by a bitmask on the binom(g,2) pairs, with a bit precisely when two vertices belong to the same partition cell. Their masks are pairwise disjoint, since sharing two axis lines makes a single group. Each pair of masks covers all vertices by §2 (cover means vertex has an incident edge in their union). In particular the three masks are distinct: equal nonempty masks violate disjointness, while two equal empty masks fail cover. It is enough to enumerate their increasing order, because permutations of colors are effected by relabeling B,C,D with the compatible signs as in the n5 path proof; the tests below are symmetric in them.

The finite replay independently generates all set partitions by the recursion which either appends the new vertex as a singleton or inserts it into one existing block. It checks disjointness and pairwise cover, then the three geometric facts of §1: triangles monochromatic, external edge constraint for monochromatic triangles, and no alternating 2-color four-cycle. These are all necessary, so the resulting graph set is a superset of actual configurations; we do not require that each counted graph have a geometric realization. For each graph, enumerate all positive integer mode-size assignments summing to 6, via exact integer compositions. For each tensor forbidden color, test (3) for all pairs with disjoint Q. Optionally also reject if an allowed graph has a proper connected component closed under the necessary product support P for all within-component pairs (uniform partition §2). No optimization or random search enters this enumeration.

The exact results are:

    group count   surviving graphs after geometry   size assignments tested   rejected by (3)   remaining
         2                       0                              0                       0             0
         3                       0                              0                       0             0
         4                       6                             60                      60             0
         5                      80                            400                     400             0
         6                    2360                           2360                    1340          1020

For g=6, all group sizes are one. Each of the 1020 remaining labeled graphs has at least one forbidden-color allowed graph with either a connected component of size two, or a connected component of size three whose two edges form a path. The replay verifies this directly on every remaining graph using connected components; no graph-isomorphism classification is needed for the proof. Specifically the size-three test requires exactly two edges, which necessarily have different colors (same-color adjacency would make a third edge). The subsequent analytic obstructions cover precisely these two component types. In particular the computation cannot miss a repeated/singular axis configuration, since group partitions and all positive mode sizes were enumerated, not sampled rotations.

## 5. Every allowed connected component has constant squared column sum

For a tensor T and an allowed connected component C, let its real contrast columns be t_1,...,t_d (d is the sum of its group mode sizes). For each outside column t_j, the coefficient of Σ_{i∈C} t_i² along t_j vanishes by the absent allowed edges. For an inside column t_j, that coefficient also vanishes: the full sum Σ_{all i}T_{jii}=0, while all terms outside C vanish by those same forbidden or absent edges. Therefore

    Σ_{i∈C} t_i(b)²=d/n for every outcome b.          (4)

Put x_i(b)=√n t_i(b). Averaging over the n coordinates, the real variables x_i have mean zero, second-moment matrix I_d, and at every coordinate Σ_i x_i²=d. Each individual square obeys

    x_i²=1+Σ_{j∈C} C_ij x_j,
    C_ij=√n T_{iij},    Σ_i C_ij=0 for each j.        (5)

The support of C_ij is confined to the permitted edge graph (and diagonal). If several physical coordinates have the same joint point x=(x_i), let w be their normalized multiplicity. The weighted Gram identity of (1,x) is I_{d+1}, because the columns are centered orthonormal. Omitting other positive terms gives w (1,x)(1,x)^T≤I. Since ||(1,x)||²=d+1 by (4),

    w≤1/(d+1).                                      (6)

This elementary bound applies to each point, including repeated physical coordinate values.

## 6. The size-two component obstruction at n=7

For d=2, equations (5) are two monic quadratic equations in x_1,x_2 with pairwise coprime leading monomials x_1²,x_2² under any graded monomial order. By polynomial reduction, the corresponding quotient algebra is spanned by 1,x_1,x_2,x_1x_2, hence has dimension at most four. Evaluation onto the distinct real joint points is surjective (choose a generic real linear form separating the finite points and interpolate), so there are at most four distinct joint points. Formula (6) says no point has multiplicity more than floor(7/3)=2. To have seven physical positions there must therefore be exactly four points, with multiplicities 2,2,2,1.

By (4) each ζ=(x_1+i x_2)/√2 has unit modulus. The mean and second-moment conditions give Σ ζ=Σ ζ²=0 with multiplicities. Rotate all ζ by a common unit phase to make the multiplicity-one point equal to 1. Denote the other three unit modulus points by ζ_1,ζ_2,ζ_3. The moment conditions imply

    s_1=ζ_1+ζ_2+ζ_3=−1/2,
    Σ ζ_i²=−1/2,
    s_2=ζ_1ζ_2+ζ_1ζ_3+ζ_2ζ_3=(s_1²−Σζ_i²)/2=3/8.

But for three unit complex numbers s_2=(ζ_1ζ_2ζ_3)conj(s_1), so |s_2|=|s_1|=1/2, contradiction. This uses exact rational moment identities, not a numerical classification of points on a circle.

## 7. The size-three path component obstruction at n=7

Let its three single-mode vertices be ordered along the allowed path, so d=3, C_13=C_31=0, and each column sum of C is zero. By (6) no joint point has multiplicity more than floor(7/4)=1, hence the actual seven coordinate joint points are all distinct. Let

    R=R[x_1,x_2,x_3]/(x_i²−1−Σ_j C_ij x_j : i=1,2,3).

Under a graded monomial order the three generators are monic with pairwise relatively prime leading monomials x_i². They form a Gröbner basis (the elementary product criterion: each S-polynomial of relatively prime leading monomials reduces to zero; equivalently the two square reductions on their common multiple both reduce through replacing both by the product of their lower-degree right-hand sides). Thus the eight squarefree monomials form a real vector-space basis, so dim R=8 **exactly**, not merely ≤8. This uses no regularity or simplicity of the real roots.

Evaluation at the seven distinct joint points is a well-defined surjective real algebra homomorphism R→R^7: all generators vanish at every point, and a generic separating real linear form followed by interpolation supplies the indicator functions. Its kernel is therefore a one-dimensional real ideal K, stable under every multiplication operator. Write δ_i for the scalar by which x_i acts on K. The polynomial defining relations also hold on K, so

    δ_i²=1+Σ_j C_ij δ_j,
    Σ_i δ_i²=3                                   (7)

by the zero column sums. This does not assume that the eighth point is simple, distinct from the seven, or a real isolated solution; it only uses the one-dimensional invariant kernel.

Let M_i be multiplication by x_i on R. Relative to any basis extending the kernel, these operators have the scalar δ_i on K and the diagonal multiplication by the seven evaluations on the quotient. Trace additivity and the physical mean and second moments give

    Tr M_i=δ_i,
    Tr(M_i M_j)=δ_i δ_j for i≠j.                  (8)

Compute these traces directly in the squarefree monomial basis. For each i, the diagonal coefficient of M_i on monomial x_S is C_ii if i∈S and zero otherwise, because a repeated x_i² reduces to a constant-plus-linear form, and any further square reduction lowers total degree. There are four subsets containing i, so Tr M_i=4 C_ii. For i≠j, the diagonal coefficient of M_iM_j on x_S is zero when neither i,j occur, C_ij C_ji when exactly one occurs, and C_ii C_jj+C_ij C_ji when both occur. These follow by replacing any repeated factor x_i² or x_j² by (5); to return to the original monomial when exactly one occurs, one must transfer the repeated square to the other and back; when both occur the product of the two linear forms must supply x_ix_j. Terms with further degree drops do not contribute. There are two choices of the remaining third variable for each membership case. Thus

    Tr(M_i M_j)=2(C_ii C_jj+3 C_ij C_ji).         (9)

The exact replay independently constructs all eight squarefree-coordinate multiplication matrices and verifies these traces symbolically for arbitrary C. Their commutation and equations (5) are likewise checked exactly; both follow from the quotient algebra and can be directly confirmed by the terminating monomial reduction. Substituting (9) into (8) yields

    δ_i=4 C_ii,    7 C_ii C_jj=3 C_ij C_ji (i≠j). (10)

The missing edge 1–3 gives C_11 C_33=0. By interchanging the path endpoints if necessary, assume C_11=0. Column sum 1 then gives C_21=0 (C_31=0). Hence δ_1=0 and the first equation of (7) forces

    C_12 δ_2=−1,                                (11)

so neither factor is zero. If C_33≠0, column sum 3 gives C_23=−C_33; relation (10) at i=2,j=3 then yields 7 C_22=−3 C_32. Column sum 2 implies C_12=4 C_22/3. But δ_2=4 C_22, hence C_12 δ_2=16 C_22²/3≥0, contradicting (11).

If instead C_33=0, then C_23=0 and δ_3=0. The third equation of (7) gives C_32 δ_2=−1, so C_32=C_12. Column sum 2 gives C_22=−2C_12, hence δ_2=−8C_12. Equation (11) implies C_12²=1/8, so δ_2²=8. This contradicts the exact sum Σ δ_i²=3 in (7). Both cases are impossible. The path component cannot occur.

## 8. Conclusion

By the exhaustive graph certificate, every possible common real mode graph at n7 either fails the uniform partition requirement or the disjoint-square product dimension bound, or else contains an allowed size-two component or size-three path component. Sections 6 and 7 exclude those analytically. Thus no actual rank-two one-anchor chart at n=7 (one anchor and the remaining three complete bases) can satisfy the required pair flatness and fourth dot identities. In particular no rank-two seven-outcome fourfold unbiased measurement exists. The finite enumeration is restricted to at most six triad groups because n=7 has six contrast modes; this is not a claim about arbitrary n or rank.
