# All finite Weyl-stabilizer tuples: no nonbinary order ≥4 and no 3-UM beyond four outcomes

This is a separate structural companion to the scalar-pair obstruction. It deals with finite-dimensional projective measurements obtained from finite abelian isotropic subgroups of one unitary error-basis/Weyl representation. It does not assume the scalar Walsh-pair condition, and it does not settle arbitrary high-rank non-stabilizer PVM existence. The primary higher-order open regime is Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Definition 1 Eq.4 and Section VI; their Theorem 7 Clifford construction is not in general a tuple of Weyl-stabilizer PVMs of the specific kind considered here. Their binary higher-order Clifford existence is credited.

## 1. Setup and exact group characters

Let the Weyl labels form a finite abelian group V written additively. Let W_x be a projective unitary representation with commutator bicharacter b: W_x W_y=b(x,y)W_y W_x. The measurement PVM for an isotropic subgroup L≤V is the simultaneous character measurement of its commuting Weyl generators, choosing scalar phase conventions to make its restriction an ordinary unitary representation. Thus the n=|L| outcome projectors are P_a=(1/n)Σ_{x∈L} conjugate(a(x)) W_x for all group characters a, and Σ_a a(x)P_a=W_x. We consider actual nonzero equal-rank PVMs; any pair in an algebraic k-UM has this property by heredity. Scalar phase conventions do not alter commutators. The usual finite Pauli/stabilizer measurements on qudits are included.

If L_i,L_j are an unbiased pair, restriction of b to them is a perfect pairing: if nonzero x∈L_j commutes with all of L_i, then W_x commutes with each P_{i,a}; whence P_{i,a} W_x P_{i,a}=W_x P_{i,a}≠0. But Fourier-transforming P_{i,a}P_{j,b}P_{i,a}=P_{i,a}/n over b gives zero for x≠0. Contradiction. Thus the pairing is injective from L_j into the character group of L_i, and bijective since their orders coincide. The identical reasoning works with i,j exchanged.

Fix an anchor setting i. For each other setting j, identify L_j with a common finite abelian group G=dual(L_i) by x↦b(·,x)|_{L_i}. For x∈G write x_j for its unique lift in L_j. Each pair j,k induces bicharacter β_jk(x,y)=b(x_j,y_k).

## 2. Necessary triple condition and exponent-two reduction

Take the literal 3-UM relation at any fixed anchor outcome P of setting i:
    P(Q_b R_c+R_c Q_b)P=2P/n².
For nonzero x,y in G, independent outcome Fourier transforms over b,c give
    P(W_{x_j}W_{y_k}+W_{y_k}W_{x_j})P=0.
When y=−x, both ordered products commute with all L_i and with P; their compression is a nonzero unitary on ran(P) times the scalar commutator factor. Therefore
    β_jk(x,−x)=−1 for every x≠0,
equivalently β_jk(x,x)=−1. If 2x were nonzero, then β_jk(2x,2x)=β_jk(x,x)^4=1, contradiction. Consequently every x has order dividing two. Thus G≅F₂^s, n=2^s, and β_jk(x,y)=(-1)^{B_jk(x,y)} for a bilinear form B_jk over F₂. This rules out every odd-order or higher-exponent Weyl-stabilizer 3-UM, regardless of ambient dimension.

The necessary condition is B_jk(x,x)=1 for every nonzero x. If s≥3, choose three independent vectors e_1,e_2,e_3. The diagonal values are all 1, and for distinct a,b the value at e_a+e_b gives B(e_a,e_b)+B(e_b,e_a)=1. Evaluating at e_1+e_2+e_3 then gives 3+3=0 over F₂, contradicting its prescribed value 1. Hence only n=2 or n=4 can occur for a stabilizer 3-UM. This is a universal exclusion over all finite Weyl label groups, not an assertion that every n=4 tuple is valid.

## 3. Fourfold obstruction at n=4

Suppose a nonbinary fourfold tuple exists in this stabilizer class. By the preceding result n=4 and G=F₂². Fix an anchor i and denote the three other settings by j=1,2,3. Choose any distinct nonzero x,y∈G, and z=x+y, so x,y,z are exactly the three nonzero labels. Fourier-transform Eq.4 over the three other outcomes: the RHS is zero and the left is the compressed sum of six permutations of W_{x_1},W_{y_2},W_{z_3}. Their total label has zero pairing with L_i, so any ordered product commutes with the anchor projection and is nonzero on its range. The six products differ from one fixed product by adjacent swaps, each contributing the pairwise commutator sign independently. Write a,b,c∈{0,1} for the three cross B values. Directly, the sum of six signs is 6 if a=b=c=0, zero for odd a+b+c by reversal pairing, and ±2 when exactly two bits are 1 (check the three cases; no zero). Thus fourfold Eq.4 requires
    B_12(x,y)+B_13(x,z)+B_23(y,z)=1 (in F₂).
The same requirement for the chosen labels y,x,z is
    B_12(y,x)+B_13(y,z)+B_23(x,z)=1.
Adding gives
    B_12(x,y)+B_12(y,x)+B_13(z,z)+B_23(z,z)=0.
The first two sum to 1 from the triple condition applied to x,y,z=x+y, and each remaining diagonal is 1. The left equals 1, contradiction. No finite rank, irreducibility or small ambient dimension assumption has been used other than the actual nonzero PVM.

Therefore every Weyl-stabilizer algebraic k-UM with k≥4 is binary. Protected all-order algebraic/spectral equivalence #2012 transfers the statement to spectral k-UMs. For n=2, Clifford/Pauli anticommuting families are standard known examples of arbitrary k with sufficient qubits. For n=4, k=3 remains possible and this argument does not classify all such stabilizer triples.

## 4. Scope and novelty

This gives a complete structural no-go for the entire natural finite Weyl-stabilizer approach to the genuinely nonbinary k>3 regime, including any number of qubits and arbitrary ancillary multiplicity. It is distinct from the scalar-pair theorem and does not imply that a 4-UM containing no scalar pair must be non-Weyl by the scalar theorem alone. No claim that arbitrary MUMs are stabilizer PVMs, that all nonbinary 4-UMs are excluded, or that Conjecture 10 is resolved. Any priority statement remains bounded until independent literature search specific to stabilizer higher-order unbiasedness; do not count as full public case solution yet.

## 5. Classification and actual unique nonbinary stabilizer triple core

The preceding obstruction is sharp within the stabilizer class. For n=4,k=3, fix anchor L0 and identify L1,L2 with F₂² by their perfect pairings with L0. The cross B matrix has two diagonal entries 1 and off-diagonal sum 1. Hence it is M=[[1,0],[1,1]] or M^T, equivalent by simultaneously swapping the two coordinates of L1,L2 and their dual coordinates in L0. The total 6-generator alternating Gram is
    [[0,I,I],[I,0,M],[I,M^T,0]].
It is nonsingular: a kernel vector (x,y,z) has y=z, x=Mz and (M+M^T)z=0, while M+M^T=[[0,1],[1,0]] is nonsingular. Consequently the six labels are independent and span an elementary-2 nondegenerate symplectic subgroup of V. Its projective unitary algebra is the usual 3-qubit Pauli algebra M_8(C): choose a symplectic Darboux basis, multiply by phases to make the six generating unitaries Hermitian involutions, and use the three independent anticommuting X/Z pairs. One explicit proof is to simultaneously diagonalize the three commuting Z's; the three X's permute their eight joint eigenspaces transitively and unitarily, and choosing a basis in one yields the canonical tensor representation. Every finite-dimensional representation is therefore a standard 3-qubit algebra tensored with identical spectator identity. The same argument maps any two triples with that Gram (and harmless phase changes absorbed by outcome relabeling) into one another. For ordinary qubit Pauli subgroups, this is also ambient Clifford equivalence by symplectic extension. No assumption about irreducibility, overall number of qubits, or ambient direct-sum rank is used.

An explicit core on three qubits is
    L0=<Z1,Z2>, L1=<X1,X2>, L2=<Y1 Z2 X3, Y2 Z3>.
The L2 generators commute because the two local anticommutation signs cancel. Their labels have the required Gram, and each pair is perfectly paired, hence is a MUM by direct Fourier evaluation: all nonzero relative Weyl terms in a compressed other outcome vanish because they fail to commute with some anchor generator. The anisotropic cross bilinear condition M gives the literal triple relation at L0, also by independent outcome Fourier. For completeness, this anchor relation implies the other two at a selected triple when pairwise MUMs hold: the normalized cross-overlap isometries U_pq are unitary matrices; cyclic products U_pq U_qr U_rp and U_qr U_rp U_pq are unitarily conjugate by U_pq, so their Hermitian sums have the same scalar identity. The factor n^-3/2 in the three projected cycles is common. Thus this is a genuine 3-UM. It is in the known four-outcome rank-two existence regime of Designolle–Farkas Theorem 7, not another novel existence KPI.

Together: for any finite Weyl-stabilizer tuple of order k≥3, n=2 is the known binary Clifford regime; the sole additional outcome/order pair is (k,n)=(3,4), and its entire stabilizer core is the unique 3-qubit triple above, with arbitrary spectator multiplicity. For k≥4 there is no nonbinary stabilizer example. Arbitrary projective PVM classification remains open.

Bounded priority lookup 2027-01-02 included exact searches for '4-UM stabilizer', 'k-fold unbiased stabilizer Pauli higher rank no-go', and 'higher-order unbiased Weyl stabilizer measurements'; results pointed back to primary Designolle–Farkas and protected StructuralCore, with no matching finite Weyl-stabilizer obstruction/classification located. This is bounded search not a claim of exhaustive priority.

Exact replay `jan02-fourfold-stabilizer-replay.py` completed PASS: all 8 six-permutation Pauli sign patterns, 8 full eight-generator symplectic Gram cases, 1,536 actual anchor triple checks, 192 four-cycle Fourier coefficients including 512 literal selected cycle evaluations, all 512 bilinear forms on F₂³, and actual irreducible three-qubit core 96 ordered pair and 192 anchored triple identities. Sparse actual Pauli algebra over exact rationals and Gaussian rational coefficients, not a numerical rank search.
