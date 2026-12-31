# Equality rigidity for exact triple-hierarchy parameters

For n∈{5,6,7,8,12} (and any further n for which the same positive degree-four certificates and contact-span replay are complete), let c>0 satisfy c³=3c/n+2/n² and η=(1+c)/3. A finite-dimensional triple of n-outcome POVMs has generalized compatibility visibility exactly η if and only if there is a nonzero common reducing subspace on which the three POVMs restrict to a genuine algebraic 3-UM PVM triple. This extends Ganz's n=4 equality rigidity (Hexagon 2612.00398v1 Proposition 6.2, Theorem 1.4; see pp.10–13) to the new certificate parameters. For n=8 physical minimum is η, so this is a characterization of all finite-dimensional physical minimizers. For n=5,6,7 it is conditional on actually attaining η, not a claim of existence, nonexistence or physical equality. More generally, if no nonzero tracial GNS algebra admits 3-UM relations at a certified n, then the physical universal infimum is strictly larger than η, by the weak-* argument in the main n=3 proof. This conditional criterion does not assert such nonexistence for additional n.

## Exact contact spans

Use the stored parent and four marginal amplitude families and their SPD Grams. Define h=c²−1/n and
f_i=h X_i+c(X_iX_j+X_iX_k)+X_iX_jX_k+X_iX_kX_j for the distinct other settings j,k.
The companion verify-general-contact.py checks in exact Q(c) that all three f_i belong to the 27-dimensional parent amplitude span. Independently it checks in exact Q that P−I and the pure retained means
P(sum_b Q_b)P−(n−1)I/n, P(sum_d R_d)P−(n−1)I/n
are in the 62-dimensional trivial/trivial marginal span. The sums range over the n−1 retained outcomes. It checks P Q_1 P−P Q_2 P and P R_1 P−P R_2 P in the corresponding standard/trivial and trivial/standard base spans, respectively. The actual finite marginal Gram proof averages over independent retained-label permutations; therefore by positive coefficients and SPD every permuted amplitude must vanish in any zero-contact positive functional. The retained mean and every permuted difference span each individual retained contact P Q_b P−I/n and P R_d P−I/n. The omitted contact follows from completeness and P−I. We only used actual finite averaging, not numerical representation decomposition. Verifier PASS at n=5,6,7,8,12; exact parent/sector ranks 27/62/39/39/25 at every one. The n=12 independent full coefficient replay also passed, so rigidity applies there unconditionally.

## Finite-dimensional projective equality

Suppose a PVM triple has visibility η. Let C,Y_{a|i} be an optimal physical SDP dual, with C,Y≥0, Ψ_s=C−Σ_iY_{s_i|i}≥0 for every selected string s, Σ_{a,i}Tr(Y_{a|i}P_{a|i})=1, Tr(C)=η. The primal has a strict feasible point at zero visibility (uniform positive parent), giving existence of such dual matrices. Write positive functionals C(A)=Tr(CA), etc., on all B(H). Exact certificate normalization/marginal identities express zero objective gap as a sum of nonnegative terms. Strictly positive Gram and finite average weights then give
Ψ_s(f_i* A)=0 for all A∈B(H),
Y(XA)=Y(A)=Y(AX), Y((XQX−I/n)^*(XQX−I/n))=0
for X=P_{a|i}, Y=Y_{a|i}, Q any outcome of another setting. The contact implies each displayed identity by positive Cauchy–Schwarz; the latter uses the mean/contrast spans just verified.

The same algebra as main proof §6, with n retained as variable, applies to all matrices A, not just the generated algebra. Put T_i=Σ_a Y_{a|i}, a0=n²h+2nc+2, a1=nh+(n+1)c+2. Sum Ψ_s(f_i* A)=0 over the other two outcomes, using completeness and Y(XA)=Y(A). This gives
a0 C(XA)=a0 Y_{a|i}(A)+a1(T_j+T_k)(XA).
Sum over a to obtain a0 C=a0 T_i+a1(T_j+T_k). Since a0−a1=(n−1)(nh+c)>0 and 2a1=c a0 by the cubic relation, all T_i equal T and C=(1+c)T, Y_{a|i}(A)=T(XA)=T(AX). Since these identities hold for every A∈B(H), the matrix T is positive and commutes with every X, and Y_{a|i}=TX. Also 3Tr(T)=1, so L=ran T=ran C is nonzero and reduces all projections.

On L, T is strictly positive. The contact condition Tr(Y(XQX−I/n)^2)=0 implies Tr(T (XQX−X/n)^2)=0 and hence XQX=X/n on L. All pairs satisfy it. For a selected triple S=X_i+X_j+X_k, Ψ_s(A)=Tr(T((1+c)I−S)A). The equality Ψ_s(f_i* A)=0 for all A implies ((1+c)I−S)f_i*=0 on L (T commutes with the generators and is invertible on L). Writing X=X_i, U=X_j+X_k, R=X_jX_k+X_kX_j, pair MUM identities give U²=U+R, UR=R+U/n, XUX=2X/n. Multiplying the annihilation identity by X on the left gives
0=X(cI−U)(hI+cU+R)X
 =X(chI−cU−R)X
 =(ch−2c/n)X−XRX
 =2X/n²−XRX,
where h=c²−1/n and the cubic relation gives the last identity. Thus L carries literal algebraic 3-UM relations and is nonzero. All identities hold for every optimal dual, not just a chosen one.

## POVMs and sufficiency

For arbitrary POVMs A, take a simultaneous Naimark dilation with common isometry V and PVMs P such that A_{a|i}=V*P_{a|i}V. Lift an optimal physical dual by C'=VCV*, Y'=VYV*. The dual positivity and normalization hold on the dilation space and the objective remains η. The universal lower certificate there gives equality, so the projective result applies. Crucially the reducing space is L'=ran C'=V ran C⊆VH, not an arbitrary block in the dilation. Its inverse image L=V*L' reduces all A and V restricts to a unitary intertwiner from A|L to P|L'. This is exactly the desired actual PVM 3-UM block.

Conversely if A has such a block, compressing any feasible parent to it gives η^g(A)≤η^g(A|L). The prior Designolle–Farkas selected-sum bound Eq.16 for 3-UMs gives η^g(A|L)≤η; our universal lower gives equality. This proves both directions.

Since all PVM outcome ranks on a 3-UM block are equal r by two-sided pair MUM isometries, and rank-one n≥3 is excluded by Designolle–Farkas Theorem 4, a block has dimension nr≥2n. Thus no physical triple of dimension <2n attains this bound at the certified parameters, and compactness/continuity gives strict gap in each such fixed dimension. The known n=8 H8 Clifford block gives attainment in dimension 64 and by direct sum in every dimension ≥64; no exact threshold between 16 and 64 is asserted.

A structural supplemental rank parity constraint, independently algebraic and not needed above: for fixed outcomes b,c of two settings, write rank-r isometries U_a,V_b,W_c and normalized unitary overlaps A_a=√n U_a*V_b, B=√n V_b*W_c, C_a=√n W_c*U_a. The 3-UM relation gives J_a+J_a*=2I/√n for the unitary J_a=A_a B C_a. Unitarily conjugate by A_a to J'_a=B C_a A_a. Completeness Σ_a U_aU_a*=I gives Σ_a J'_a=√n I. Hence K_a=(J'_a−I/√n)/(i√(1−1/n)) are Hermitian involutions with sum zero. Tracing yields nr even, so any odd-outcome 3-UM rank is even. This is a necessary condition only, not an existence/no-go theorem beyond n=3.

## Infinite-dimensional conditional rigidity

For a sequence of physical triples with visibility approaching η, their normalized dual functionals on the universal C*-free product have uniformly bounded norms. Pass to a common weak-* limit as in main proof §6. The exact certificate and positive limits imply exactly the same contact and summation identities on this algebra, giving a nonzero tracial T. Its tracial GNS kernel is two-sided, so all pair and triple identities above hold literally on the resulting nonzero unital C*-representation. Thus nonexistence of a tracial 3-UM implies a strict dimension-independent physical gap. This resumes the n=3 argument with no extra assertion of nonexistence for n≥5. No blanket equivalence between an arbitrary infinite-dimensional representation and approximability by finite-dimensional matrices is claimed.

Priority: Ganz's n=4 method and lifting are credited. The new part is exact positive certificates + explicit contact-span verification at n=5–8, and n=12 after its independent full coefficient replay, yielding the corresponding reducing-block rigidity. Not an additional open-problem KPI, no full Lean formalization claimed.

