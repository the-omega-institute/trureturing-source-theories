# Rank-four physical five-outcome 4-UM chart: Spin(6) plane incidence, conditional symplectic rows, and exact local completion

## Scope and prior

This is an exact structural reduction for the first open rank-specific case, (n,r)=(5,4) on C^20. It does **not** decide whether an actual quartet exists. The rank-two all-n proof (#2192) does not apply to rank four. Designolle–Farkas, arXiv:2609.20728v1, §VI, poses unrestricted nonbinary higher-order existence. Their Theorem 5 and Rupawalla (6 Nov 2026) exclude n=3 and n=4 at all ranks. Protected source #2012 proves all-order algebraic/spectral equivalence; #2157 proves balanced triangular phases and simultaneous SU(r) gauge for n≥5; #2047 proves local central Clifford structure and positive Gram determinant 1/(n−1); #2192 excludes rank two at every n>2. The Dreamer common-commutant argument is credited: rank four hypothetically irreducible, since a reducing projection has constant rank across all outcome subspaces, parity forces even rank and rank-two nonexistence excludes a nontrivial reduction. No inference of a common quaternionic or common real singular-mode chart at rank four.

The exterior-square representation SU(4)→SO(6), the isomorphism Spin(6)≅SU(4), and its Sp(2) stabilizer are classical. New application here is to the actual rank-four normalized overlap arrays, yielding each five-term row/column a simultaneous quaternionic structure with explicit full-support Lagrangian plane chart, while local four-setting compatibility is an exact two-branch-per-chiral-sector formula. It is not an announcement of a new public open-problem solution. Protected PR search for 'Spin6 bivector', 'conditioned fusion frame', and rank-four unbiasedness did not identify an existing matching reduction; bounded priority only.

## 1. Actual anchored arrays and conditional sums

Choose one outcome in setting A and gauge every outcome frame of settings B,C,D so that its normalized overlap with this anchor is I_4. For pair BC write U_bc=uI+i v A_bc, u=1/√n, v=√(1−1/n), and pairs BD,CD similarly B_bd,C_cd. By #2047 and #2157 the real-part condition is scalar, each A,B,C is a balanced selfadjoint involution, and every normalized block is in SU(4). The actual full transition matrix between bases is T_BC=(1/√n)U_bc blockwise. The row/column sums of A_bc are zero: completeness and the positive anchor overlaps give T_BC(e⊗I)=e⊗I and the same for its adjoint, e=n^(-1/2)1. Likewise B,C. On the centered outcome space, each skew block matrix i v H/√n is unitary, and the three actual centered transitions compose.

For any physical selected b,c,d set A=A_bc, B=B_bd, C=C_cd. The anchored fourth-order identity and remaining triangle are exactly
  {A,B}+{B,C}−{A,C}=0,
  i(ACB−BCA)/2=γ I, γ=u/v=1/√(n−1).
As proved in protected #2047, each pair anticommutator commutes with the entire local triple; its simultaneous central fibers have positive three-generator Clifford Gram determinant γ². Every local fiber is a sum of 2-dimensional irreducible Pauli representations with the common fixed chirality. Rank four hence has either one profile with multiplicity two, or two profiles of complex dimension two.

## 2. Literal Spin(6) simple-plane representation

Let E=C^4 with its Hermitian inner product and unit complex volume form. On Λ² E define the conjugate-linear Hodge star by *e12=e34, *e13=−e24, *e14=e23 and the reverse partners, extended conjugate-linearly. It is an isometric involution. Its fixed real subspace V has dimension six, the complexification of V is all Λ² E, and SU(4) acts on V preserving its real inner product by exterior square. The image lies in SO(6) since SU(4) is connected. Its derivative dρ is a real Lie homomorphism su(4)→so(V). It is injective: diagonalize any skew Hermitian X with eigenvalues iθ_i, sum θ_i=0; the induced derivative on Λ²E has eigenvalues i(θ_i+θ_j) for i<j. If all vanish, θ_i=0. Both real Lie algebras have dimension 15, so it is an isomorphism; the connected compact image has full Lie dimension and equals SO(6).

For any balanced Hermitian involution H on E put
  L(H)= (1/2)dρ(iH).
The complex spectrum is i,−i,0,0,0,0, since iH has two +i and two −i eigenvalues. L(H) is a real skew-symmetric unit rotation generator on one oriented two-dimensional plane and vanishes on its orthogonal complement. Thus identify it with a real unit decomposable bivector p∧q (choose any consistent convention between skew maps and bivectors). In particular, this identification is linear in H, not a separate gauge for each edge. The actual normalized overlap exp(θ iH), cosθ=u, sinθ=v, acts by exp(2θL(H)) on V: a simple rotation of angle 2θ. At n=5, cos(2θ)=−3/5 and sin(2θ)=4/5 exactly.

For every local triple A,B,C of §1, there is an orthogonal decomposition E=E1⊕E2 into two complex 2-dimensional local Clifford modules (choose any splitting if identical profile). All iA,iB,iC are traceless on each module. Thus they lie in su(E1)⊕su(E2). Under Λ²E=Λ²E1⊕(E1⊗E2)⊕Λ²E2, the exterior lines are fixed by SU(E1)×SU(E2). Their sum is Hodge-stable and has real fixed dimension two. Hence the three physical oriented planes L(A),L(B),L(C) lie in one real 4-dimensional subspace of V. This need not be the same subspace for a different b,c,d. It is a direct consequence of the actual fourth-order relation plus rank four, not an assumption that global H matrices have scalar anticommutators.

## 3. Exact five-term row/column symplectic rigidity

Fix a row or column of any of A,B,C in §1 at n=5. Its five unit bivectors b_i satisfy Σ_i b_i=0. Write b_i=x_i∧y_i where x_i,y_i are orthonormal spanning its actual plane. Let M=[x_1 y_1 ... x_5 y_5] be a real 6×10 matrix and J the direct sum of five standard nondegenerate alternating 2×2 matrices (the sign convention is irrelevant here). Then M J M^T=0. Thus the image of M^T is isotropic in the symplectic ten-space. Since a nondegenerate alternating form gives dim U+dim U^⊥=10, inclusion U⊂U^⊥ implies dim U≤5. Consequently
  dim span(P_1,...,P_5) = rank M ≤5.
Every such actual row/column therefore fixes a common nonzero real vector in V under all five normalized overlap rotations.

This means more than each block individually being balanced. A real unit vector v∈V is carried by some SU(4) exterior-square action to v0=(e12+e34)/√2 by surjectivity above. The stabilizer of v0 in SU(4) is precisely the unitary group preserving the nondegenerate skew form J0=diag([[0,1],[-1,0]],[[0,1],[-1,0]]). Indeed exterior-square invariance is exactly U J0 U^T=J0. For unitary U this is equivalent to U J0=J0 bar U, i.e. commutation with the antiunitary J0 K, whose square is −I. Transport back to v. Each five-term row/column thus has a **single common Kramers antiunitary** and all five overlap blocks lie in one conjugate Sp(2) subgroup. At support dimension five this fixed real line is unique; its antipode gives the same stabilizer. At support dimension≤4 the fixed space has dimension≥2, and its pointwise stabilizer in SO(6) lies in SO(4); in the spinor representation the row/column lies in SU(2)×SU(2), reducing into two rank-two blocks. These statements are conditional on the chosen row/column only: no globally common stabilizer or common en-bloc gauge has been proved.

## 4. Full support five: exact Lagrangian graph chart, including nonminimal relations

Suppose a row/column attains support dimension five, and identify its support W with R^5. The rowspace L=im M^T is then Lagrangian. For any subset I of its five oriented plane labels let W_I⊂R^{10} be the direct sum of their symplectic coordinate planes. The rank d_I of the projection L→W_I is the dimension of the span of the physical planes with labels I. As L=L^⊥ (symplectic orthogonal), the orthogonal complement inside W_I of this projection is L∩W_I: a vector in W_I pairs with L exactly as with its W_I projection. Thus dim(L∩W_I)=2|I|−d_I. It is isotropic in W_I, so d_I≥|I|.

It follows that one can choose one independent real vector from each physical plane. For completeness, the standard linear Hall lemma has this short proof by induction on the number of subspaces. If a nonempty proper subset has dimension of its span equal to its cardinality, apply induction to that subset, then quotient by its span; the remaining subset dimension condition follows by adjoining the tight subset. If no nonempty proper subset is tight, choose any nonzero vector in the last subspace and quotient by its line. Every subset of the remaining subspaces had dimension at least its cardinality plus one before quotient, hence retains the required inequalities. Apply induction. The one-subspace case is immediate.

Choose these vectors x_i as a basis of W and choose y_i in each plane so that its actual bivector remains x_i∧y_i (rescale within that plane; no change of b_i). Write y_i=Σ_j s_{ji}x_j. The equation Σ_i b_i=0 is equivalent to s_{ji}=s_{ij}, since x_i∧x_j form a basis of Λ²W. Diagonal s entries are immaterial. Hence every full-support row/column has an exact weighted symmetric graph representation
  b_i= Σ_{j≠i} s_{ij} x_i∧x_j.
A linear combination Σ_i α_i b_i has bivector coefficient skew matrix K_{ij}=s_{ij}(α_i−α_j). It vanishes iff α is constant on each connected component of the graph of nonzero s_ij. The space of all row linear dependencies therefore has dimension equal to the number of connected components, without a genericity assumption. If the only relation is Σ_i b_i=0, that graph is connected; conversely. For any coefficients α the combination is decomposable (or zero) iff rank K≤2, equivalently all 4×4 Pfaffians vanish, e.g. for every i<j<k<l,
  s_ij s_kl(α_i−α_j)(α_k−α_l)
  −s_ik s_jl(α_i−α_k)(α_j−α_l)
  +s_il s_jk(α_i−α_l)(α_j−α_k)=0.
Necessity and sufficiency follow from the elementary skew-form normal form over R (a rank 2 alternating form is the wedge of two linear forms, and rank≥4 has a nonzero 4×4 principal Pfaffian). This is an exact finite chart for the exceptional linear dependence and decomposable combinations in the first admissible five-outcome row, not a numerical dimension count.

## 5. Exact local completion, including the scalar and degenerate profile

An independent useful reduction of §1 holds at every even r, and has at most four branches in the nonscalar rank-four case. Fix A,B selfadjoint involutions, and put P=(A+B)/2, Q=(A−B)/2, R=Q². Then P,Q anticommute, P²=I−R. We require 0<R<I; this is necessary for every actual local triple by positive Gram determinant (if P or Q has kernel, on that space A=−B or A=B, so degenerate Gram). The two inequalities imply P,Q invertible. R commutes both.

The first identity in §1 is equivalent to {Q,C}=I−2R. Put F=(1/2)Q^(-1)−Q and Y=C−F. Then {Q,Y}=0, so Y commutes R. The oriented exterior-triple expression is
  (ACB−BCA)/2 = QCP−PCQ = [Y,P] Q,
because FQ=(1/2)I−R commutes P and QY=−YQ. Therefore the second identity in §1 is equivalent to [Y,P]=−iγ Q^(-1).

Conjugation by P is an involution on the commutant of R (P²=I−R). Split Y into its commuting and anticommuting parts under that conjugation. The latter is uniquely Y_perp=−(iγ/2) Q^(-1)P^(-1), since [Y,P]=2Y_perp P. The former is PT, where T is Hermitian and commutes P,Q (hence R): Y_parallel is Hermitian, commutes P, anticommutes Q, and multiplication by P^(-1) gives these properties. Thus every local completion has the exact formula
  C = (1/2)Q^(-1)−Q + PT − (iγ/2) Q^(-1)P^(-1).
All three summands are selfadjoint and pairwise anticommuting. Squaring gives
  C² = (1/(4R)−I+R) + (I−R)T² + γ²/(4R(I−R)).
Consequently C is an involution iff
  T² = Φ_γ(R)
      = [4R³−12R²+9R−(1+γ²)I] / [4R(I−R)²].
The quotient means multiplication by the invertible commuting denominator. Conversely, every Hermitian T commuting P,Q and satisfying T²=Φ_γ(R) gives a Hermitian involution C satisfying both literal identities of §1 by reversing the calculations. Thus no free branch is omitted. Each such C is balanced on each rank-two module (the three terms are linear combinations of three Pauli axes, with no identity part). This is equivalence of the local operator identities; it does not on its own construct a whole actual PVM quartet.

At r=4 normalize P by (I−R)^(-1/2) and Q by R^(-1/2); these are two anticommuting Hermitian involutions. A simultaneous unitary identification E=C²⊗C² makes them σ_x⊗I, σ_z⊗I (choose orthonormal basis of Q-positive space and transport by P). Their commutant is I⊗M₂(C). Thus R=I⊗R0 and T=I⊗T0, with T0 Hermitian commuting R0 and T0²=Φ_γ(R0). At n=5, γ²=1/4, giving the exact polynomial numerator 4r³−12r²+9r−5/4. Feasibility requires both eigenvalues of R0 lie in (0,1) with nonnegative numerator. If they are distinct, T0 is diagonal in this eigenbasis, each entry uniquely 0 at a zero numerator or independently ±√Φ_γ(r_i): at most four local completions. If R0=rI, at Φ=0 the completion is unique; if Φ>0 all possibilities are T0=√Φ times a Hermitian involution, namely ±I or a balanced two-dimensional involution (Bloch sphere). This proves the full local branching statement including equality and scalar degeneracies. It does not assume the two local profiles are equal, nor does it assert that distinct b,c,d share a single multiplicity basis.

The actual C_cd is moreover fixed by the centered block-unitary composition (so it must land in one of these exact local branches for **every** b, not just one individually chosen local chart). The open global step is to enforce this simultaneous compatibility and the remaining four A outcomes on the n=5 chart, or prove an obstruction without a genericity assumption. No numerical near-solution is presented as a physical representative.

## 6. Evidence and limits

The companion exact replay verifies the explicit Hodge real basis and spin matrices, the stabilizer for the literal reference Kramers form, the Lagrangian row graph identity and Pfaffian criterion on exact rational panels, and the local completion polynomial and orientation on explicit matrix-valued Pauli examples. It is not an exhaustive numerical search. The strong new task restriction is the span≤5 and row/column symplectic structure at n=5; the local rank-four completion formula and full-support plane chart preserve all branches. No full rank-four five-outcome nonexistence or construction is yet proved; rank-two classification and higher-order equivalence are only cited dependencies. These reductions should be used as exact filters in the next actual proof search.
