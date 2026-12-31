# Scalar-commuting Fourier measurement no-go for nonbinary higher-order unbiasedness

## Exact statement and scope

This addresses a broad architecture class in the structural existence frontier named by Designolle–Farkas, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Section VI: no genuinely higher-order example with k>3 and n>2 is known. Consider finite-dimensional equal-rank n-outcome PVMs whose outcomes are characters of finite abelian groups G_i of order n. Their Fourier unitaries are U_i(g)=Σ_{χ∈Ĝ_i}χ(g)P_{i,χ}. Assume **scalar cross commutation**, i.e. U_i(g)U_j(h)=β_ij(g,h)U_j(h)U_i(g) for all g,h and all distinct settings. This includes ordinary qudit Weyl and qubit Pauli stabilizer PVMs, arbitrary ranks, arbitrary finite abelian group labels and any ambient tensor multiplicity. We do not assume the total subgroup labels are linearly independent. Scalar means complex scalar phase, not operator-valued commutator.

**Theorem.** Any algebraic k-UM in this architecture with k≥3 has n=2 or n=4. If k≥4, it has n=2. The bounds are sharp: binary arbitrary-order Clifford examples are prior, and an explicit four-outcome three-setting stabilizer PVM of rank two exists (an elementary representative consistent with the known four-outcome 3-UM). By the independently audited all-order algebraic/spectral equivalence, the same no-go applies to spectral k-UMs in this architecture. This does not rule out non-scalar-commuting k-UMs, and therefore does not settle unrestricted nonbinary higher-order existence or Conjecture 10 outside its triple slice. The proof gives an exact broad structural obstruction, not a new complete public open-problem KPI.

A separate exact consequence: a 3-UM with a pair whose actual dephased overlapping unitary blocks are a scalar abelian character-table Fourier matrix tensor the identity, with a label group having an element of order at least three is impossible at any multiplicity, even if the other cross Fourier commutators are not scalar. This excludes every ordinary cyclic Fourier pair with n≥3, including even orders, but not the Walsh case or every arbitrary-rank MUM pair.

Repository-first: protected source 4a291f0ebe78014532066b434dc7c54544b820d2 includes the all-order algebraic/spectral equivalence theorem and earlier scoped canonical H4 extension obstruction. No stabilizer/scalar-commuting higher-order classification file was found in that pin or the paired native pin. Primary literature targeted searches for k-fold unbiased measurement stabilizer, Pauli, Weyl, 4-UM obstruction returned the original paper and its known examples rather than this theorem. Priority is bounded.

## 1. Pairwise compression forces perfect bicharacters

Each U_i is a group representation. Consequently its scalar cross commutator β_ij is necessarily a unit-circle bicharacter (multiplicative in each argument), with β_ji(h,g)=overline{β_ij(g,h)}. For a fixed anchor outcome character χ, P=P_{i,χ}, and any product V of Fourier unitaries from other settings, suppose U_i(x)V=σ(x) V U_i(x) where σ is the product of the individual scalar bicharacters. Since U_i(x)P=χ(x)P, we obtain (1−σ(x))PVP=0 for all x. If σ is nontrivial, PVP=0. If σ is trivial, V commutes with every U_i(x), hence with P, and its compression to the nonzero P-range is a unitary; in particular PVP≠0.

For pairwise mutually unbiased projective measurements we have P P_{j,ψ} P=P/n for every ψ. Fourier-transform over ψ to obtain

    P U_j(h) P = δ_{h,0} P.

For h≠0 the compression is zero, so β_ij(·,h) cannot be trivial. Thus h↦β_ij(·,h) is an injective homomorphism G_j→Ĝ_i. Both finite groups have order n, so this is an isomorphism. Every cross bicharacter is perfect. We have used the actual operator compression relation, not merely unbiased traces.

## 2. Triple Fourier obstruction: only binary or four outcomes

By heredity any algebraic k-UM with k≥3 has the algebraic triple identities. For distinct settings i,j,k the anchor relation

    P(P_{j,ψ}P_{k,φ}+P_{k,φ}P_{j,ψ})P = 2P/n²

Fourier-transforms over ψ,φ to

    P(U_j(g)U_k(h)+U_k(h)U_j(g))P = 2 δ_{g,0}δ_{h,0} P.

For every g∈G_j there is a unique h=Tg∈G_k for which β_ij(·,g)β_ik(·,h)=1; the map T is a group isomorphism by the perfect pairings. If g≠0, then h≠0. The product U_j(g)U_k(Tg) commutes with the anchor group, so its compression is a nonzero unitary on the anchor range. Its reverse product is its scalar multiple β_jk(g,Tg)^{-1}. The Fourier-transformed triple equation forces

    q(g) := β_jk(g,Tg) = −1 for all g≠0.

Since β is bicharacter and T is a homomorphism, q(2g)=q(g)^4=1. Were 2g≠0, the preceding condition would make q(2g)=−1. Thus every g has order dividing two. All outcome groups are elementary abelian two-groups, isomorphic to F₂^m. Their bicharacters have values ±1. Write q(g)=(-1)^{Q(g)}, Q:F₂^m→F₂ a quadratic form (a bilinear expression evaluated on the diagonal). Then Q(g)=1 for every nonzero g. Its polarization

    B_Q(x,y) = Q(x+y)+Q(x)+Q(y)

is bilinear. For any linearly independent x,y the three arguments are nonzero, so B_Q(x,y)=1. If m≥3, choose independent e1,e2,e3. Bilinearity yields B_Q(e1,e2+e3)=B_Q(e1,e2)+B_Q(e1,e3)=0, whereas e1 and e2+e3 are independent and demand 1. Contradiction. Hence m≤2, giving n=2 or4 (n≥2). This also excludes odd-prime and higher-exponent Weyl systems without a separate field-prime hypothesis.

## 3. Fourth Fourier obstruction in the entire n=4 architecture

Suppose four settings with n=4 satisfy the algebraic fourth-order relations. Relabel each group's Fourier variables by F₂². Using the perfect pairings against anchor0, choose coordinates so β_0i(x,s)=(-1)^{x·s} for i=1,2,3. For 1≤i<j≤3 write β_ij(s,t)=(-1)^{sᵀM_ij t}. The triple obstruction at anchor0 applies with T=id (negative equals positive in F₂), hence sᵀM_ij s=1 for every nonzero s. Evaluating at the three nonzero two-vectors yields diagonal entries one and offdiagonal sum one. Thus each M_ij is exactly one of

    U=[[1,1],[0,1]],  L=[[1,0],[1,1]].

In particular M_ij+M_ijᵀ=J=[[0,1],[1,0]].

The anchor0 fourth-order equation Fourier-transforms over the other three outcomes: for all s,t,u with at least one nonzero,

    Σ_{π∈S3} P_0 U_{π(1)}(z_{π(1)})
                       U_{π(2)}(z_{π(2)})
                       U_{π(3)}(z_{π(3)}) P_0 = 0,

where z=(s,t,u). Choose distinct nonzero s,t and set u=s+t. Then all three are nonzero, distinct, and s+t+u=0, so the product U_1(s)U_2(t)U_3(u) commutes with every anchor Fourier unitary. Its compression is nonzero. Every permuted product is this same operator times the sign for its commutation inversions. If the three pairwise commutation bits are a,b,c, the scalar coefficient of the symmetrized product is

    1+(-1)^a+(-1)^c+(-1)^{a+b}+(-1)^{b+c}+(-1)^{a+b+c}.

The coefficient is zero exactly when the number a+b+c of anticommuting pairs is odd; when even it is 6 or ±2. This is a direct enumeration of the six permutations (exact finite replay checks all eight triples of bits).

For our chosen s,t,u, the commutation parity is

    p(s,t)=sᵀM_12 t + sᵀM_13 u + tᵀM_23 u ∈F₂.

Swap the first two nonzero labels (keep their assigned settings fixed, and u=s+t). Then

    p(s,t)+p(t,s)
      = sᵀ(M_12+M_12ᵀ)t + uᵀM_13u + uᵀM_23u
      = 1+1+1 = 1 in F₂.

The first term is one since distinct nonzero vectors in F₂² are independent and their alternating pairing J is one; the last two equal one by the triple constraints. Consequently one of the two legitimate Fourier coefficient choices has an even number of anticommuting pairs. Its symmetrized coefficient is nonzero, and its compressed operator is nonzero. This contradicts the actual fourth-order equation. No additional restriction on pairwise symplectic labels, ambient size, or rank is used.

Algebraic higher k implies the fourth-order relation by heredity/summing omitted outcomes; no nonbinary k≥4 survives in this scalar-commuting architecture. The prior general equivalence of algebraic and spectral conditions transfers the statement to spectral k-UMs.

## 4. Sharp four-outcome triple example in the same architecture

On three qubits use the following two commuting Hermitian Pauli generators for each setting (I is identity, X,Y,Z ordinary Pauli):

    setting0: ZII, IZI
    setting1: XII, IXI
    setting2: YIX, ZYZ.

Each group generated by its two commuting independent involutions has four characters, with rank-two joint projections P_{i,ε}=(I+ε_1 A_i)(I+ε_2 B_i)/4. The commutation pairing matrices from setting0 to 1 and 2 are I₂; from 1 to 2 they are U=[[1,1],[0,1]]. They are invertible, and the unique matched pair labels in the triple Fourier test give the anisotropic quadratic q(s)=sᵀU s=1 on every nonzero s, including the other two anchors (use U or Uᵀ, whose diagonal quadratic is identical). Thus every compression coefficient of the triple relation has the required value. The exact complementary replay expands these actual projections as rational Gaussian-integer Pauli combinations and verifies all idempotence, completeness, pair MUM, and three-anchor triple relations directly on the actual 8-dimensional operator algebra. This is an explicit stabilizer representative of the already known four-outcome 3-UM sector, not a claim of new first existence.

For binary arbitrary k the known anticommuting Clifford observables have scalar commutation −1 across settings and realize k-UMs; their existence was already explained by Designolle–Farkas for binary parameters. Thus the scalar-commuting architecture supports binary arbitrary k, nonbinary k=3 only at n=4, and no nonbinary k≥4.

## 5. Broader scalar abelian Fourier pair obstruction

Let A be any finite abelian group of order n. Assume an actual pair of MUMs can be normalized as coordinate P_a and Q_χ with range isometries having blocks χ(a) I_r/√n, for a∈A and χ∈Â. Suppose a third R is a 3-UM partner. Fix one R_c and write its isometry blocks E_a/√n. Pair MUM with P makes each E_a a unitary, with no restriction on the other pair's block commutators.

At any coordinate anchor a and Fourier outcome χ, the literal 3-UM identity multiplied by n² says

    Σ_{a'} [ χ(a−a') E_{a'}E_a* + χ(a'−a) E_a E_{a'}* ] = 2I.

The a'=a term is 2I. Character orthogonality (multiply by χ(d) and average over Â) isolates each nonzero offset d:

    E_{a+d}E_a* + E_a E_{a−d}* = 0   (d≠0).

Suppose A contains an element d of order at least three, so both d and 2d are nonzero. Define W_a=E_{a+d}E_a*. It is unitary, and the equation at offset d states W_a=−W_{a−d} for every a∈A. Consequently W_{a+d}=−W_a. Set D_a=E_{a+2d}E_a*=W_{a+d}W_a=−W_a². The relation for W implies D_{a+d}=D_a, and therefore D_{a−2d}=D_a. On the other hand, applying the very same Fourier equation at the nonzero offset 2d states D_a=−D_{a−2d}. It follows that D_a=0, contradicting unitarity.

Thus a scalar abelian Fourier pair in a triple must have an elementary abelian two-group label set. In particular no ordinary cyclic Fourier pair for n≥3 works, regardless of multiplicity, even for even n. This is a pair-level obstruction, requiring no scalar cross bicharacter assumption for the third measurement. It does not exclude Walsh pairs or triples with genuinely operator-valued blocks.

## 6. Evidence and boundaries

The companion replay checks: all eight commutation-bit symmetrization values, all allowed two-variable quadratic form matrices, all eight cross-matrix orientations for the k4 n4 anchor, parity flips and nonzero coefficient witnesses, the actual Pauli rank-two three-measurement construction, and exact quadratic-polarization controls, and finite signed recurrence checks for the pair-level obstruction on cyclic and mixed abelian groups. The analytic proof handles arbitrary finite abelian groups and ranks; finite controls merely replay its finite algebra. No unrestricted nonbinary 4-UM nonexistence, no new full public-problem KPI, and no full kernel formalization claimed.

Independent mathematical audit checked actual projector Fourier transforms, perfect bicharacters, finite group anisotropy and the fourth-cycle compression contradiction; the pair-level strengthening was independently derived and exact replay passed for the final version. This is a scoped architecture theorem, not an unrestricted higher-order existence settlement.
