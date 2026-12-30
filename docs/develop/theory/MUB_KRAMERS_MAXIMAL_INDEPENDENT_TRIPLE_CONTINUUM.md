# An explicit continuum of maximal quaternionic MU triples in H³

**Theorem.** Any actual independent quaternionic MU triple in H³ for which two intrinsic anchor shape constants are equal is maximal under inclusion. There exists an explicit continuum of pairwise inequivalent such maximal triples, with two equal minimal shapes and arbitrary varying larger third shape in the family below. This addresses the cardinality-three part of the publicly posed maximal-family problem of Chterental–Đoković, Problem6.3, but does not classify all maximal independent triples or exclude arbitrary all-independent quartets. The actual dimensions and scalar fields are H³, not complex C⁶.

Use the new all-or-none dependence theorem: a quaternionic quartet containing an independent face must be all-independent. By the protected #1873 theorem MUB_ALL_ANCHOR_SHAPES_PAIRWISE_DISTINCT.md, the four anchor shape constants of every all-independent actual quaternionic quartet are pairwise distinct, with each one computed identically from every incident face. Thus if an independent triple with two equal anchor shapes could extend to ANY fourth quaternionic MU basis, it would give an all-independent quartet with two equal shapes, contradiction. This argument now excludes dependent or mixed fourths as well as all-independent fourths; it is stronger than the older equal-shape all-independent-extension no-go alone. An extension by more than one basis would in particular give a fourth, so the triple is maximal under inclusion.

## Explicit physical continuum with two equal minimal shapes

For any real v∈(0,1/10), put t=sqrt(v/2). Consider at a coordinate anchor A the literal ordered squared component masses
 x=(1/2−t,1/2,1/2+t).
They are all strictly in (0,1) and distinct, since 0<t<1/2. The mean offset k_A=0, centered variance v, centered skew μ=0. Their discriminant δ²=v³/2>0, so every actual triple reconstructed from these masses is independent by the primary repeated-profile criterion. Its intrinsic shape is C_A=v/δ^(2/3)=2^(1/3)=c0.

The exact two complementary triangle Heron expressions coincide:
 Δ²=1/16−v/4−v²/12>0.
For 0<v<1/10 strict positivity follows from 1/16−1/40−1/1200>0. Hence all three positive adjacent-product lengths sqrt(x_j x_k) and their complementary counterparts form strict triangles. Choose closed complex adjacent product rows L_i,M_i with these moduli. Correct their common unit phases so each product equals the positive real product of its three component masses, then telescope to reconstruct alpha_i,beta_i with |alpha_i|²=x_i, |beta_i|²=1−x_i and both actual lag-one cyclic autocorrelations zero (protected #1881 exact construction). Conjugating either triangle, independently, reverses its signed Fourier norm difference without changing its masses or zero-sum and positive-product relations. Choose signs so Δα=Δβ=+sqrt(Δ²).

Then the literal quaternion rows p_i=alpha_i+beta_i J are units and I,F,D_p F are three actual quaternionic MU bases by the exact Fourier calculation. Their transported offsets at the other anchors are k_B=Δβ−Δα=0 and k_C=Δβ+Δα=2sqrt(Δ²). The intrinsic discriminant agrees at all anchors by #1639. The actual variance-norm transition gives
 v_B=v_A+(3/2)(k_B²−k_A²)=v,
 v_C=v+6Δ².
Consequently C_B=C_A=c0 while the third shape satisfies
 C_C/c0 = (v+6Δ²)/v = 3/(8v)−1/2−v/2 >1.
This is strictly decreasing on the entire parameter interval: derivative −3/(8v²)−1/2<0. Therefore all these triples are maximal by the theorem; and different v values yield different unordered multisets {c0,c0,C_C}, an intrinsic equivalence invariant, so they are pairwise inequivalent even under basis permutations and quaternionic ray rephasings.

This is an actual continuous family of maximal sets consisting of exactly three quaternionic MU bases, not merely an unextendibility claim within a restricted symmetry class and not a collection of numerical candidates. The individual independent-triple construction and its equal-shape face formulas were previously supplied by #1639/#1873; the new maximality is the combination with exclusion of all mixed dependence patterns. More generally the theorem covers any independent triple with repeated anchor shapes, not only minimal ones.

Primary problem context: Chterental–Đoković, arXiv:0708.4051, Problem6.3 asks all maximal sets in H³, and their Examples5.5/5.6 give known size-four families. MacGregor Hexagon2612.01010v2 gives maximum four but expressly leaves quartet classification open. McNulty–Weigert, *Mutually unbiased bases in composite dimensions — a review*, Quantum 10 (2026) 2051, quaternionic section §9, credits the triple parameterization and an unextendible three-parameter QUARTET, not this maximal triple continuum. No claim of global publication priority is inferred solely from these literature checks; the mathematical unextendibility theorem above is the precise asserted result.
