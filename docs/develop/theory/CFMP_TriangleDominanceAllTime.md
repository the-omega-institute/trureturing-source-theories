# Addendum: all-time ordinary Gram under triangle dominance

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent full proof and exact replay review passed. Companion [experiments PR #4101](https://github.com/the-omega-institute/trureturing-experiments/pull/4101), commit `cea603524046403c649f1c179d7376e5742fe4a9`, checks 7,096 abstract cube panels and 1,500 actual Gram panels. Library-first source-theories dev `c4a715af51d109752cb5c2ecd8371bd175350e35`, actual original protected Gram supplier blob `5313a9497d36d1cd06d045384b201594656a0f55` at protected dev `f557e37b7750a6a4193bf9dd8e8f3a4874dd3b58`.

This strengthens source-theories #1499, *Complete true-length ray fan*, without changing its nine angle-limit regimes. In #1499 the proof gave eventual ordinariness for T≥2M and all-time ordinariness for two or three maximal opposite sums. The new result gives all-time ordinariness also in every triangle-dominant or triangle-tied case.

## 1. Actual triangle-dominance theorem

Let a genuine physical length assignment to the six edges of a tetrahedron be strictly positive (not initially assumed ordinary). Suppose one physical face, labeled vertices 0,1,2, has edge lengths L_01,L_02,L_12 whose sum T is at least twice every opposite pair length sum. Write the star lengths from 0,1,2 to vertex3 as p_0,p_1,p_2 respectively. Define

    u_0=(L_01+L_02−L_12)/2,
    u_1=(L_01+L_12−L_02)/2,
    u_2=(L_02+L_12−L_01)/2.

Then L_ij=u_i+u_j, and the three opposite-pair inequalities are exactly p_i≤u_i. In particular each u_i>0. Conversely this representation with p_i≤u_i gives the stated length-triangle inequality. We prove that the actual original length Gram G (diagonal1 and off-diagonal −cosh L_ij) is strictly negative in determinant. Thus the positive length assignment is ordinary. This uses actual real lengths, no upper cap or approximation.

Let C_i=cosh u_i, z_i=tanh u_i, y_i=cosh(p_i)/C_i. All C_i positive and 0≤z_i≤1, 0≤y_i≤1 by the positive length hypotheses and cosh monotonicity. The exact congruence of G by diag(1/C_0,1/C_1,1/C_2,1) has leading triangle block

    B = 2 I_3 − 11^T − z z^T,

because its diagonal is 1/C_i²=1−z_i², and off-diagonal is −cosh(u_i+u_j)/(C_i C_j)=−1−z_i z_j. Its last column above the diagonal1 is −y. Eliminate that last coordinate with a determinant-one block triangular congruence. The remaining 3×3 Schur complement is

    A = 2 I_3 − 11^T − z z^T − y y^T.

For any vector x with sum zero, x·z=x·(z−mean(z)1). For any q∈[0,1]^3,

    ||q−mean(q)1||² = ((q0−q1)²+(q1−q2)²+(q2−q0)²)/3 ≤ 2/3.

To verify the bound, order the three coordinates; consecutive gaps a,b≥0 have a+b≤1, and the numerator a²+b²+(a+b)²≤2(a+b)²≤2. Therefore on the two-dimensional sum-zero plane Cauchy–Schwarz gives

    x^T A x ≥ (2−2/3−2/3)||x||² = (2/3)||x||².

On x=1 we have 1^T A 1=−3−(sum z)²−(sum y)²<0. The real symmetric matrix A therefore has at least two positive eigenvalues (restriction to the sum-zero plane is positive definite) and one negative eigenvalue (the constant direction gives negative quadratic value); as its size is three there are no zero eigenvalues. Hence det A<0. Both congruences preserve determinant sign, so det G<0. By the actual original Gram determinant/angle criterion this is ordinary.

## 2. Direct algebraic certificate of the Schur sign

For independent replay and native scope, the spectral argument has an entirely polynomial proof. The same variance bound follows without ordering: for q_i∈[0,1], q_i²≤q_i and

    1−(q0+q1+q2−q0 q1−q0 q2−q1 q2)
      = (1−q0)(1−q1)(1−q2)+q0 q1 q2 ≥0.

Consequently 3(q0−q1)²+(q0+q1−2q2)²≤4. Put s=z0−z1, t=z0+z1−2z2, S=y0−y1, U=y0+y1−2y2, Z=Σ z_i, Y=Σ y_i. Transform A by the matrix P whose columns are (1,−1,0),(1,1,−2),(1,1,1); det P=6. Its entries are

    a=4−s²−S², d=12−t²−U², b=−(st+SU),
    c=−(sZ+SY), e=−(tZ+UY), f=−3−Z²−Y².

The variance inequality gives 3(s²+S²)+t²+U²≤8, so a≥4/3>0. The exact 2×2 determinant is

    ad−b² = 48−4[3(s²+S²)+t²+U²]+(sU−St)² ≥16.

Moreover a(d c²−2b c e+a e²)=(a e−b c)²+(ad−b²)c²≥0, so the bracket is nonnegative. Therefore

    det(P^T A P)=f(ad−b²)−(d c²−2b c e+a e²)<0,

and det(P^T A P)=36 det A. This proves the sign entirely via polynomial identities and the bounded cube.

## 3. Consequences for all true-length rays and shared carriers

For any pure positive true-length ray l(t)=t w, the comparisons M,T scale linearly with t. If T≥2M the above criterion applies at every t>0. If m≥2, the exact tied maximum theorem in #1499 applies at every t>0 without needing triangle dominance. Combining the two gives a complete **all-time** classification: every positive ray except the strict unique opposite maximum regime (m=1,T<2M) is ordinary for every t>0; in that excluded regime the cell is eventually strictly flat by #1499. This does not assert a single transition or no re-entry within the eventual-flat regime. The distinction is exact for ordinary rays that remain ordinary at arbitrarily large t, and every such ray remains ordinary for its entire positive time domain.

For a finite actual face-paired carrier, a positive shared-length ray is ordinary for every t>0 iff every cell passes one of these two tests. Otherwise an explicitly failing cell is eventually flat. Hence the full global cone of unbounded ordinary rays from the zero-length boundary is the finite union of rational polyhedral cones specified by the prior fan, now with no unknown finite-time obstructions within its ordinary regimes. The result also proves a direct triangle-dominance sufficient condition for a single actual length panel, regardless of scaling, independent of Uemura or other cap criteria.

This is a strengthening of the same #1499 contribution, not an additional independent conjecture-resolution count. The previous literal positive-global-target zero-local-angle ray already had an exact all-time proof; this theorem explains that fact structurally. No full-turn escape or arbitrary curve classification is claimed.

## 4. Evidence

Exact replay independently evaluates the abstract cube variance and Schur determinants, the 3×3 congruence polynomial, the completed square, the actual real-length specialization at rational exponential parameters, the exact 4×4 Gram diagonal congruence and its Schur determinant. It uses no floating point, numerical spectral estimation, or root finding. Classical Minkowski/Gram criterion and hyperbolic addition identities are standard; the new statement is the global triangle-dominant Gram sufficiency and the consequent all-time true-length ray classification.

## 追加锚（本行以下为增补区）
