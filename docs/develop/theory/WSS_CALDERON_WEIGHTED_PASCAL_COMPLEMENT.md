# Calderon Problem 6.10: local additive weighted Pascal identities and complementary rectangle correction

## Exact source and prior status

Kevin Calderon, *Ljunggren–Jacobsthal and Bailey-Type Congruences for Rectangular Gaussian Binomial Coefficients*, arXiv:2608.00347v1 (31 July 2026), §6.2 Problem 6.10, printed pp21–22, https://arxiv.org/html/2608.00347v1#S6.SS2. The numbered problem asks whether a natural normalization of the literal rectangular Gaussian coefficient converts the two multiplicative recurrences (6.8),(6.9) into a local additive Pascal-type identity, and whether a corresponding normalized symmetry exists under (C,D)↔(A−C,B−D), allowing an explicit boundary correction.

The exact original coefficient is equation (6.2) for ω=i:
R(A,B;C,D)=∏_{x=A−C+1}^A∏_{y=B−D+1}^B(x+iy) / ∏_{x=1}^C∏_{y=1}^D(x+iy).
The convention at either lower dimension zero is R=1. A,B,C,D are nonnegative integers with C≤A,D≤B, extending the source by its own zero-boundary convention.

Exact organization PR and issue searches for Calderon Problem6.10, Pascal/rectangle, complementary rectangle returned no matching result; broad Calderón complementary was an unrelated nonlinear probe result. External exact title/author/Problem6.10 searches found the original paper and review, no matching solution. The original P6.9 Barnes representation, previous C6.3–6.5 and adjacent-scale P6.6 are distinct and not claimed here. Priority is bounded, not absolute. The weighted identities below are an explicit new natural lower-size normalization and exact obstruction to unit coefficients within that class; no claim that arbitrary A,B-dependent normalizations are uniquely determined.

## Main construction

Define the literal rectangle factorial F(C,D)=∏_{x=1}^C∏_{y=1}^D(x+iy), and L(C,D)=(C!)^D(D!)^C. Use the symmetric-in-lower-sizes ordinary factorial normalization
U(A,B;C,D)=[F(C,D)/L(C,D)]R(A,B;C,D)
=∏_{x=A−C+1}^A∏_{y=B−D+1}^B(x+iy) / [(C!)^D(D!)^C].
It depends only on the arithmetic lower rectangle, not upper A,B, and uses the standard factorial once for every row and once for every column. U=1 at C=0 or D=0. It is invariant under the natural row/column phase exchange: each row is an ordinary generalized falling factorial divided by C!, and each column similarly divided by D!, with the intrinsic complex unit i when changing lattice direction. This is a natural normalization, not a normalization made out of the target recurrence or a ratio of desired answers.

### Exact local additive identities in both directions

For C,D≥1 and C≤A,D≤B, put
P_D(t)=∏_{y=B−D+1}^B (t+iy),
Q_C(t)=∏_{x=A−C+1}^A (x+it).
Then the two genuinely two-term weighted Pascal identities are
U(A+1,B;C,D)=U(A,B;C,D)+K_A(A,B;C,D)U(A,B;C−1,D),
K_A=[P_D(A+1)−P_D(A−C+1)]/[C^D D!];

U(A,B+1;C,D)=U(A,B;C,D)+K_B(A,B;C,D)U(A,B;C,D−1),
K_B=[Q_C(B+1)−Q_C(B−D+1)]/[D^C C!].

The coefficients are explicit polynomial divided differences of a single boundary strip and contain no ratios of rectangular coefficients. In particular,
K_A=(1/[C^{D−1}D!]) Σ_{j=1}^D [∏_{ℓ<j}(A+1+i y_ℓ) ∏_{ℓ>j}(A−C+1+i y_ℓ)],
where y_j=B−D+j, and analogously
K_B=(i/[D^{C−1}C!]) Σ_{j=1}^C [∏_{ℓ<j}(x_ℓ+i(B+1)) ∏_{ℓ>j}(x_ℓ+i(B−D+1))],
x_j=A−C+j. Hence the A-direction coefficient becomes 1 when D=1 (ordinary one-row Pascal for a generalized binomial), and the B-direction coefficient becomes i when C=1. Multiplying U by i^(−CD) removes that intrinsic unit in the B-oriented normalization and gives coefficient 1 in that one-column case. For a genuine 2D rectangle the recurrence is weighted, not an unweighted standard Pascal identity.

Proof: The numerator rectangle for U(A,B;C−1,D) omits the leftmost column of that for U(A,B;C,D). The numerator rectangle for U(A+1,B;C,D) instead adds the rightmost column to U(A,B;C−1,D). The factorial denominator ratio is L(C,D)/L(C−1,D)=C^D D!. Therefore:
U(A,B;C,D)=P_D(A−C+1) U(A,B;C−1,D)/(C^D D!),
U(A+1,B;C,D)=P_D(A+1) U(A,B;C−1,D)/(C^D D!).
Subtract the two. The B recurrence follows by the same argument with the bottom/top rows and L(C,D)/L(C,D−1)=D^C C!. The explicit divided-difference sums follow by telescoping ∏u_j−∏v_j, whose j-th contribution is (u_j−v_j)∏_{ℓ<j}u_ℓ∏_{ℓ>j}v_ℓ. Differences u_j−v_j are C and iD respectively. This is exactly the local additive replacement of the source multiplicative successive-quotient identities.

### Sharp obstruction to removing the weights by any lower-size-only normalization

Let V(A,B;C,D)=n(C,D) R(A,B;C,D) for arbitrary nonzero complex n(C,D), independent of A,B, with no restriction to our normalization. Assume the unit-coefficient A-direction recurrence
V(A+1,B;C,D)=V(A,B;C,D)+V(A,B;C−1,D)
is to hold identically for all upper A≥C at fixed C≥1,D≥2,B≥D. All original Gaussian factors are nonzero; dividing by the nonzero preceding rectangle gives the necessary coefficient
[n(C,D)/n(C−1,D)]·[P_D(A+1)−P_D(A−C+1)] /∏_{y=1}^D(C+iy) = 1.
But P_D(t) is monic degree D, so its translated difference has degree D−1 with leading coefficient D C≠0. The left side is a nonconstant polynomial of A of degree D−1 and cannot equal 1 for infinitely many integers A. Thus no lower-size-only nonzero normalization can make the ordinary unweighted two-term recurrence hold across genuine 2D rectangles. Similarly a unit-weight B-direction recurrence is impossible for C≥2 (leading coefficient i^C C D≠0). This is a precise obstruction, not an assertion about unrestricted upper-parameter-dependent normalizations which could artificially change the problem. It explains why the explicit polynomial boundary weights above are necessary in the natural normalization class.

## Exact complementary rectangle symmetry with explicit boundary correction

For a nonnegative width a and integers u,v with nonnegative endpoints define oriented strip
S(a;u,v)=∏_{x=1}^a∏_{y=u+1}^v(x+iy) for u≤v; for u>v define S(a;u,v)=S(a;v,u)^{−1}. Equivalently S(a;u,v)=F(a,v)/F(a,u). The unit factors are all nonzero. The factorial-normalized U satisfies the exact complement relation
U(A,B;C,D) = B(A,B;C,D) U(A,B;A−C,B−D),
where the explicit boundary correction is
B= [S(C;D,B) S(A;B−D,D) / S(A−C;B−D,B)] · [L(A−C,B−D)/L(C,D)].
This uses only full boundary strips and ordinary factorials; it does not refer to an unknown rectangular coefficient. It is valid including zero-lower boundaries.

Proof: The translated numerator rectangle factors by inclusion–exclusion into
P(A,B;C,D)=F(A,B) F(A−C,B−D)/[F(A−C,B) F(A,B−D)].
Divide by the analogous formula with (C,D) replaced by (A−C,B−D), and then by the factorial normalizations. The quotient becomes
[F(C,B)F(A,D)F(A−C,B−D)/(F(C,D)F(A−C,B)F(A,B−D))] · [L(A−C,B−D)/L(C,D)],
which is exactly the strip expression. Since it equals a complement ratio, B(A,B;A−C,B−D)=B(A,B;C,D)^{-1}.

If an exactly symmetric coefficient is preferred instead of retaining the Pascal normalization and displaying the correction, the following independent explicit symmetric normalization works without square-root or branch choices:
V_sym(A,B;C,D)= [F(C,D)^2/(F(C,B)F(A,D))] R(A,B;C,D)
= F(A,B)F(C,D)F(A−C,B−D) /
  [F(C,B)F(A−C,B)F(A,D)F(A,B−D)].
The expression on the right is manifestly invariant under simultaneous replacement (C,D)↔(A−C,B−D). This correction normalization and the factorial Pascal normalization are not asserted to be the same; the latter has the explicit strip correction above and the former exact symmetry. Both use literal source products and preserve nonzero Gaussian rational arithmetic. No uniqueness of "natural normalization" is claimed.

## Exact evidence

Pure integer-pair / exact Fraction replay directly regenerates the literal R products, then independently evaluates the normalized coefficients, both local Pascal identities, each polynomial divided-difference telescoping sum, the oriented boundary corrections and the exact symmetric normalization. All 1,296 A-direction and 1,296 B-direction positive-lower panels pass; 2,592 divided-difference checks; 1,936 complement and 1,936 exact symmetry panels including zero-lower cases; 640 boundary controls; 105 nonconstant-polynomial degree checks via exact finite differences (leading D!·C after D−1 differences). Untouched Python EXIT0 RESULT PASS. The nonexistence proof is analytic polynomial degree, not inferred from the finite checks.

Scope: affirmative solution to the weighted local additive Pascal-type and complementary-symmetry requests with transparent normalizations, plus rigorous impossibility of unweighted unit-coefficient two-term identities within all lower-size-only nonzero rescalings. It does not claim unrestricted uniqueness or rule out upper-parameter-dependent artificial rescalings. The two-dimensional Vandermonde/generating-function Problem6.11 is distinct and is not claimed solved here. No native module for these particular normalized formulas is claimed in this dossier.
