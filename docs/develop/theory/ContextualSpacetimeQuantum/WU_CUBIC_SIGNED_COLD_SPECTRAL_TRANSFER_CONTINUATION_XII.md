# Wu cubic signed cold spectral transfer, continuation XII

Author: The Omega Institute
License: CC-BY-4.0

This volume continues [Continuation XI](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_XI.md).

## 561. A sharp-order hot Hessian exclusion tube

**theorem 561.1 (four physical negative Hessian directions).** For the literal normalized two-mode equal-field Wu cubic deficit, the actual four-dimensional complex CAR tangent space below is strictly negative for the full affine-density Hessian in an explicitly sized tube around the tracial density. The hot tube has radius of order the common inverse-temperature field beta and curvature of order beta squared. Actual nearby four-root states prove the radius order is sharp.

**Proof.**

```text
WU v1 (3.54), TWO EQUAL-ATTAINED CAR FIELDS, s=3
A four-dimensional full-Hessian exclusion with the correct hot joint scale
13 December 2026

RESULT AND SOURCE CORRECTION

The assigned shared checkout is at the exact requested commit
fdd18786774cd911508d2fc8365ad83199965346. No repository was changed.
The original paper calls 3.14 a CONJECTURE, not a theorem. Moreover the
pinned Theory chapter R, Theorem 33.1, already states the full equal-field,
all-complex-PSD cubic sign theorem at every finite temperature. Its proof
expressly joins the historical middle band. XI.553 acknowledges that fact;
its binary-cut counterexample does not retract or disprove R.33.1. Therefore
this attempt does not advertise another closure of an open equal-field
positivity band. It proves the following new quantitative comparison,
including a joint hot-endpoint scale not supplied by the prior generic
full-Hessian bound. External priority and official acceptance are not claimed.

THEOREM. Let beta>0 be finite. Take exactly two CAR modes, both actual
log fields equal to the attained cap beta, and s=3. In occupation order
00,01,10,11 put

 e=|0><1|, X=e+e*, Y=i(e*-e), Z=diag(1,-1),
 J_1=e tensor I, J_2=Z tensor e,
 r=exp(beta/3), d_beta=diag(1,r^3)/(1+r^3), D=d_beta tensor d_beta,
 h=r/[2(r^2-r+1)], d=(r^2-r)/(1+r^3),
 alpha=3(r^2-1)/[4(r^2+r+1)log r].                         (T1)

For any complex Hermitian trace-one density rho, write K=4rho-I and
delta=||K||_op. Introduce the real four-dimensional space

 V=span_R{X tensor Z, Y tensor Z, I tensor X, I tensor Y}.   (T2)

For EVERY rho with delta<=1/4 and EVERY H in V, the FULL AFFINE-DENSITY
Hessian of the literal normalized Wu deficit satisfies

 D^2 Phi_beta(rho)[H,H]/||H||_HS^2
 <= 102 h delta^2+(117/4)d delta
                  -4(alpha-h)/(1+delta),                 (T3)

when H is nonzero. No commutation of rho with H, D, parity, or a projection
is assumed. In particular, if

             delta <= min{beta/100,1/4},                 (T4)

the right side is STRICTLY smaller than

                  -(7/100)h beta^2.                      (T5)

Thus the full 15-dimensional real trace-one Hermitian Hessian has at least
FOUR strictly negative eigenvalues, each below -(7/100)h beta^2 with the
ordinary Hilbert-Schmidt metric. No state in (T4) is a local/global minimum
or a PSD-Hessian first-contact state. These are all-frame statements,
including nonreal, non-rephasable and four-distinct-eigenvalue states.

On the entire nominated middle interval, and also down to the hot endpoint,

          0<beta<=3 log(7/5), delta<=beta/100,

one has the stronger bound

       D^2 Phi_beta(rho)[H,H]<-beta^2 ||H||_HS^2/16.        (T6)

The order beta in the tube radius is optimal: no all-density strictly
negative-Hessian tube about I/4 with radius f(beta) satisfying
f(beta)/beta -> infinity can hold as beta decreases to zero. This is
order optimality, not sharpness of the numerical constant 1/100.

1. ORIGINAL NORMALIZATION AND EXACT SOURCE COMPARISON

All repository paths below have prefix /Users/macstudio/omega/
trureturing-source-theories/. The exact local HEAD equals the requested pin.
certificate.json records hashes of the files actually read, which can be
checked without fetching history or changing the checkout.

[W] Jinsong Wu, Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1. Original cached HTML:
docs/develop/wu-phase-complete-orbit-20261205/occupation-parity/wu-v1.html.
SHA256 c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892.
The original Conjecture 3.14, Remark 3.15 and equations (3.54)-(3.55) were
read, as were the local original-equation excerpts. Wu owns the model,
coefficient, one-mode theorem, proved crossing/tracial cases and sharp
hypercontractivity conjecture.

In the following abbreviations, manuscripts are in
docs/develop/theory/ContextualSpacetimeQuantum/:
 R = WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md;
 Xc = WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md;
 XI = WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_XI.md;
 A = WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md.

R.33.1 already claims every complex PSD input at equal attained fields,
all finite beta, s=3, with exactly scalar equality. Its hot bound is
beta<=29/200, its newer cold bound starts at r=6/5, and its finite
certificate joins the middle. This was not independently rerun here.
R.32.8 supplies a local Gibbs minimum, including the flat first-chaos
directions and their quartic control. A supplies the all-real
repeated-middle sectors. None is claimed anew.

Xc.499-500 supplies the full stationary/Hessian minimum reduction,
commuting spectral Hessians, rank-two cut exclusions and their limitations.
XI.553 supplies the equal-field binary/multilevel separation. XI.555-558
supplies the critical-cap first-contact reduction and two-step root floor.
XI.559 supplies a general noncommuting energy-Hessian upper bound and
negative index three at attained cold caps with 16<=R<=2048, plus a
two-dimensional benchmark. In particular its (3.1)-(3.6) are inherited
full-matrix comparison results. Its general cold-Bloch criterion is not
asserted to fail or to be false here.

The new steps are the exact first-density-derivative cancellation on (T2),
the O(delta^2)+O(beta delta) comparison (T3), the four-dimensional exclusion
for all finite equal fields, and the sharp ORDER of its hot joint scaling.
The generic absolute commutator estimate in XI.559 does not retain this
cancellation: near beta=0 it incurs an O(delta) error against an
O(beta^2) margin. This theorem keeps the full Hessian and the original
CAR signs; it does not infer it from spectral binary tests. The source
comparison is against the specified pinned Wu manuscripts, not an
exhaustive literature-priority search.

Let K_J(B)={J*J,B}/2-J*BJ and

 L_beta=2 sum_j (K_Jj+r^3 K_Jj*)/(1+r^3), G=D^(1/6).

For an original positive invertible input B, set M=GBG, T=Tr M^3. The
original energy and BOTH entropy subtractions are

 E(B)=(9/8)Tr(M^2 G L_beta(B)G),
 H_D(B)=Tr(M^3 log M^3)-T log T-Tr(M^3 log D).

Every faithful density is realized by B=D^(-1/6)rho^(1/3)D^(-1/6), with
T=1. With natural logarithms and ordinary trace, the normalized deficit is

 Phi_beta(rho)=E_beta(rho)-alpha Drel(rho||D),
 E_beta(rho)=9/[4(1+r^3)] sum_j [
 r^3 Tr(rho J_j J_j*)+Tr(rho J_j*J_j)
 -r^2 Tr(rho^(2/3)J_j rho^(1/3)J_j*)
 -r Tr(rho^(1/3)J_j rho^(2/3)J_j*)].                      (1.1)

The minus sign in J_2 is retained throughout, with one common physical
state. Nothing rephases or replaces that jump at fixed input. The smooth
two-sided variations rho+tH are faithful for all sufficiently small |t|,
since delta<=1/4. They correspond to actual positive invertible inputs
B(t)=D^(-1/6)(rho+tH)^(1/3)D^(-1/6).

2. EXACT FIELD DECOMPOSITION AND THE FOUR PHYSICAL RANK-TWO DIRECTIONS

Put F_{u,j}(rho)=Tr(rho^u J_j rho^(1-u)J_j*) and

 Q(rho)=sum_j [F_{2/3,j}(rho)-F_{1/3,j}(rho)].

Let E_0 and Phi_0 denote the same literal model at beta=0, with
alpha(0)=1/2 and D_0=I/4. All pure energy and fixed-Gibbs terms are affine
in rho, so their Hessians vanish. Separating symmetric and antisymmetric
mixed coefficients in (1.1) gives the EXACT full-matrix identity

 Phi_beta''[H,H]=2h Phi_0''[H,H]
       -(alpha-h) Slog''[H,H]-(9/8)d Q''[H,H],             (2.1)

where Slog(rho)=Tr rho log rho. This is not an eigenvalue-only formula.
The log divided difference, or its positive resolvent integral, gives

 Slog''(rho)[H,H]>=4||H||_HS^2/(1+delta).                  (2.2)

Indeed every eigenvalue of rho is at most (1+delta)/4, and every log
divided difference is at least the reciprocal of that number.

Write H=sum v_a C_a in the ordered basis (T2), ell^2=sum v_a^2.
These four C_a are Hermitian anticommuting involutions of trace zero.
Consequently

 H^2=ell^2 I, ||H||_op=ell, ||H||_HS^2=4ell^2.             (2.3)

For ell>0, P_H=(I+H/ell)/2 is an ACTUAL rank-two orthogonal projection.
It need not commute with rho. The Hessian direction is H itself, not a
variation of eigenvalues using a falsely commuting cut. At beta=0 the
generator L_0=sum_j(K_Jj+K_Jj*) is trace preserving and self-adjoint for
ordinary trace, and direct multiplication yields

                       L_0(H)=H on V.                    (2.4)

These finite identities are checked for both literal signed jumps by the
exact replay. They are the source of the cancellation below.

3. THE FIRST DENSITY DERIVATIVE VANISHES ON THE WHOLE FOUR-SPACE

Set p=1/4, rho=p(I+K), and for a density direction H put B=H/p=4H.
At beta=0 the exact expression for energy is

 E_0(rho)=(9/8)p Tr[(I+K)^(2/3) L_0((I+K)^(1/3))].

For ||K||<1 all matrix power series converge in operator norm. The degree
two and three homogeneous terms of Phi_0 are, respectively,

 p/4 Tr[K(L_0-I)K],
 p[-(1/8)Tr(K^2 L_0 K)+(1/12)Tr K^3].                    (3.1)

This follows by the binomial coefficients 1/3,2/3,-1/9 and trace
self-adjointness; the entropy coefficients are 1/2 and -1/6.
The second variation of the degree-two term vanishes for B in V.
In the cubic term, insert K=A+tB, with arbitrary Hermitian A. Using
L_0B=B, the coefficient of t^2 is

 p[-(1/8)Tr(B^2 L_0 A)
   -(1/4)Tr(AB^2)+(1/4)Tr(AB^2)]
                    =-(p/8)Tr(B^2 L_0 A)=0.             (3.2)

The last equality uses B^2 scalar and Tr L_0 A=0. Hence the entire
restricted Hessian Phi_0'' starts at order ||K||^2, for arbitrary complex
A, rather than merely for commuting, real or product density paths.

4. ABSOLUTE MATRIX-SERIES BOUNDS WITH EXPLICIT CONSTANTS

For 0<u<1 let a_n(u)=binom(u,n). The generating function for their
absolute values is

 A_u(x)=sum_n |a_n(u)|x^n=2-(1-x)^u  (0<=x<1).

For u=1/3,2/3, let c_n be the nonnegative coefficients of

 C(x)=A_{1/3}(x)A_{2/3}(x)
     =4-2(1-x)^(1/3)-2(1-x)^(2/3)+(1-x).

In particular c_2=4/9 and c_3=2/9. A word with n factors K has second
directional derivative bounded in operator norm by
n(n-1)delta^(n-2)||B||_op^2. This holds without commutativity: differentiate
each ordered pair of factor positions. Also

 |Tr(A J_j B J_j*)|<=||A||_op ||B||_op ||J_j||_HS^2,
 ||J_j||_HS^2=2, |Tr A|<=4||A||_op.

The two exponents and two modes therefore give the absolute mixed-energy
coefficient 9c_n. The entropy contribution has coefficient 2/[n(n-1)]
for n>=2. Here the common factor satisfies

          p ||B||_op^2 / ||H||_HS^2=1.                   (4.1)

After the exact cancellations (3.1)-(3.2), for delta<=1/4 these bounds give

 |Phi_0''(rho)[H,H]|/||H||_HS^2
 <=sum_(n>=4) n(n-1)[9c_n+2/(n(n-1))]delta^(n-2)
 <=delta^2[(9/2)C''''(1/4)+2/(1-1/4)]
 <=(36760/729)delta^2 <=51delta^2.                        (4.2)

For the penultimate inequality use positive coefficients, or integrate
C'''' twice after subtracting C''(0)+delta C'''(0). Specifically

 C''''(x)=(160/81)(1-x)^(-11/3)
                       +(112/81)(1-x)^(-10/3)
 <=(272/81)(4/3)^4  for x<=1/4.

For Q, its homogeneous terms of degree two agree for both exponents,
so their difference has zero Hessian. The affine terms do not matter.
Bounding the difference by the two absolute series, the analogous
mixed-trace factor is 8. Thus, for arbitrary H in V,

 |Q''(rho)[H,H]|/||H||_HS^2
 <=8[C''(delta)-C''(0)]
 <=8delta C'''(1/4)<= (2048/81)delta <=26delta.            (4.3)

Here C'''(x)=(20/27)(1-x)^(-8/3)+(16/27)(1-x)^(-7/3),
bounded by (4/3)(4/3)^3. When delta=0 both estimates follow by continuity.
Absolute differentiated-series convergence is uniform on ||K||<=1/4,
justifying every differentiation and regrouping. Equations (2.1)-(2.2),
(4.2)-(4.3) prove (T3), including all noncommuting directions claimed.

5. TWO SCALAR FIELD MARGINS, ALL FINITE FIELDS AND THE MIDDLE INTERVAL

Put u=log r=beta/3. Direct simplification gives

 tau=alpha/h=3 sinh u (2cosh u-1)/[u(1+2cosh u)],
 d/h=2tanh(u/2)<=u=beta/3.                               (5.1)

For EVERY u>0 one has the strict inequality

                   tau>1+u^2/2=1+beta^2/18.              (5.2)

Here is an elementary all-parameter proof, not a numerical temperature
grid. Multiply tau-1-u^2/2 by the positive denominator u(1+2cosh u).
Its resulting numerator is

 3sinh(2u)-3sinh u-u-2u cosh u-(u^3/2)(1+2cosh u).

The u and constant terms vanish. Its u^3 coefficient is 1. For n>=2
its u^(2n+1) coefficient is a_n/(2n+1)!, where

 a_n=6*4^n-8n^3-2n-5,
 a_2=23,
 a_(n+1)-4a_n=24n^3-24n^2-18n+5>0  (n>=2).

All coefficients are therefore strictly positive. Convergent entire
series prove (5.2) at every finite positive u.

Divide (T3) by h>0 and use (5.1)-(5.2). Under (T4) its upper bound is
strictly smaller than

 102delta^2+(39/4)beta delta-2beta^2/[9(1+delta)]
 <=[102/10000+39/400-8/45]beta^2
 =-(6307/90000)beta^2<-(7/100)beta^2.                    (5.3)

This proves the all-finite-field assertion (T5). Min-max for a symmetric
quadratic form on the real trace-zero Hermitian space proves the negative
index at least four. A local minimum has PSD Hessian on every such
two-sided direction and is consequently excluded.

For (T6), one can use a stronger field margin on 0<u<=log(7/5):

 alpha-h=[3sinh(2u)-3sinh u-u-2u cosh u]
                                  /[2u(4cosh^2 u-1)].    (5.4)

The numerator has u^3 coefficient 5/2 and all higher odd coefficients
positive. Since cosh u<=37/35, this gives

       alpha-h >=(6125/153036)beta^2>beta^2/25.           (5.5)

Also 2h<=1, d=sinh(u/2)/cosh(3u/2)<=u/2=beta/6.
As log(7/5)<2/5, beta<6/5 and delta<=beta/100<1/4. Substituting in
(T3), and using 4/(1+delta)>=16/5, gives

 Phi_beta''[H,H]/||H||_HS^2
 <=51delta^2+(39/8)beta delta-(16/125)beta^2
 <=-(1483/20000)beta^2<-beta^2/16,                       (5.6)

as required. In particular EVERY beta in (7/50,3log(7/5)) is included.
Neither the continuum field bounds nor the arbitrary-state quantifiers
come from sampling; they are the preceding scalar and matrix proofs.

6. EXACT HOT LIMIT AND THE ORDER-OPTIMAL JOINT SCALE

At rho=I/4, direct differentiation or (2.1) gives, for every H in V,

 Phi_beta''(I/4)[H,H]=4(h-alpha)||H||_HS^2.

The original coefficient and h have the expansions

 alpha=1/2-beta^2/108+O(beta^4),
 h=1/2-beta^2/18+O(beta^4).

Consequently the exact leading full-Hessian quotient is

        -5beta^2/27+O(beta^4).                           (6.1)

The proved estimate retains errors O(delta^2)+O(beta delta), so it
continues this negative margin uniformly when delta<=beta/100. At beta=0
the four directions are flat, so the endpoint cannot be inserted as a
strict negative-index assertion.

For order optimality, take the actual physical Gibbs state D_beta itself.
The inherited local Gibbs theorem R.32.8 makes it a local minimum; thus
its full density Hessian is PSD (also follows from R.33.1). If
t=tanh(beta/2), its exact distance from the center is

              ||4D_beta-I||_op=2t+t^2,
              lim_(beta->0) ||4D_beta-I||_op/beta=1.       (6.2)

This is the largest of the three absolute diagonal deviations of
4D_beta, namely 2t+t^2, t^2 and 2t-t^2. An exclusion ball whose radius
divided by beta diverges would contain D_beta for all sufficiently small
beta, contradicting its PSD Hessian. The theorem's linear joint scale is
therefore of optimal order. No claim is made that 1/100 is optimal, or
that a density Hessian can replace the native deficit value.

7. EXACT PHYSICAL FOUR-ROOT CHECK AND REPLAY BOUNDARY

The replay uses a concrete complex rational unitary, the order-four DFT,

 U=(1/2)[[1,1,1,1],[1,i,-1,-i],[1,-1,1,-1],[1,-i,-1,i]],
 n=(1000,1001,1002,1003), T=sum n_i^3,
 rho_*=U diag(n_i^3/T)U*, r=13/10, beta=3log(13/10).

The four masses are distinct and positive, Tr rho_*=1, and the powers
rho_*^(1/3),rho_*^(2/3) have the exact common factors T^(-1/3),T^(-2/3).
Rational arithmetic proves delta<1/200 and beta>3/4, hence (T4), and
Im(rho_01 rho_12 rho_20)!=0. It is nonreal and no diagonal rephasing
makes it real. Its physical input is D^(-1/6)rho_*^(1/3)D^(-1/6), T=1
in the original normalization; it is faithful and does not commute with D.

replay.py checks the exact signed algebra, all first-chaos basis relations,
the cancellation on all 15 traceless Pauli basis matrices and the full
four-dimensional H space by polarization, the scalar coefficient constants,
the native energy against its directed cells, exact energy Hessians via
matrix divided differences, a strict negative-definite four-space bound
using rational log intervals, and a strictly POSITIVE original deficit
interval for this fixture. The actual rational enclosure is
0.071019779401<Phi_beta(rho_*)<0.071019779402. certificate.json contains
the enclosure and the replay outcome. Numerical eigenvalue signs are not
used as proof.
All logarithms are enclosed by positive-tail rational atanh series after
binary scaling. The finite replay checks corroborate the analytic proof;
they are not an independent human/agent review, Lean verification or
official acceptance. The arbitrary complex/state/temperature statements
are established by sections 2-6.

8. ANSWER TO THE ITERATION QUESTION, QUANTIFIERS, AND CLEANUP

Resolved now: (T3) is a complete full-matrix quantitative inequality on
the four actual rank-two Clifford directions, with exact constants; (T4)
excludes a four-dimensional negative-index tube at EVERY finite equal
attained field, and (T6) provides a uniform middle-interval margin. The
hot joint density/field radius has optimal order beta, rather than the
beta^2 scale produced by discarding the cancellation. This is a finite
physical obstruction to any proof strategy that would impose a PSD full
Hessian at all densities even in that explicit tube. It is a minimum
exclusion theorem, not a negative original deficit.

No NEW positivity quantifier of Wu (3.54) or norm/time assertion is claimed.
The all-state equal-field s=3 positivity target was already claimed at the
pin by R.33.1. Unequal fields at attained caps, arbitrary signs, arbitrary
mode counts, real exponents other than three, and the full conjecture
retain exactly their previous scope. The present theorem retains complex
matrices without restriction, but has exactly two CAR modes, equal actual
fields, attained cap, and exponent three. At each fixed beta the generator
and clock remain Wu's: rate one on Wick coherences, rate two on centered
occupation. The inherited original static derivative is -Phi/(9alpha);
negative curvature is not substituted for the sign of Phi in that formula.

Only the assigned persistent research directory and the explicitly required
runner result/sentinel paths were written. No worktree, repository edit,
remote mutation, Lean build, downloaded source or disposable build tree was
created. Unique proof, checker and exact verification evidence are retained;
there is no owned worktree or temporary research tree requiring cleanup.

END OF PROOF
```

$\square$

## 562. Scope of this addition

The theorem is a quantitative Hessian result on the stated equal-field branch. The existing equal-field positivity is credited separately.

## 追加锚（本行以下为增补区）
