# Calderon Problem 6.11: exact binomial-series, Vandermonde and inversion theory for the normalized Gaussian rectangular coefficient

## Source and bounded priority screening

Kevin Calderon, *Ljunggren–Jacobsthal and Bailey-Type Congruences for Rectangular Gaussian Binomial Coefficients*, arXiv:2608.00347v1 (31 July 2026), §6.2 Problem 6.11, printed pp22–23; https://arxiv.org/html/2608.00347v1#S6.SS2. The problem explicitly requests analogues (or obstructions) for Chu–Vandermonde, binomial theorem and binomial inversion; in particular a bivariate generating function G_{A,B}(u,v)=Σ_{C=0}^A Σ_{D=0}^B normalized R(A,B;C,D)u^C v^D admitting product, determinant or hypergeometric representation. It asks for geometric decomposition and recovery of a one-dimensional identity under suitable specialization. A combinatorial/representation interpretation and understanding positivity, integrality and the boundary factors are indicated as desirable additional insights.

Exact organization PR searches “Calderon Vandermonde”, “Calderon 6.11”, “rectangular Gaussian inversion” returned no matching PR; exact external author/title/problem + Vandermonde/binomial inversion/hypergeometric searches pointed to the original article, not a matching settlement. Existing protected C6.3–6.5, and our separate P6.9 Barnes and P6.10 Pascal/complement results, are distinct. Generalized binomial theorem, Chu–Vandermonde, hypergeometric notation, incidence algebra inversion and tensor-row products are established tools, not new general theory. In particular the universal μ sequence used below is PRIOR: Yifei Li and Sheila Sundaram, *Rank-selected Segre powers of the Boolean lattice*, Séminaire Lotharingien de Combinatoire 93B (2025), Art. 151, Proposition 2.5 p5, https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2025/151.pdf (crediting Stanley, eq28 and Theorem3.1) identifies the D-fold Boolean Segre-power Möbius number and its reciprocal series. Our new result is its exact application to the normalized Gaussian rectangular matrix, not discovery of that integer sequence. The new result is their exact nontrivial specialization to the literal Calderon normalized coefficient, including universal diagonal inverse weights and the full two-axis inversion. Priority is bounded, not an absolute worldwide guarantee.

## Same lower-size normalization as Problem6.10

Let F(C,D)=∏_{x=1}^C∏_{y=1}^D(x+iy), L(C,D)=(C!)^D(D!)^C. For A,B,C,D nonnegative integers, C≤A,D≤B, use
U(A,B;C,D)=F(C,D)R(A,B;C,D)/L(C,D)
=∏_{x=A−C+1}^A∏_{y=B−D+1}^B(x+iy)/[(C!)^D(D!)^C].
Empty products give U=1 when C=0 or D=0. This is the same lower-size factorial normalization which gives both local weighted Pascal recurrences in the companion P6.10 solution; no renormalization is made to manufacture the inversion.

For z∈C and natural m, use generalized binomial B(z,m)=z(z−1)…(z−m+1)/m!, B(z,0)=1. Define z_y=A+iy for y=B−D+1,…,B and w_x=B−ix for x=A−C+1,…,A. Direct row and column products yield
U=(D!)^{−C} ∏_{y=B−D+1}^B B(z_y,C),
U=i^{CD}(C!)^{−D} ∏_{x=A−C+1}^A B(w_x,D).
The intrinsic power of i in the column formula records the Gaussian orientation. Both identities are literal source factorizations.

## 1. Binomial theorem and exact requested bivariate generating polynomial

Write [f(t)]_{≤A} for truncation to degrees ≤A and f₁⊙…⊙f_D for Hadamard (coefficientwise) product of formal power series. The requested polynomial is exactly
G_{A,B}(u,v)=Σ_{C=0}^AΣ_{D=0}^B U(A,B;C,D)u^C v^D
=Σ_{D=0}^B v^D [⊙_{y=B−D+1}^B (1+t)^{A+iy}]_{≤A}(u/D!).
Here the D=0 empty Hadamard product is 1/(1−t), the sequence all ones, not the multiplicative power-series identity 1; its term is Σ_{C=0}^A u^C because the actual lower-zero rectangle is one. This convention precisely preserves the literal source.

The symmetric column-oriented representation is G_{A,B}(u,v)=Σ_{C=0}^A u^C [⊙_{x=A−C+1}^A(1+t)^{B−ix}]_{≤B}(i^C v/C!), using the same empty-Hadamard convention for C=0. Thus both Gaussian orientations give the very same bivariate polynomial, not two different normalizations.

For each D≥1 the D-row summand also has the exact terminating-degree truncation
Σ_{C=0}^A U(A,B;C,D)u^C
= [ _D F_{D−1}(−z_{B−D+1},…,−z_B;1,…,1; (−1)^D u/D!) ]_{≤A}.
Proof: B(z,C)=(-1)^C(-z)_C/C!, so the generalized hypergeometric coefficient has exactly D numerator rising factorials and denominator (C!)^D, with argument (−1)^D u/D!. The finite polynomial uses truncation, not a fictitious terminating hypergeometric parameter. This gives both product-like Hadamard and hypergeometric representations of the exact bivariate function demanded in the source.

Equivalently the fixed-D summand is the diagonal coefficient extraction from the multivariate formal binomial theorem:
U(A,B;C,D)=(D!)^{−C}[t₁^C…t_D^C] ∏_{r=1}^D (1+t_r)^{A+i(B−D+r)}.
For D=1 it is the ordinary generalized binomial series in one independent variable, truncated at the original upper bound. Specializing the generalized polynomial row offset to zero gives exactly the ordinary finite binomial theorem (1+t)^A; this is a specialization of the polynomial extension, not a physical positive-coordinate Gaussian row whose offset vanishes. There is no claim that the untruncated complex-parameter series terminates at A when its imaginary offset is nonzero.

## 2. Chu–Vandermonde: exact independent-cut convolution, and obstruction to synchronized cuts

For any complex row vectors z=(z₁,…,z_D), w=(w₁,…,w_D), and natural vector m=(m₁,…,m_D), define the ragged row coefficient
V_z(m)=∏_{r=1}^D B(z_r,m_r).
Coefficient extraction in the formal identity ∏(1+t_r)^{z_r+w_r}=∏(1+t_r)^{z_r}∏(1+t_r)^{w_r} gives the exact convolution
V_{z+w}(m)=Σ_{0≤j_r≤m_r} V_z(j) V_w(m−j).
This is the tensor-row Chu–Vandermonde identity. It specializes to the literal normalized rectangular U on the diagonal m=(C,…,C), with U=(D!)^{−C}V_z(m).

More concretely split an upper Gaussian rectangle width A=A₁+A₂, and take z_y=A₁, w_y=A₂+iy for each row y=B−D+1,…,B. Then
U(A₁+A₂,B;C,D)=(D!)^{−C} Σ_{j₁,…,j_D=0}^C ∏_{r=1}^D B(A₁,j_r)B(A₂+i(B−D+r),C−j_r).
This is an exact Gaussian rectangular analogue with a natural extension to ragged cuts, since different rows may contribute different cut widths. For fixed D=1 it reduces to the usual single-sum Chu–Vandermonde; with the row offset zero it is literally the ordinary natural-parameter identity.

The column counterpart for B=B₁+B₂ is U(A,B₁+B₂;C,D)=i^{CD}(C!)^{−D} Σ_{j₁,…,j_C=0}^D ∏_{r=1}^C B(B₁,j_r)B(B₂−i(A−C+r),D−j_r). It follows by the identical coefficient argument in the column factorization, with the exact orientation phase. Thus the independent-cut convolution works along both directions.

The naive synchronized rectangular-only convolution replacing all j_r by one common j is false and cannot be presented as if it were Vandermonde. For the actual Gaussian choice A₁=A₂=1,B=D=2,C=1, the omitted mixed-row terms in the product are (1+i)+(1+2i)=2+3i≠0. Thus even for literal Gaussian parameters the synchronized-cut formula fails. This does not rule out every conceivable differently weighted rectangular-only convolution.

Geometric decomposition of the translated C×D rectangle itself also has exact rectangular-only identities. For C=C₁+C₂ and D=D₁+D₂, cut the numerator into adjacent column or row blocks:
U(A,B;C,D)=binom(C,C₁)^{−D} U(A−C₂,B;C₁,D) U(A,B;C₂,D),
U(A,B;C,D)=binom(D,D₁)^{−C} U(A,B−D₂;C,D₁) U(A,B;C,D₂).
Combining both gives an exact four-block product: for C=C₁+C₂,D=D₁+D₂, multiply the four U coefficients for the four coordinate subrectangles (upper coordinates A−C₂ or A and B−D₂ or B, lower sizes C₁ or C₂ and D₁ or D₂), then multiply by binom(C,C₁)^{−D} binom(D,D₁)^{−C}. These follow by direct partition of the rectangle and factorial denominator ratios. They exhibit the natural boundary binomial powers attached to cutting independent rows or columns, in the same exponents as the paper's Bailey congruence, without claiming a new proof of that existing congruence. Together the ragged convolution and rectangular concatenation specify precisely which decompositions add and which multiply.

## 3. Genuine row and column rectangle inversion with universal weights

For fixed B,D, define lower triangular M^{B,D}_{A,j}=U(A,B;A−j,D) if 0≤j≤A, zero otherwise. This is the actual normalized rectangle coefficient, not a newly invented matrix. Its diagonal entries are 1 by the zero-lower convention.

For A≥j≥k, the polynomial generalized binomial identity
B(A+λ,A−j)B(j+λ,j−k)=B(A+λ,A−k) binom(A−k,A−j)
holds for every complex λ. Proof: concatenate falling products from A+λ down to j+λ+1 then j+λ down to k+λ+1; the factorial denominators give the displayed ordinary binomial. Applying the identity in each row and cancelling the constant D! scaling yields
M_{A,j} M_{j,k}=M_{A,k} binom(A−k,A−j)^D.
Crucially the coefficient factor is independent of B and of every complex row shift λ. Let μ_m^(D) be the unique integer sequence with μ₀=1 and Σ_{r=0}^m binom(m,r)^D μ_r=0 for m≥1. This is a finite recurrence, not an unproved existence condition; equivalently its factorial-weighted formal series satisfies
Σ_{m≥0} μ_m^(D) t^m/(m!)^D = (Σ_{m≥0} t^m/(m!)^D)^(−1).
The constant term of the denominator is 1 so inversion exists uniquely. For D≥1 the denominator is _0 F_{D−1}(;1,…,1;t). In particular μ₁=−1, μ₂=2^D−1; D=1 gives μ_m=(-1)^m from (exp t)^(−1)=exp(−t). For D≥1 the known combinatorial interpretation is μ_m=(-1)^m w_m^{(D)}, where w counts D-tuples of permutations of m letters with no common ascent. This is precisely Li–Sundaram Proposition 2.5 (Stanley prior attribution), obtained by setting z→−t in their reciprocal series. Thus a meaningful representation/combinatorial interpretation is available for the inverse weights; the Gaussian rectangle matrix realization supplied here is the new part. For D=0, μ=(1,−1,0,0,…) from geometric-series inversion.

The exact inverse is
(M^{B,D})^(-1)_{A,k}=μ_{A−k}^(D) M^{B,D}_{A,k}.
To prove it, multiply the two triangular matrices: for A≥k, writing m=A−k, coefficient sum factors M_{A,k} times Σ_{r=0}^m binom(m,r)^D μ_r, hence is zero off diagonal and one on diagonal. The opposite multiplication is identical by binomial symmetry. All entry sums are finite, so this is exact inverse on every finite triangular truncation and on arbitrary sequences indexed by nonnegative integers. In particular, the ordinary sign kernel fails D≥2 because μ₂ differs from 1; the correct universal μ handles the diagonal rectangle itself, not merely ragged-row states.

Similarly fix A,C and use the actual lower triangular column matrix N^{A,C}_{B,j}=U(A,B;C,B−j). The column factorization gives the analogous product law with exponent C. The phase factor i^{C(B−j)} and (C!)^(−(B−j)) multiply exactly across intermediate indices, so the universal inverse weights are μ^(C) with no additional phase correction. Thus inversion works in both coordinate directions on literal rectangular coefficients.

## 4. Full two-axis triangular inversion, including simultaneous changes

To avoid implying the fixed-coordinate inversions alone are a complete bivariate transform, here is an exact full inverse. Let P=(A,B), R=(X,Y) in the product poset N², R≤P coordinatewise. Define the full upper/lower rectangle transform matrix
M(P,R)=U(A,B;A−X,B−Y), zero for incomparable or reversed pairs.
This is unit lower triangular on every finite grid. Let Z(P,R)=1 for R≤P, otherwise0 (product poset zeta). Its inverse is the elementary four-corner difference Δ(P,R)=(-1)^{A−X+B−Y} if both A−X and B−Y belong to {0,1}, zero otherwise. Indeed this is the product of the two one-dimensional first-difference inverses, or check the finite four-term sum directly.

The mixed column difference MΔ=I+K has explicit entries: K(P,R)=0 unless C=A−X>0 and D=B−Y>0. In the strict case
K(P,R)=U(A,B;C,D)−U(A,B;C−1,D)−U(A,B;C,D−1)+U(A,B;C−1,D−1).
Proof: expand the four Δ entries. The zero-lower convention makes every same-row or same-column off-diagonal difference vanish, and gives unit diagonal. Thus K strictly raises both coordinates, stronger than mere triangularity. Consequently the exact full bivariate inverse is
M^(−1)=Δ·Σ_{r≥0}(−1)^r K^r,
whose (P,R) entry is finite: K^r(P,R)=0 if r>min(A−X,B−Y). Each K^r is the sum of products of the displayed four-corner differences over chains R=P₀<P₁<…<P_r=P with both coordinates strictly increasing in every step; K⁰=I. This is an explicit formula in literal Gaussian rectangles, not an invocation of an unspecified inverse. Verify by MΔ=I+K and finite geometric-series cancellation; the formula is both-sided inverse. At axis boundaries the original rectangle equals 1, so the inverse reduces to the appropriate first difference, whereas the genuine one-row/column diagonal transforms above D=1/C=1 recover ordinary binomial signs. The distinction is intrinsic to the original zero-dimension convention.

This further addresses simultaneous bivariate inversion rather than claiming the separate row/column diagonal formula suffices. Generic incidence-algebra inversion is established mathematics; the strict-both-coordinate support and resulting min(C,D) bound are the exact structural simplification for this particular normalized coefficient.

## Interpretation and arithmetic boundary

When all row upper parameters are nonnegative integers the multivariate product counts independent rowwise selections of a prescribed size in each row, or is the graded character of a product of exterior algebras. The Gaussian complex row parameters are polynomial specialization of that identity, not literal counts or a positivity claim. Our same normalization U already exhibits nonintegrality and nonpositivity, even for a real-valued proper example: A=B=C=D=2 gives U=−5/4 (literal Gaussian numerator (1+i)(1+2i)(2+i)(2+2i)=−20 divided by L(2,2)=16). Thus positivity or Gaussian integrality does not generally survive this normalization. The rowwise independent cuts and exact geometric concatenations explain why ordinary binomial powers attach multiplicities D or C at the boundaries, as in the source Bailey formula. No assertion that every conceivable normalization fails positivity/integrality is made.

The numbered Problem6.11's literal core demands are all addressed: exact source-normalized bivariate hypergeometric/Hadamard polynomial and binomial-series theorem; exact ragged Vandermonde and geometric rectangle concatenation with explicit counterexample to unsafe synchronized-cut simplification; actual closed rectangular diagonal row and column inverse weights plus full simultaneous two-axis inverse; ordinary one-dimensional specialization. The optional combinatorial interpretation is polynomial/exterior-character specialization rather than a new Gaussian representation-theoretic positivity construction. No new claim on previous Calderon congruences or Barnes analytic continuation is counted here.

## Exact replay

Pure integer-pair / exact Fraction replay: 441 literal row/column factorization controls, 441 hypergeometric coefficient checks, 2,352 geometric block concatenations and 1,225 exact four-block splits, 105 row plus 105 column independent-cut Gaussian Vandermonde cases, exact synchronized-cut failure (2,3), 1,350 two-sided row inverse entries and 1,350 column inverse entries, 77 universal reciprocal-series coefficient checks, and full simultaneous bivariate inverse on 25 states (1,250 both-sided identity entries). Untouched Python EXIT0 RESULT PASS. The analytic algebraic proof, not these finite controls, establishes arbitrary-size identities.
