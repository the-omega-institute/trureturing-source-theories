# Rank-four five-outcome 4-UM: no scalar-local-profile, full-support-five anchored chart

## Scope

This is a genuine global exclusion of one complete geometric branch of the rank-four n=5 physical problem, without numerical search. It assumes, for one actual anchor as in jan02-rankfour-spin6.md, both:
1. every local selected triple of balanced Hermitian involutions A_bc,B_bd,C_cd has scalar pair anticommutators (its two complex rank-two Clifford profiles agree);
2. every row and every column of each of the three associated Spin(6) simple-bivector arrays has support dimension five (maximal possible by the actual zero-sum/isotropic theorem).

No algebraic 4-UM with these two properties exists. The argument does not establish that all physical rank-four 4-UM must satisfy either property. Thus nonscalar local profiles or lower-support rows/columns still remain; no unrestricted rank-four solution or public KPI is claimed. It is distinct from the protected full complex rank-two theorem #2192, and inherits only the actual local Clifford theorem #2047, determinant parity #2157, and the exact Spin(6) row chart and wedge identification previously sealed. The use of real oriented planes below is the single common Spin(6) representation, not independent chosen gauges.

## 1. Vertex-line factorization from actual local geometry

Let P_bc, Q_bd, R_cd denote the real oriented two-planes of the three arrays. By the exact trace-free anticommutator/wedge map, scalar anticommutator is equivalent to zero wedge of the simple bivectors. Thus for every triple b,c,d, any two of P_bc,Q_bd,R_cd intersect. They cannot coincide: equality of plane implies their unit bivectors equal up to sign, hence their local Clifford Gram is singular, contrary to its determinant γ²=1/4. Each pair intersects in a line.

Fix a particular b. Every plane in the family of P_bc intersects every plane in the family of Q_bd. If two P planes are disjoint, each Q plane must be the span of a line in each of those two disjoint planes, and hence all Q are contained in their common four-dimensional span. This contradicts full support five. Therefore the P family is pairwise intersecting; likewise Q.

Elementary plane lemma: a pairwise-intersecting family of two-planes with span dimension≥4 shares a common line. Indeed choose distinct P1,P2 meeting a line ℓ; their span is three-dimensional. Any plane meeting both but not containing ℓ lies in that three-space (the two intersection lines are distinct). If another plane lies outside that three-space, its intersections with P1,P2 force it to contain ℓ, and its intersection with the three-space is exactly ℓ. Thus it cannot meet a plane in that three-space not containing ℓ. As some plane lies outside by the full span assumption, every plane contains ℓ. This includes repeated planes.

Write the common lines of P and Q at b as ℓ_P,ℓ_Q. If any P plane does not contain ℓ_Q, every Q plane meets it in a line different from ℓ_Q and lies in the three-space spanned by that P plane and ℓ_Q. This contradicts full Q support. Thus every P contains ℓ_Q as well; distinct common lines would make all P identical, contradicting support five. Consequently P and Q share a single line ℓ_b. Applying the same argument to the incident families at c and d gives lines ℓ_c and ℓ_d.

For each edge its two vertex lines are distinct. Otherwise, for example ℓ_b=ℓ_c, the three planes of every selected triangle b,c,d all contain that common line: P_bc contains it, Q_bd contains ℓ_b, R_cd contains ℓ_c. This contradicts the actual nonzero local Clifford chirality. Indeed choose unit u along the common line; the three unit simple bivectors have the form u∧x,u∧y,u∧z with x,y,z perpendicular to u. In the chiral Clifford model their corresponding skew spinor generators are the grade-two products ux,uy,uz (possible global sign convention is immaterial). Their fully alternating triple product is, up to sign, the exterior grade-four product u∧x∧y∧z. This is traceless on a chiral Spin(6) module, since the grade-four space maps to the trace-free grade-two space by the chiral volume. If x,y,z are dependent that product is zero, also impossible. In contrast the local chirality of #2047 gives the nonzero scalar (ACB−BCA)/2=−iγ I for Hermitian generators, and equivalently a nonzero scalar alternating product of the skew ones. Equivalently the scalar local three-generator Clifford module with common chirality fixes three real directions in the Spin(6) representation (diagonal SU2), so its three independent planes cannot both lie in a real three-space and have a common line. Thus the edge planes are exactly
 P_bc=span(ℓ_b,ℓ_c), Q_bd=span(ℓ_b,ℓ_d), R_cd=span(ℓ_c,ℓ_d).

Choose arbitrary real unit vectors u_b,v_c,w_d on the three sets of vertex lines. The oriented unit bivectors in pair BC can be written
 β_bc=k_bc (u_b∧v_c), k_bc∈R nonzero,
where x_bc=<u_b,v_c> and
 k_bc²(1−x_bc²)=1.
These are actual oriented planes, with sign absorbed into k. Write U,V for the matrices with columns u_b and v_c.

## 2. Literal cross-row identity in the common Spin(6) model

Use a consistent Clifford convention in which the real unit bivector u∧v has chiral grade-two image uv−<u,v>I; multiplication of real vectors in the Clifford algebra satisfies uv+vu=2<u,v>I. This agrees with the Lie algebra map up to the fixed orientation convention (choose k accordingly). Products sharing the second vector have the literal identity
 (u∧v)(u'∧v) = (−<u,u'>+xy) I + y(u∧v)−x(u'∧v)−u∧u',
where x=<u,v>, y=<u',v>, and v is unit. This is immediate from uv u'v=2y uv−uu'. There is no grade-four term because the two factors share v. On a chiral Spin(6) module the grade-two map is injective and all grade-two matrices are traceless, so scalar and bivector parts can be compared separately.

Let X_bc=iH_bc be the actual unit skew spinor matrices of the pair BC. From row sums Σ_c X_bc=0 and full block unitarity of (uI+vX_bc)/√n, row orthogonality gives
 Σ_c X_bc X_b'c = n/(n−1) I       (b≠b').
Indeed X_b'^* = −X_b'; the constant contribution is n u² I, mixed terms vanish, and the quadratic term is −v²Σ X_b X_b'. Here u=1/√n is the overlap scalar, unrelated to the vertex vectors.

For two distinct row labels set u=u_b, u'=u_b', S=Σ_c k_bc k_b'c and W=Σ_c k_bc k_b'c v_c v_c^T, a real symmetric matrix. The preceding literal product identity and actual row orthogonality give
 u∧W u'−u'∧W u−S u∧u'=0,                      (1)
 u^T W u'−S<u,u'>=n/(n−1).                      (2)
The same statements hold with B and C interchanged by full column unitarity. Reversing the orientation of every edge changes neither the product nor these identities.

The individual zero-sum bivector row/column identities become
 Σ_c k_bc v_c = μ_b u_b,    Σ_b k_bc u_b = λ_c v_c,               (3)
because a wedge of two vectors is zero iff they are dependent. Dot with the unit vertex vector to see μ_b=Σ_c k_bc x_bc, λ_c=Σ_b k_bc x_bc.

## 3. Every vertex family spans five, not four

Every vertex family spans at least four: full row support five says span(u_b,{v_c}) has dimension five, and likewise for all color pairs. A family of five lines spans at most five. Suppose C vertex span V_C has dimension four. Every u_b is outside V_C, since otherwise its row support would have dimension at most four. Equation (3) forces μ_b=0, and the five vectors v_c have a one-dimensional real relation space. Thus row k_b=α_b r for one fixed relation vector r and all α_b nonzero. All entries of r are nonzero (each actual k is nonzero).

Fix distinct rows b,b'. Divide (1) by α_b α_b' and let
 W0=Σ_c r_c² v_c v_c^T, S0=Σ r_c².
The first identity becomes
 u∧W0u'−u'∧W0u−S0 u∧u'=0.                     (4)
Project to Λ²(R^6/V_C): W0 maps into V_C, so the nonzero quotient vectors of u,u' are collinear. Choose t in V_C^⊥ in their quotient direction and write u=u0+a t, u'=u0'+b t with u0,u0'∈V_C and a,b nonzero. The t∧V_C component of (4), using W0 t=0, gives
 W0(a u0'−b u0)=S0(a u0'−b u0).
But W0 is positive definite on V_C, has rank four and trace S0, so its largest eigenvalue is strictly less than S0. Thus a u0'−b u0=0 and u,u' are proportional. Since unit, they differ only by sign. The unit-bivector norm conditions then give |α_b|=|α_b'|; the two spinor rows are identical up to one common sign. Their skew product sum is ±n I, not n/(n−1) I for n=5. Contradiction.

The same argument applies to any vertex family by relabeling. Therefore all three vertex families span five. For each b full row support of the BC planes implies u_b lies in the five-space V_C; likewise the third-family vertices w_d. Hence all vertex vectors lie in one common real five-space, and every vertex family is an actual basis of it. This common quaternionic Spin(5) reduction was deduced, not assumed.

## 4. A rigidity theorem for the scalar components

Now B and C are bases of the common five-space. For each b, μ_b in (3) is nonzero: else a nonzero row k would be a relation among the basis vectors v_c. Likewise λ_c≠0. Write K=(k_bc), M=diag(μ_b), Λ=diag(λ_c). Equation (3) gives
 V K^T = U M, U K = V Λ,
so K is invertible.

Fix any distinct b,b'. The first part (1) implies W maps each of u=u_b and u'=u_b' into their common two-plane L. Indeed the component of u∧W u'−u'∧W u in L∧L^⊥ is zero, and u,u' independent; hence both perpendicular components of W u and W u' vanish. Use the basis V and the two coordinate vectors of u,u' given by (3). The statement W u∈span(u,u') means that there are reals a,b independent of c with
 k_bc k_b'c x_bc = a k_bc + b k_b'c.
Dividing by k_b'c, which never vanishes, gives
 R_bc := k_bc x_bc = a (k_bc/k_b'c)+b.            (5)
Similarly
 R_b'c = a' (k_b'c/k_bc)+b'.                     (6)
The coefficients here may depend on the ordered pair of row labels but not on c. No assumption on their signs is made.

Suppose R_b is nonconstant for some row b. For every b'≠b, equation (5) then has a≠0. Put z_c=R_bc. Solving (5) gives k_b'c = a k_bc/(z_c−b), where the denominator cannot vanish because k is finite and nonzero. Equation (6) then gives the actual dot-product row
 x_b'c = R_b'c/k_b'c
        = [a'a+b'(z_c−b)]/(a k_bc).
Thus for every b'≠b the vector (x_b'c)_c belongs to the **same two-dimensional real span** of the vectors (1/k_bc)_c and (z_c/k_bc)_c. The row b itself is z_c/k_bc, also in this span. Consequently the whole matrix X=(<u_b,v_c>)=U^T V has rank at most two. But U,V are bases of the common five-space, so rank X=5. Contradiction.

Therefore every row of R is constant. The same argument using column orthogonality gives every column constant. Thus all R_bc equal one real number r. It follows from k²(1−x²)=1 that
 k_bc²=1+R_bc²=1+r²=:a²,
so K=a E for a real ±1 sign matrix E. Equation (3) yields μ_b=λ_c= n r, since every scalar component equals r. They are nonzero. Then V K^T K= n r U K= (n r)² V, and because V is a basis, K^T K=(nr)² I. Dividing by a², the diagonal gives exactly E^T E=n I. No real sign matrix of odd order n can have two orthogonal columns: their dot product is a sum of n odd many ±1, hence nonzero. At n=5 this is the final contradiction.

Thus the actual scalar-local-profile, full-support-five anchored 4-UM branch is completely excluded. No generic choice of vertex orientations, sign pattern or relation was used beyond the two stated branch hypotheses.
