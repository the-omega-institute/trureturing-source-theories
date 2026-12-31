# Arbitrarily ill-posed square CP factor reconstruction on the strictly positive order-five boundary

**Theorem (strong affirmative answer to the intended Pfeffer–Samper Problem 6.2).** For each real epsilon>0 there exist two distinct rational, trace-one, positive definite, strictly entrywise positive, completely positive 5-by-5 matrices A and A' on the boundary of CP_5, both of cp-rank 5 and each having exactly one square nonnegative Gram factorization up to permutation of columns, such that
||A-A'||_F < epsilon,
but for **every** nonnegative square factor B of A, and every nonnegative square factor B' of A',
||B-B'||_F > 1/10.
In particular no uniform continuity modulus for the factor-orbit inverse exists on the trace-one strictly positive boundary.

**Original statement and interpretation.** Pfeffer and Samper, *The Cone of 5×5 Completely Positive Matrices*, Discrete & Computational Geometry 71 (2024), 442–466, [DOI](https://doi.org/10.1007/s00454-023-00620-y), [arXiv:2108.11928](https://arxiv.org/html/2108.11928), §6, Problem 6.2, asks whether arbitrarily close boundary matrices can have factors separated by a fixed numerical tolerance 10^(-3). The display literally contains BB^T and B'B'^T inside the norm; those equal A and A', so that literal display is trivially impossible for epsilon<=10^(-3). The paragraph immediately before discusses large changes in entries of factor matrices, and immediately after discusses distance between the permutation orbits of the square factors. Our theorem answers exactly this intended nontrivial question, quantitatively and even after normalization, including the strongest all-orbit interpretation. The printed product-norm tautology is not a separate KPI.

## 1. Rational copositive exposure

Index rows and columns 0,...,4 cyclically. Let 0<t<1/100, choose theta with sin(theta)=3/5 and cos(theta)=4/5, and eta=2 arctan(t). Put (theta_0,theta_1,...,theta_4)=(theta,eta,theta,theta,theta). Write
s=(3/5, 2t/(1+t^2), 3/5,3/5,3/5),
c=(4/5,(1-t^2)/(1+t^2),4/5,4/5,4/5).
They are the respective sines and cosines. The sum of the five angles is less than pi because tan((pi-4theta)/2)=7/24 and t<7/24 (the angle pi-4theta is positive; cos(4theta)=-527/625, sin(4theta)=336/625).

Define the symmetric matrix T by T_ii=1, T_{j,j+1}=-c_j, T_{j,j+2}=c_j c_{j+1}-s_j s_{j+1}, for all cyclic j, with symmetry to the opposite entries. This is precisely the Hildebrand family in the primary source, Pfeffer–Samper Theorem 2.1(4) (Hildebrand 2012 extreme rays of the CP-dual cone). Their Theorem 2.8 also identifies its zero rays. We give an entirely explicit copositivity and zero-support argument below, to avoid relying on angle-index conventions in their printed matrix.

For every consecutive triple j,j+1,j+2, the principal T is the Gram of the two-dimensional unit vectors (1,0), (-cos(theta_j),sin(theta_j)), (cos(theta_j+theta_{j+1}),-sin(theta_j+theta_{j+1})). It is PSD of rank 2. Its positive kernel ray has coefficients (s_{j+1}, s_j c_{j+1}+c_j s_{j+1}, s_j). Denote its lift to five coordinates by v_j. Every principal pair has positive determinant (each relevant angle is strictly between zero and pi).

Here are exact determinants of every nonconsecutive triple. Four triples 013,023,024,134 have common determinant
D_A = -4(3t-4)(3t+4)(24t-7)/(625(1+t^2)^2).
Triple 124 (type B) has determinant
D_B = 4(24t-7)(24t+7)/(625(1+t^2)^2).
Both are strictly negative. Each larger support contains a nonconsecutive triple and therefore cannot be PSD.

For a direct COP proof, suppose a negative minimum of x^T T x on the simplex x>=0, sum x=1 exists, and let I be its strictly positive support. If T_I is PSD there is no negative value. Otherwise T_I is invertible: the nonconsecutive triple determinants above and the following four-support determinants establish this. In lex order (0123,0124,0134,0234,1234), determinants are
-16 t^2(24t-7)^2/[625(1+t^2)^4],
-36(24t-7)^2/[15625(1+t^2)^2],
-36(3t+4)^2(24t-7)^2/[390625(1+t^2)^2],
the same third expression,
the same second expression.
The full five determinant is -16(3t+4)^2(24t-7)^3/[390625(1+t^2)^4], nonzero. Stationarity would give T_I x=lambda 1, where lambda=x^T T_I x<0. Consequently, with b=T_I^{-1}1 and q=sum b_i we have lambda=1/q and x=lambda b.

For type A triples, q=-(729t^4+270t^3+873t^2+870t-31)/[(3t-4)(3t+4)(24t-7)]>0: the numerator is negative at 1/100, hence negative throughout (0,1/100), and denominator is positive. For type B, q=25(36t^2+11)/[(24t-7)(24t+7)]<0, but b's coordinate indexed 4 is 25(18t^2-7)/[(24t-7)(24t+7)]>0, contradicting positivity of x=lambda b. For the five four-supports in the same order, q equals
-(1+t^2)(81t^2+30t+16)/[t^2(24t-7)],
-50(6t+5)/(24t-7),
-50(18t^2-15t+38)/[(3t+4)(24t-7)],
the same third expression,
the same second expression.
All are strictly positive. For full support, q=-25(108t^3+54t^2+108t+79)/[(3t+4)^2(24t-7)]>0. Thus no negative minimum is possible. This proves copositivity without any classification assumption.

If a nonzero vector x>=0 is a zero of T, its principal submatrix on its **positive** support I must be PSD and singular: both positive and negative sufficiently small coordinate perturbations on this support remain nonnegative, so their quadratic evaluation forces first derivative zero and nonnegative second derivative for every direction. Singles and pairs are PD, nonconsecutive triples have negative determinant, and every larger support contains such a triple. Therefore I is a consecutive triple, and its one-dimensional kernel is exactly the positive ray v_j already given. Thus every nonzero nonnegative zero of T is one of the five stated rays.

All the preceding determinant, inverse-sum and kernel identities are exact rational function identities, verified by the attached symbolic replay (SymPy exact Rational arithmetic, no numerical assumptions).

## 2. Two positive definite CP matrices and their unique square factors

The matrix V=[v_0 ... v_4] is explicitly
[
 [2t/(1+t^2),0,0,3/5,24/25],
 [(8t+3(1-t^2))/(5(1+t^2)),3/5,0,0,3/5],
 [3/5,(8t+3(1-t^2))/(5(1+t^2)),3/5,0,0],
 [0,2t/(1+t^2),24/25,3/5,0],
 [0,0,3/5,24/25,3/5]
].
Its determinant is 648 t (24t-7)^2 / [390625(1+t^2)^2], strictly positive.

Set g_0=(5/3)v_0 and g_1=(5/3)v_1, or explicitly
g_0=(u,v,1,0,0),     g_1=(0,1,v,u,0),
u=10t/[3(1+t^2)],    v=[8t+3(1-t^2)]/[3(1+t^2)].
Both have the same squared norm. Take
B=[g_0,8 g_1,10 v_2,10 v_3,10 v_4],
C=[4 g_0,7 g_1,10 v_2,10 v_3,10 v_4].
Unnormalized Gram matrices A0=BB^T and A1=CC^T are rational for rational t, SPD because V is invertible and all weights positive, and strictly positive entrywise because all triples have strictly positive coordinates on their supports and every unordered pair of vertices belongs to at least one cyclic triple. Both are on the CP boundary because T is nonzero copositive and pairs to zero with both A0,A1. Their cp-ranks are five, by ordinary rank and the displayed factors.

For any square nonnegative factor X of A0, each of its five columns must be a nonnegative zero of T, since the sum of their nonnegative quadratic evaluations equals <T,A0>=0. Each column is nonzero by rank and lies on one of the five rays, and each ray must occur exactly once, or the rank would be <=4. Since V is invertible the squares of the five multiplicative weights are determined by V^{-1}A0 V^{-T}, a diagonal matrix. Positivity uniquely determines the weights. Thus X is B up to permutation. The identical argument applies to C for A1. This proves uniqueness for actual square nonnegative factors, not just one chosen representative, and uses no claim about wider decompositions.

Set H=Tr A0=Tr A1 (exact equality, since 1^2+8^2=4^2+7^2=65 and ||g_0||=||g_1||). The normalized matrices A=A0/H, A'=A1/H retain all conditions above, with square factors B/sqrt(H), C/sqrt(H). A0-A1=15(g_1 g_1^T-g_0 g_0^T), nonzero from its (0,0) entry -15 u^2. Both converge as t→0 to the same Gram matrix, since g_0=g_1 at t=0; the common trace at the limit is 15562/25.

## 3. Uniform strict factor gap on trace-one sections

For 0<t<1/100, 0<u<4t and 0<v-1<3t, so sqrt(2)<=||g_j||<2 (direct squared-norm computation). In particular ||g_0-g_1||_2^2=2u^2+2(v-1)^2<50t^2 and its norm is <8t. Hence
||A0-A1||_F <=15 (||g_0||+||g_1||)||g_0-g_1|| <480t.
The other three rays each have squared norm 1026/625, so
H=65||g_0||^2+300(1026/625), and 400<H<800.
Thus normalized ||A-A'||_F<2t.

For any column permutation p of C, its first column (whichever original column is selected) has norm strictly greater than 5: the first two original columns have norms at least 4 sqrt(2) and 7 sqrt(2), and each of the remaining three has a coordinate of magnitude 6. The first column of B has norm less than 2. The reverse triangle inequality therefore gives ||B-Cp||_F>3 for EVERY permutation. After trace normalization,
||B/sqrt(H)-Cp/sqrt(H)||_F >3/sqrt(800)>1/10.
Independent permutations on both factors reduce to the same relative permutation by Frobenius invariance. Finally pick any rational 0<t<min(1/100,epsilon/2), which exists by density of Q. All claims follow.

## 4. Priority, evidence and limits

Targeted primary and repository searches for the authors' Problem 6.2, the CP5 factorization ill-posedness question and Hildebrand ill-conditioning found the original 2024 paper and no later solution. Exact live org PR searches for "Pfeffer" "Samper" "6.2", "Hildebrand" "ill-conditioned", "CP5" "factor" "ill-posedness", and "Pfeffer" "ill-posed" returned no matches. This is bounded priority evidence, not an absolute guarantee. The use of the classical Hildebrand family is explicitly credited; the particular two coalescing rays, equal-square distinct splits 1/8 versus 4/7, and normalized all-permutation quantitative separation are the new proof. The direct copositivity proof also makes the construction self-contained.

This is one independently stated public problem about ill-posedness, not a second rational CP conjecture, and not a duplicate of the prior min-order or min-rank results. No global-first claim is made for existing CP geometry. The exact replay checks all determinant/linear-system identities symbolically and eight rational parameter panels with 960 different factor-permutation distances, positive Gram entries, invertibility, exposure, trace equality, exact separation and closeness. Replay /agent_notes/dec31-cp5-factor-illposedness-replay.py. Written proof plus exact replay, no native Lean claim.
