# Exact four-setting three-outcome lower certificate and strict physical separation

Let χ^g_{4,t}(3) be the selected-outcome-polynomial SOS hierarchy of Designolle–Farkas, *k-fold unbiased measurements and maximal incompatibility*, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), §V.2 Eq.24 and Appendix F. Let χ^g_4(3) be the physical universal generalized compatibility infimum over finite-dimensional POVMs. Put λ equal to the largest real root of

    μ_4,3(z)=z³−4z²+4z−8/9,

and η=λ/4=(1+cos(π/9))/3. The polynomial has three positive roots λ₁<λ₂<λ: its signs at 0, 2/3, 2, 3 alternate, and the cubic derivative has critical points 2/3 and 2. The cosine form follows by elementary substitution or from the equivalent three-setting four-outcome formula in the original paper.

**Theorem A.** For every t≥3, χ^g_{4,t}(3)≥η. An explicit exact level-three certificate over Q(λ) is supplied below, with strictly positive definite 20×20 parent and 127×127 marginal Grams.

**Theorem B.** The physical infimum obeys χ^g_4(3)>η, with a dimension-independent strict gap. We do not compute its exact value or an explicit numerical positive margin.

This establishes the candidate lower direction of the (k,n)=(4,3) clause of Conjecture 10 and a strict separation from the conjectured hierarchy value on the physical side. It does **not** establish χ^g_{4,t}(3)≤η, nor that the hierarchy limit equals η, nor another hierarchy-to-physical convergence counterexample absent that upper direction. Thus this is substantial additional evidence/rigidity but not a full new publicly posed Conjecture 10 closure. The earlier independently resolved triple hierarchy results and strict three-setting physical gap are separate, and this should not be double counted as another first-open-problem KPI.

Library-first and priority: protected source includes the independently audited triple hierarchy proof, exact cubic-field certificates and the general three-outcome rank-free obstruction proof. The proof of Theorem B below extends the physical dual-contact summation method there and credits Ganz, [Hexagon 2612.00398v1](https://hexagonmath.org/pdf/2612.00398v1), Proposition 6.2, for the original n=4 equality method. The original Designolle–Farkas paper has only numerical level-three evidence for (4,3), Table 3(c), and Conjecture 10 Table 3(d); its Theorem 5 establishes nonexistence of actual three-outcome 3-UMs. Searches for the exact four-setting three-outcome bound returned its numerical table and Ganz's distinct three-setting four-outcome theorem, not an exact degree-three lower certificate. This is bounded priority, not an absolute global guarantee.

## 1. Literal exact degree-three certificate

Work in the algebraic unital complex *-free product of four copies of C³. Each setting's three projections are selfadjoint, orthogonal and complete. For a selected string s, write X=(X₀,X₁,X₂,X₃) for its four outcome projections. Let w(X) be the vector of the empty word and all reduced selected words of lengths 1–3, in length then lexicographic order; adjacent letters cannot agree. Its length is 53.

The stored parent amplitude basis B_P has 20 rows of exact cubic-field coefficients on these words. The stored marginal basis B_M has 127 rows of rational coefficients on 230 words of lengths 0–3 in the literal letters

    P,Q₀,Q₁,R₀,R₁,T₀,T₁,

where P is the selected first-setting projection and Q,R,T are the other three settings, with Q₂=I−Q₀−Q₁ etc. Adjacent letters from the same setting are absent in the reduced word list. Write p=B_P w(X) and b=B_M w_m(P,Q,R,T). All cubic-field entries are encoded as three rational coefficients [a,b,c] representing a λ²+b λ+c, with λ³−4λ²+4λ−8/9=0.

Let Z and W be the two stored symmetric Grams of sizes 20 and 127, in upper triangular lexicographic order. The claimed parent is the average over all 24 setting permutations of p* Z p. For the fixed marginal, let the right-side SOS be the average of b* W b over the 48 literal permutations of the three other settings and their two retained outcomes in each setting (omitted outcome label fixed). These average coefficients are positive, and preserve the required degree and allowed alphabets. Full parent setting symmetry gives every marginal by relabeling settings and outcomes.

The exact identities are

    Σ_s G_s=I,
    Σ_{s:s₀=a}G_s−η P_a
       = average_{48} b* W b.

The standalone verify-coefficients.py constructs the full finite symmetry actions on the explicit word lists, computes 77 parent and 804 marginal Gram orbits by literal permutation, and evaluates the direct polynomial identities over the exact cubic number field. No numerical solver, pivot selection, saved coefficient map or contact-kernel data is used. Normalization sums out absent settings (factor 3) and singleton settings (completeness), collapsing adjacent repeated selected projectors. For each actual marginal, the code expands the omitted third outcome in every other setting and reduces adjacent projector products exactly. The untouched replay verified 2,001 raw parent words, and 2,834 nonzero marginal words before subtracting the right side. Both identities hold without assuming rank, commutativity between settings or mutual unbiasedness.

The standalone verify-positivity.py encloses λ by 200 exact rational bisections in [2,3], where μ has strictly positive derivative in the interior. It encloses every actual Gram entry about a rational 10^(-24) grid approximation and bounds the matrix norm of the enclosure error by its dimension times the maximum entry error, strictly below 10^(-10). Both rational approximate matrices shifted by −10^(-10) I are verified positive definite by fraction-free integer Bareiss leading principal determinant elimination. All 20 and 127 pivots are strictly positive (maximum determinant lengths 405 and 2679 decimal digits); the exact entry enclosure error is <2·10^(-24) in both cases. Thus both actual cubic-field Grams are positive definite. There is no floating-point step in either delivered replayer. This proves Theorem A.

## 2. Contact spans used in the physical theorem

Write c=λ−2, h=c²+c, and

    p(z)=z²+(λ−4)z+c²=(z−λ₁)(z−λ₂).

The identity c²(c+2)=8/9 follows from the defining cubic. For each selected i put

    f_i=h X_i + c Σ_{j≠i} X_i X_j
        + Σ_{j,k distinct, both≠i} X_i X_j X_k.

The companion exact row reduction checks B_P has rank 20 and contains all twelve pair residual amplitudes e_ij=X_iX_jX_i−X_i/3, all four f_i, and all four X_i p(S) with S=Σ_i X_i. Indeed expanding X_i p(S) gives f_i+Σ_{j≠i}e_ij, and the checker verifies membership separately. The marginal B_M has rank 127 and its span contains P−I and all nine amplitudes P Q_b P−I/3 for every outcome of each other setting Q (including omitted outcomes using completeness). These are exact symbolic checks in the actual chosen 127-dimensional span, not in a larger numerical candidate face. We do not claim the selected-other triple cubic is in this span.

## 3. Limiting physical dual and traciality

Suppose for contradiction that the physical infimum equals η. Common finite-dimensional Naimark dilation allows replacement of arbitrary POVM tuples by projective tuples without increasing their compatibility visibility. Explicitly, use a common ambient space containing the original one, independently extend each POVM's isometry to a unitary onto a fixed coordinate PVM, and compress back along the common embedding. Any feasible ambient parent compresses to an original feasible parent. Thus there is a sequence of projective quadruples of possibly unbounded finite dimensions whose visibilities tend to η.

For each tuple take optimal physical SDP dual matrices C,Y_{a|i} satisfying

    C,Y_{a|i}≥0,  Ψ_s=C−Σ_iY_{s_i|i}≥0,
    Σ_{i,a} Tr(Y_{a|i}P_{a|i})=1,
    Tr C=η^g(tuple).

Existence follows from the strictly feasible primal at zero visibility (uniform strictly positive parent), as in the earlier triple proof. Regard the matrices as positive functionals on the separable universal C*-free product of four copies of C³ via the corresponding representation, using normalized dual constraints above (not normalized matrix traces). Their norms are uniformly bounded because 0≤Y≤C and the objective is ≤1. Pass to a common weak-* convergent subsequence; all limiting functionals C,Y,Ψ remain positive on the **full** C*-algebra, with C(1)=η and the normalization unchanged.

Evaluate the exact SOS identity with these limiting dual functionals. The objective gap is zero, so each positive parent and marginal SOS contact is zero. Since each actual Gram is positive definite and all permutation weights are positive, every individual amplitude in the checked spans has zero squared seminorm under the corresponding positive functional. Cauchy–Schwarz gives, for all A in the full algebra,

    Ψ_s(f_i* A)=0,   Ψ_s((X_i p(S))* A)=0,
    Y_{a|i}(X_i A)=Y_{a|i}(A)=Y_{a|i}(A X_i),

and Y_{a|i}((X_i Q X_i−I/3)^2)=0 for every other-setting outcome Q. The reason the first two equalities hold for arbitrary A, not just a selected algebra word, is the positivity of the physical dual on the full algebra. This fact is not guaranteed for hierarchy-only pseudo-duals.

Set T_i=Σ_a Y_{a|i}. Fix i and sum Ψ_s(f_i* A)=0 over all 27 choices of the other three outcomes. Literal completeness gives the C term coefficient

    a₀=27h+27c+18,

multiplying C(X_i A). The fixed Y_{a|i} term equals a₀Y_{a|i}(A). For any other fixed setting j, sum first over the two outcomes not i,j. The h term contributes 9h, the c terms contribute (9+6)c=15c, and the ordered distinct double terms contribute 4·3+2=14, multiplying Y_{s_j|j}(X_i A); this uses Y_j(X_j B)=Y_j(B). Summing over s_j yields coefficient

    a₁=9h+15c+14

multiplying T_j(X_i A). Hence

    a₀ C(X_i A)=a₀ Y_{a|i}(A)+a₁ Σ_{j≠i} T_j(X_i A).

Summing over a gives a₀ C=a₀ T_i+a₁ Σ_{j≠i}T_j. Since a₀−a₁=18h+12c+4>0, all T_i coincide with a positive functional T. Direct expansion using h=c²+c and c²(c+2)=8/9 gives 3a₁=(λ−1)a₀. Therefore

    C=λ T,   Y_{a|i}(A)=T(X_i A)=T(A X_i).

Moving generators across the trace identity proves T tracial on the dense algebraic free product and hence on its C*-completion. The normalization is 4T(1)=1, so T is nonzero. In the tracial GNS representation the nullspace is a two-sided ideal (usual C*-norm inequality with traciality). Pass to that nonzero unital representation where T is faithful on positive elements. The marginal contacts give, using Y(A)=T(X_i A),

    T((X_i Q X_i−X_i/3)^2)=0,

so every pair satisfies the actual MUM projection identities X_i Q X_i=X_i/3.

## 4. Selected-sum cubic and reduction to the three-outcome no-go

In this tracial representation Ψ_s(A)=T((λ I−S) A). The parent contact (X_i p(S))*=p(S)X_i gives

    T((λ I−S)p(S) X_i A)=0

for every A. Choosing the adjoint of the factor preceding A and using tracial faithfulness shows (λ I−S)p(S) X_i=0. Sum over i to get

    μ_4,3(S) S=0.

Now S is a positive operator, so its spectrum is contained in {0,λ₁,λ₂,λ}. Thus μ_4,3(S) is negative semidefinite: it vanishes on all three positive roots and equals −8/9 on the zero spectral subspace.

On uniformly averaging over the 3⁴ selected strings, literal completeness gives

    average T(S)   = (4/3) T(1),
    average T(S²)  = (8/3) T(1),
    average T(S³)  = (56/9) T(1).

For the cubic, the ordered words with one, two and three distinct settings contribute respectively 4/3, 36/9 and 24/27. These formulas follow directly by summing each independent selected outcome (also when a setting repeats: for a word X_i X_j X_i, sum over j first, then use idempotence). They require no independence assumption on the operators. Hence average T(μ_4,3(S))=0. All terms are nonpositive and T faithful; therefore for every selected string

    μ_4,3(S)=0.

Fix any three settings and chosen projections with sum A, and sum this identity over the omitted fourth setting's outcomes X_b. Since each X_b A X_b=X_b by the established pair MUM relations, direct expansion gives

    Σ_b (A+X_b)³ = 3A³+3A²+2A+2I,
    Σ_b (A+X_b)² = 3A²+2A+I,
    Σ_b (A+X_b) = 3A+I.

Consequently Σ_b μ_4,3(A+X_b)=3μ_3,3(A), where μ_3,3(z)=z³−3z²+2z−2/9. Thus μ_3,3(A)=0 for every chosen triple of the three settings.

Finally write A=X+Y+Z with projections satisfying pair MUM. Expand the cubic, using X_iX_jX_i=X_i/3, then compress with X on both sides. The six distinct-letter terms yield 2X(YZ+ZY)X+2X/9, the negative ordered pair sum yields −X(YZ+ZY)X−4X/3, and (2/3)A and −2I/9 supply the remaining terms. Their total is

    X μ_3,3(A) X = X(YZ+ZY)X−2X/9=0.

This proves all literal algebraic 3-UM relations at n=3 for the three settings in the nonzero tracial GNS representation, with no finite-rank assumption.

The rank-free impossibility is the original Designolle–Farkas Appendix B proof, which applies equally on an infinite-dimensional common outcome Hilbert space: two three-outcome MUMs have normalized unitary block normal form [[I,I,I],[I,U,U²],[I,U²,U]] where U²+U+I=0; a third outcome has block isometries V_a. The triple compression identities force V_aV_b* skew-adjoint for b=0 Fourier index and three analogous relations for index1. In detail the relative blocks V_10,V_20,V_21 satisfy U²V_10=V_10U, UV_20=V_20U², UV_21U=U²V_21U². Taking adjoints and multiplying the first two yields UV_21=V_21U; the third then forces U²=U, contradiction. These manipulations use only unitarity, not rank. The normal form follows from the two-sided MUM isometries and the dephased three-by-three block orthogonality equations. This is also the previously independently audited rank-free proof used for the strict three-setting physical gap.

The contradicted limiting equality establishes χ^g_4(3)>η uniformly across dimensions. No hierarchy-only upper claim follows from this limiting physical-dual argument.

Independent primary, mathematical and exact certificate audit verified all literal parent and marginal coefficient identities (2,001 and 2,834 raw words respectively), all 147 exact positive leading determinants, exact contact spans, complete weak-* physical dual and actual tracial reduction to the rank-free three-outcome 3-UM obstruction. The physical gap is strict dimension-independent, but the corresponding hierarchy upper remains unknown. No extra public-problem KPI.
