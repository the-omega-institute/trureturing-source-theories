# Four-fold unbiased measurements: no finite-rank scalar four-outcome pair, and infinite Walsh–Clifford extension obstruction

## Scope and primary dependencies

Designolle–Farkas, *k-fold unbiased measurements and maximal incompatibility*, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Definition 1 Eq.4, Theorem 3, Eq.9, Theorem 7 and Section VI. Section VI explicitly leaves genuinely nonbinary k>3 existence open. Their known (4,3)-UM does not satisfy fourfold Eq.4. Protected source #2012 establishes all-order algebraic/spectral equivalence; #2039 establishes the complete triple-setting slice of Conjecture 10, not physical higher-fold existence. These are credited, not re-proved. Bounded org PR searches for "fourfold unbiased", "4-UM", "Designolle Farkas" and public arXiv/Hexagon/aiXiv searches found no matching scalar-pair extension no-go. The 4-UM problem for general non-scalar MUM pairs is **not** solved. No separate first-solved conjecture KPI is asserted at this scoped stage.

**Theorem A.** There is no four-outcome algebraic 4-UM of any nonzero finite common rank that contains a pair equivalent to the scalar real Walsh Hadamard pair. The other two measurements are completely arbitrary actual projective measurements. In particular the known rank-two scalar Walsh example of (4,3)-UM cannot have fourth-order unbiasedness in this or an alternative fourth PVM. More generally no scalar complex four-outcome Hadamard pair can occur in such a tuple (Theorem B). By protected algebraic/spectral equivalence these statements also apply to spectral 4-UMs.

**Theorem C.** Every common-Walsh Hadamard–Clifford triple of Theorem 7 with n=2^m≥4 outcomes, any admissible finite rank and arbitrary Clifford multiplicities, admits no fourth projective measurement extending it to a 4-UM. Here the two scalar Hadamard character tables are the same up to the compatible row labels. The fourth measurement is not assumed to be a row-twist Hadamard, Pauli, quaternionic or any specific rank beyond the forced common rank. This excludes an entire natural infinite construction route, not all higher-order UM existence.

## 1. Literal actual isometries (n=4)

Let the row labels be the group G=F₂², written 0,1,2,3 with xor. At a hypothetical scalar Walsh pair P,Q, fix their gauges so outcome P_a is the coordinate subspace and Q_b is the isometry with row blocks χ_b(a)I/2, where χ_b:G→{±1} are the four Walsh characters. This is exactly what scalar Walsh pair means, not a classification of arbitrary MUM pairs. Fix any outcome R_c and S_d of the two remaining PVMs. Mutual unbiasedness to P gives isometries with row blocks E_a/2 and F_a/2, respectively, each E_a,F_a unitary. Right gauges independently set E_0=F_0=I. This uses only the actual pairwise MUM relations, as in Designolle–Farkas Eq.37.

At P_a the 3-UM relation involving Q_b,R_c has diagonal compression (after multiplying by n²=16)
    Σ_j χ_b(a+j)(E_j E_a*+E_a E_j*)=2I.
Walsh character independence gives E_j E_a* skew-adjoint for j≠a. Likewise F_j F_a*. Hence E_i,F_i for i=1,2,3 are skew unitaries, square to −I, and each triple anticommutes pairwise. Write C=E_1E_2E_3 and D=F_1F_2F_3. Each is a self-adjoint involution central in its own Clifford triple. For a permutation (u,v,w) of (1,2,3), ε is its parity, so E_uE_v=−ε C E_w, E_uE_w=+ε C E_v, and the analogous F formulas.

At P_0 the 3-UM relation for R_c,S_d gives Z+Z*=2I where Z=Σ_a E_a* F_a=I−A and A=Σ_{i=1}³ E_iF_i. Thus A*=-A. Their MUM condition gives Z*Z=4I, hence A²=−3I. All these refer to the fixed but arbitrary c,d.

## 2. Actual four-cycle P-anchor Fourier coefficient

For selected Q_b and the fixed R,S, the P_0 compression of the sum of six four-cycles, times n³=64, is H(T_1+T_2+T_3) where H(X)=X+X*, and
    T_1=Σ_{j,k} χ_b(j) E_j E_k* F_k,
    T_2=Σ_{j,k} χ_b(j) F_j F_k* E_k,
    T_3=Σ_{j,k} χ_b(j+k) E_j*F_k .
These are the three oriented cycles QRS, QSR, RQS; the other three are literal adjoints. Eq.4 gives a constant 6I. Taking the nonzero frequency u, the terms with repeated row labels are skew-adjoint and drop. For {u,v,w}={1,2,3}, set X=E_v F_w, Y=E_w F_v. The frequency u coefficient is exactly
    L_ε(X)+L_{−ε}(Y)=0,
where the real-linear map is
    L_ε(X)=ε(−CX−X*C+DX*+XD)−(X+X*).
Indeed, T_1 has nonrepeat terms −E_u E_v F_v=+ε C Y and −E_u E_w F_w=−ε C X. T_2 gives +ε D X*−ε D Y*; T_3 gives −X−Y. Taking H produces the formula.

The same coefficient at another P anchor a is computed after relabeling rows by xor a and right-gauging the selected R,S columns:
    E'_i=E_{a+i} E_a*, F'_i=F_{a+i}F_a*.
The Q_b column changes only by its overall sign χ_b(a), which has no effect on the projector. The chirality products C,D are unchanged by these gauges. For a=v the new (X,Y) is −ε(XD,CY); for a=w it is +ε(CX,YD); for a=u it is −(CXD,CYD). These identities follow directly from the two Clifford product formulas above; for example at a=v, E'_v=−E_v, F'_w=+ε D F_w, E'_w=+ε C E_w, F'_v=−F_v. Their products give the displayed signs. At a=v the three transformed E generators indexed (u,v,w) have prefactors (−ε C,−1,+ε C), whose product is 1, so chirality is unchanged; the other anchors follow cyclically. Consequently all four paired equations hold:
    Lε(X)+L−ε(Y)=0,
    Lε(XD)+L−ε(CY)=0,
    Lε(CX)+L−ε(YD)=0,
    Lε(CXD)+L−ε(CYD)=0.

No assumption C,D commute with each other is needed. For c0,d0∈{±1} put X_cd=(I+c0 C)X(I+d0 D)/4 and Y_dc=(I+d0 C)Y(I+c0 D)/4. The combination of the four equations with weights 1,d0,c0,c0d0 divided by four gives Lε(X_cd)+L−ε(Y_dc)=0. Since C X_cd=c0 X_cd and X_cd D=d0 X_cd, and likewise for the paired Y with signs reversed, both L expressions are their Hermitian parts times exactly the same scalar ε(d0−c0)−1, which is one of −3,−1,1 and never zero. Hence H(X_cd)+H(Y_dc)=0. Sum signs to obtain
    {E_v,F_w}+{E_w,F_v}=0  for v≠w.
This is a mixed symmetric Clifford relation for every fixed actual R outcome and S outcome, not just standard twists.

## 3. Q-anchor exact cycle normalization and global intertwiner

For a selected Q_b let e=Σ_i χ_b(i) E_i and f=Σ_i χ_b(i) F_i over i=1,2,3. The individual Clifford triples imply e²=f²=−3I, e*,f*=−e,−f. The off-diagonal mixed symmetric relation from §2 and diagonal sum H(A)=0 imply {e,f}=0.

The actual overlap matrices in this chart are V_Q*V_R=(I+e)/4, V_Q*V_S=(I+f)/4, V_R*V_S=Z/4 with Z=I−A; the overlaps with P0 are I/2. Compress the six four-cycles to Q_b, multiply by 64, and group adjoint pairs. They give precisely
    H[ Z(1−f)+(1+e)Z+(1+e)(1−f) ]
    = 6I+K,
where K={A,f}−{e,A}−{e,f}. The fourfold relation yields K=0, so {A,f}={A,e}. The 3-UM relation for Q,R,S at Q_b uses the three overlaps with denominator 4³=64, not denominator 4². Thus it says
    H[(1+e)(1−A)(1−f)] = 8I.
Expanding the left gives 2I+K+eAf−fAe. Hence eAf−fAe=6I. This normalization is essential; the erroneous zero cubic relation is not used.

Write g=e−f, h=e+f; then g²=h²=−6I, {g,h}=0, {A,g}=0. Using {A,e}={A,f}, direct multiplication gives
    eAf−fAe = g(Ah−hA)/2.
Since the left equals 6I, [A,h]=−2g. Therefore
    A e−f A=([A,h]+{A,g})/2=−g=f−e.
So (I+A)e=f(I+A). Walsh Fourier yields the individual intertwining
    (I+A)E_i=F_i(I+A).
Put W=I+A; W*=Z=I−A, W*W=4I. Taking adjoints of the last identity gives E_i Z=Z F_i. Since actual overlap V_Rc*V_Sd=Z/4, this holds for every c,d.

Now restore outcome superscripts. Define global skew unitaries
    T_i = Σ_c V_Rc E_i^c V_Rc*.
Because the R outcomes form a complete orthogonal PVM, they anticommute and square to −I. The intertwining across every c,d and completeness proves
    T_i = Σ_d V_Sd F_i^d V_Sd*.
Indeed multiply each E_i^c (V_Rc*V_Sd)=(V_Rc*V_Sd)F_i^d on left by V_Rc and right by V_Sd*, sum both indices. This is an identity of actual operators.

## 4. Shared chirality on the row fibre, not an assumed scalar

Let J_a be the canonical P row isometry. The block equation
    J_a* T_i J_0=(1/4)Σ_c E_a^c E_i^c=−δ_ai I
follows from the row orthogonality of the square unitary with columns V_Rc, using E_0^c=I and E_i^{c*}=−E_i^c. Therefore T_i J_0=−J_i. For distinct i,j, the vector subspace T_iT_j ran J_0 is orthogonal to ran J_0, ran J_i, ran J_j: the three compressed operators vanish using T_i*T_i=I, anticommutation, and T_i J_0=−J_i. Since there are exactly four rows, T_iT_j ran J_0 lies in the remaining row ran J_k. The global chirality C_global=T_1T_2T_3 is self-adjoint unitary central in the T_i representation; C_global T_k=±T_iT_j. Thus C_global preserves ran J_k and, since it commutes with T_k, also ran J_0. It preserves all four rows with the same restriction C_base=J_0* C_global J_0 in the canonical coordinate identification. The relations C_global V_Rc=V_Rc C_c and C_global V_Sd=V_Sd D_d give, at row0 whose blocks are I/2, C_c=C_base=D_d for every c,d. Thus all E_i^c and F_i^d commute with a common self-adjoint involution C_base. Choose any nonzero eigenspace of C_base, of sign σ; all following identities restrict to this fibre. There is no assumption of irreducible rank or even of single original chirality.

## 5. Exact projection contradiction for all four S outcomes

Fix one R outcome c, and temporarily one S outcome d again. On the chosen chirality sector, C=D=σI. We have W E_i=F_i W and A=Σ_i E_iF_i, so
    A W = Σ_i E_i W E_i.
Since A²=−3I and W=I+A, this yields Σ_i E_i A E_i=A.

Use the three commuting involutory automorphisms Ad E_i:X↦E_i X E_i*=−E_i X E_i. Their product is identity because E_1E_2E_3=σI. Their joint eigenspaces have characters (+++) and the three with one plus sign at i and two minus signs. The map Σ_i E_i X E_i has eigenvalue −3 on (+++) and +1 on the other three. Consequently
    A=Σ_i E_i K_i,
where each K_i belongs to the commutant of all E_j: if A_i is the joint-character component with plus at i, set K_i=−E_iA_i. Each K_i is self-adjoint since A_i is skew and commutes with E_i. This is a direct joint-eigenspace decomposition, not a representation dimension assertion. From A²=−3I, uniqueness of these components gives
    Σ_i K_i²=3I,    [K_i,K_j]=0 for i≠j.
Indeed A² is −Σ_i K_i² + Σ_{i<j} E_i E_j[K_i,K_j] and the three nontrivial characters are different.

Now W^-1=(I−A)/4. Expanding F_i=W E_i W^-1 and using {A,E_i}=−2K_i and A²=−3I gives the exact identity
    F_i=−E_i/2 + (1/2) E_i K_i²
        +(1/2)Σ_{j≠i} E_j K_i K_j
        +(1/2)Σ_{j≠i} E_j E_i K_j.
In the off-diagonal mixed relation {E_v,F_w}+{E_w,F_v}=0, the quadratic coefficients give −2K_vK_w; the linear terms cancel by the opposite orientation of the Clifford products. Hence K_vK_w=0 for all v≠w. It follows from ΣK_i²=3I that K_i³=3K_i. Define Q_{i,d}=K_i/√3 and P_{i,d}=K_i²/3; Q_{i,d} is a self-adjoint partial symmetry with square P_{i,d}, P_{i,d} is a projection, and both lie in the same fixed E commutant. Now
    F_i^d=−E_i/2 +(3/2) E_i P_{i,d}
               +(√3/2)Σ_{j≠i} E_jE_i Q_{j,d}.
This holds for all four S outcomes with the same E and chirality sector.

Completeness and row orthogonality of the S isometries give Σ_d F_i^d=0 (their zero rows are I/2). In the fixed Ad E_j character decomposition the E_i term and the two E_jE_i terms have distinct characters. Their coefficients give
    Σ_d P_{i,d}=(4/3)I,    Σ_d Q_{i,d}=0
(the second equation for any i follows by using one of the other row equations). But the positive and negative spectral projections of each Q_{i,d} are (P_{i,d}±Q_{i,d})/2, genuine positive projections. Summing over d gives (2/3)I for either sign. No nonzero projection can be a positive summand of (2/3)I: evaluating on any unit vector in its range gives ≥1. Hence every summand vanishes, contradicting the strictly positive operator (2/3)I on the chosen nonzero sector. This proves Theorem A for all finite common ranks, all actual R,S.

## 6. Scalar complex four-outcome pair reduces to Walsh (Theorem B)

Use the standard classification of 4×4 scalar complex Hadamard matrices: up to row/column phases and permutations they are
    H(z) rows (1,1,1,1),(1,1,−1,−1),(1,−1,z,−z),(1,−1,−z,z), |z|=1.
Credit the ordinary scalar order-four complex Hadamard classification (primary Tadej–Życzkowski, *A concise guide to complex Hadamard matrices*, arXiv:quant-ph/0512154, order 4). A pair equal to H(z)⊗I is a scalar pair after the usual block dephasing. It need not include arbitrary direct sums of differing H(z) matrices.

Suppose already a third measurement forms a 3-UM with this scalar pair. For any selected outcome R write row unitaries E_a with E_0=I as before. At P_a the literal compression times 16 is Σ_j h_ab conjugate(h_jb)(E_j E_a*) plus its adjoint, equal to 2I. From P0 and b=0,1,2,3 by sums and differences we obtain
    E_1*, U*, W* = −E_1,−U,−W,
where U=(E_2+E_3)/√2 and W=conjugate(z)(E_2−E_3)/√2. The P1 equations likewise give U E_1* and W E_1* skew-adjoint, hence {E_1,U}={E_1,W}=0. At P2, adding b=0,1 isolates E_3 E_2* skew. Since E_2,E_3 are unitary, both U and W are unitary: their two possible cross-term sums vanish by the skew relative product, and its conjugation gives the reversed product. The P2,b0 equation, after subtracting the E_3 E_2* skew term, says (I+E_1)E_2*+E_2(I−E_1)=0. Substitute E_2=(U+zW)/√2, use the skew and anticommutation identities, and obtain
    (z−conjugate(z))(I+E_1) W/√2=0.
Both factors (I+E_1) and W are invertible, since E_1²=−I, so z is real, z=±1. The scalar Hadamard matrix is then equivalent to Walsh. Theorem A now excludes 4-UM. This proves Theorem B.

## 7. Infinite common-Walsh Hadamard–Clifford extension obstruction (Theorem C)

Let G=F₂^m, n≥4. In authors' construction choose both character tables the same Walsh table: Q_b has rows χ_b(a)I/√n, R_c has rows χ_c(a)E_a/√n with E_a satisfying (13). Assume a fourth PVM S extends to a 4-UM. Fix one selected S outcome whose rows are arbitrary F_a/√n, unitaries by MUM with P. Right-gauge E_0=F_0=I. The equation of §1 with n² instead of 16 and all n characters gives E_jE_a*,F_jF_a* skew whenever j≠a. Choose a two-dimensional subgroup G0={0,u,v,w}, u=v+w, and work only with its 3 generators in the arguments of §2. Because R outcomes also carry Walsh signs, the P-anchor four-cycle equation can be Fourier transformed **independently in the Q and R outcomes**. At anchor 0 the general oriented paths through Q,R,S have characters of their own row differences: χ_b(difference across Q), χ_c(difference across R). Fix these nonzero frequencies u,v, with w=u+v≠0. Each of the three orientation representatives has a unique intermediate row pair: QRS uses (u,w), QSR uses (u,v), RQS uses (v,w). Thus their products are respectively −E_u E_w F_w, −F_u F_v E_v, −E_v F_w. The other three are adjoints. The coefficient of all six is exactly Lε(X), where X=E_vF_w and C,D are the subgroup chirality products, no Y term. All other subgroup or outside rows are excluded by character orthogonality because the fixed differences uniquely determine each intermediate row. Shifting the anchor to v,w,u and right-gauging as in §2 gives Lε(XD)=Lε(CX)=Lε(CXD)=0 (irrelevant overall signs). Project to the four sign sectors to deduce X+X*=0. This holds for all distinct nonzero v,w of the chosen subgroup. The triple P,R,S at P0 can independently Fourier transform in R_c, giving E_i F_i+F_i E_i=0 for every nonzero i. Thus all E_i and F_j of the fixed three-element subgroup anticommute across the two sets, in addition to internal Clifford anticommutation.

Finally consider the same triple P,R,S at anchor a=v, frequency w (or simply any two distinct nonzero subgroup rows). Its relative components E'_w=E_{v+w}E_v*, F'_w=F_{v+w}F_v* must satisfy {E'_w,F'_w}=0 by the diagonal Walsh coefficient. But their product consists, up to sign, of the four distinct pairwise anticommuting skew units E_{v+w},E_v,F_{v+w},F_v. A product of four such units is nonzero unitary and self-adjoint (the reversal sign is (−1)^6, and the four adjoint signs multiply to +1). It cannot be skew-adjoint. Contradiction, proving Theorem C without any assumption on the arbitrary fourth outcome rank beyond the actual MUM constraints.

## 8. Replay and boundaries

Exact quaternionic replay verifies selected literal isometry cycles with rational Q(√3) coefficients, all row gauges, all orientation cases, the 64-to-8 triple normalization, rotation coefficients, and sign-projection sector constants. It is a check of universal identities, not finite sample evidence for the no-go (the proof is the operator algebra above). No analytic/CI/native claim. No claim for arbitrary non-scalar 4-UM pairs or any all-k,n statement of Conjecture 10.
