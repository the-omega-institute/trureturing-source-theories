# Quantitative lower minus mass for a single externally unbiased ray

<a id="generic-v1"></a>

Prospective target: make the compactness-only arbitrary-ray lower bound of source-theories #1620 explicit, using actual quaternionic physical data. Current protected trureturing dev 80a01398af8dae80a6ebab58716ef5c65ed5a83c, source dev bbd32fc2adc1e68592ccbde94c1dd7e71ab2de6b, books dev 093c9813876559f1751de7f4a753da563ef9007b inspected; no matching new lower-bound source found in the accessible MUB search. Actual prior proofs #1613 (fixed+swapped chart), #1617 (single-ray upper bound), #1620 (zero boundary obstruction) and the native exact quaternion core supply the notation. This proof provides a new explicit lower bound for arbitrary single rays, not a sharp optimum or a general MUB6 result.

## Theorem (explicit quantitative exclusion)

Consider three actual mutually unbiased complex bases in dimension six of the normalized fixed+swapped common-Kramers type of #1620. Thus the quaternion plus/minus dimensions of the row-swap involution are two and one, and each prior basis has a fixed quaternion line with its two literal Kramers rays and two swapped complex ray pairs as in #1620. For every individual unit complex ray d unbiased to all eighteen actual prior rays,

  1/64800000000 < ell := ||P_- d||² < 20000/40221.

The upper bound is prior #1617. The new lower bound holds without assuming a fourth basis, or the external ray having any supplied symmetry. It is a conservative rational stability margin and is not presented as sharp. It applies to the broader exact normalized fixed+swapped family, hence the actual repeated-row triple. We prove the lower inequality.

Let t=1/100. Assume for contradiction ell≤1/64800000000=t^4/648. Then q=1−ell>0. Denote the three prior fixed lines by f_i and the prior plus/minus swapped orbit lines by s_i,w_i (i=1,2,3), retaining the actual physical complex Kramers orientations and representative phases as in #1620.

## 1. Exact virtual tetrahedron and approximate external axis

In plus H² write W_i=2P_{f_i}−Id, in the real vector space of traceless quaternion Hermitian matrices with dot product (1/2) Re Tr(XY). Pairwise fixed quaternion squared overlaps are exactly 1/3, so W_i unit and W_i·W_j=−1/3 for i≠j. The sum Z=W_1+W_2+W_3 has norm one. Any traceless Hermitian 2×2 quaternion matrix is [[a,z],[conj z,−a]], with a real; its square is (a²+|z|²)Id and its norm squared in this real inner product is a²+|z|². Thus W_*:=−Z is a unit traceless Hermitian involution and (Id+W_*)/2 is an actual quaternion rank-one projection, defining a virtual fixed line f_0. Since W_*·W_i=−1/3, the four lines f_0,f_1,f_2,f_3 form an exact quaternionic tetrahedron.

Use precisely the quaternion gauge of #1620 Section2 on THESE four lines, not on an approximate one. Namely take f_0=(1,0); the other lines have coordinate representatives f_i=(1/sqrt(3),sqrt(2/3)omega^i), i=1,2,3, with orthogonal complements s_i=(−sqrt(2/3)omega^(−i),1/sqrt(3)). The three second coordinate unit quaternions have dot−1/2, sum zero, and can be made 1,omega,omega² by a second-row unit quaternion action and simultaneous conjugation; actual physical right phases remain free and tracked.

Let d_+=P_+d/sqrt(q), a unit quaternion line representative. Since d is unbiased to BOTH actual fixed complex rays of each prior f_i, its squared quaternion overlap with f_i equals 1/3. Hence |<f_i,d_+>_H|²=1/(3q). For W=2P_{d_+}−Id, we have
  W·Z=2/q−3,
so |<f_0,d_+>_H|²=(1−W·Z)/2=2−1/q. In particular the exact complex orthogonal projection of d onto the virtual quaternion line f_0 has squared norm
  ||P_{f_0}d||² = q(2−1/q)=1−2ell.

Normalize this projection to a unit complex ray d'=P_{f_0}d/sqrt(1−2ell). Its inner product with d is real positive sqrt(1−2ell). For every unit complex ray r,
  | |<r,d'>|²−|<r,d>|² | ≤ sqrt(2ell).
For completeness, for any two unit vectors with positive real overlap c, their rank-one projector difference is zero outside their at-most-two-dimensional span, and on that span has trace zero and determinant −(1−c²). Its operator norm is sqrt(1−c²), which bounds the displayed expectation difference. The c=1 case is trivial.

Retain the actual prior fixed Bloch axes n_i and their actual transported plus orbit axes m_i' of #1620. The virtual ray d' defines a unit Bloch orientation n_0 on f_0. It is not assumed exactly unbiased. For a quaternion overlap of squared norm p, the difference between the two actual complex component masses is p times the signed Bloch transported dot, as in #1620 (the i-component of h i conj h for h=a+bJ is |a|²−|b|²). Thus if one of the complex masses differs from p/2 by at most delta, the dot magnitude is at most 2delta/p.

For f_0-f_i the exact quaternion mass is 1/3, so the actual d' complex overlap with a fixed ray differs from 1/6 by at most sqrt(2ell), and
  |n_0·n_i| ≤ epsilon := 6 sqrt(2ell).

For f_0-s_i the quaternion mass is 2/3. The actual swapped orbit ray is (s_{i,a}±w_{i,a})/sqrt(2), and d' is pure plus, so its squared overlap is half the squared complex overlap with s_{i,a}. The latter differs from 1/3 by at most 2sqrt(2ell). Hence in the transported convention m_i'=Ad(<f_0,s_i>/|<f_0,s_i>|)m_i,
  |n_0·m_i'| ≤ epsilon.
By our rational ell assumption epsilon²=72ell≤t^4/9, hence epsilon≤t²/3. No approximate MU assumption on the actual prior three sets is introduced.

The exact prior physical equations themselves are unchanged: with D=diag(−1,−1,1),
  n_i·D n_j=0  (i≠j),
and m_i' is perpendicular to the two OTHER fixed axes rotated by respectively +pi/3 and −pi/3 around z. The latter is the literal ratio <f_j,s_i>/<f_0,s_i>=(1−omega^(i−j))/sqrt(3), with opposite arguments ±pi/6; the physical prior fixed-versus-swapped overlap masses give exact phase orthogonality. These equations require no external exact flatness.

## 2. Two elementary stable geometric facts

(A) If u is a real unit vector, L a line spanned by a unit v, and p=||P_{L^perp}u||≤1/4, then after a sign choice for v,
  ||u−v|| ≤ (51/50)p ≤ (21/20)p.
Indeed the exact squared distance is 2(1−sqrt(1−p²))=2p²/(1+sqrt(1−p²)). Since sqrt(1−p²)≥sqrt(15/16)>19/20, the multiplier is ≤40/39 < (51/50)². We use the looser 21/20 factor for real axes. The same identity holds for choosing the nearest complex phase to a unit vector on a complex line, whenever the orthogonal residual has norm p.

(B) If p_1,p_2 are real unit vectors with |p_1·p_2|≤c<1, projection P onto their span satisfies
  ||P u||² ≤ (|u·p_1|²+|u·p_2|²)/(1−c).
Indeed their Gram matrix has eigenvalues 1±|p_1·p_2|; the exact projection formula gives this bound from its inverse.

For the exact null line n=(1,0,1)/sqrt(2) and m=(−2,0,1)/sqrt(5), the two vectors p_±=R_z(±pi/3)n have dot 1/4, span m^perp, and m·p_±=0. Also |n·m|=1/sqrt(10)<1/3, and their span is the xz-plane. These are exact finite geometric controls.

## 3. Quantitative fixed and orbit axis alignment

Take the three orthogonal projections of n_i onto the plane n_0^perp. They are three vectors in two dimensions and hence linearly dependent. Choose nonzero real coefficients z_i in their kernel normalized by max |z_i|=1. Then sum z_i n_i = lambda n_0 for some lambda with |lambda|≤3epsilon, since each |n_0·n_i|≤epsilon. For an index of maximal |z_i|, dot this equality with D n_i. The other two exact cross terms vanish, leaving
  |n_i·D n_i| = |lambda n_0·D n_i| ≤3epsilon≤t².
Relabel this index as 1 for the estimates; the two rotations of other axes remain opposite regardless of the cyclic labels.

Write d_1=n_1·D n_1. Since |d_1|≤t²<1, both its horizontal and vertical components are nonzero. After a sign choice of this projective fixed axis and a common choice of horizontal coordinates (rotating about z), write n_1=(h,0,z) with h,z>0, h²+z²=1, z²−h²=d_1. Each coordinate differs from 1/sqrt(2) by at most |d_1|/sqrt(2), by factoring the difference of squares. Thus
  ||n_1−n||≤t²,    ||v−n||≤t²,  v=(z,0,h).

The other two n_i belong to (D n_1)^perp=span(v,y), where y=(0,1,0); write n_i=a_i v+b_i y with a_i²+b_i²=1. Their exact mutual D-orthogonality becomes
  −d_1 a_2 a_3−b_2 b_3=0.
Thus at least one of |b_2|,|b_3| is ≤t, since their product has magnitude ≤t². Rename those two for the estimates so the smaller is |b_2|, and choose the sign to make a_2≥0. Fact (A) yields
  ||n_2−n||≤(21/20)t+t²=(53/50)t.

Now m_3' is perpendicular to the two rotations through opposite angles ±pi/3 of n_1 and n_2, which are within t² and (53/50)t of the corresponding p_+,p_- in either order. So its inner products with those ideal directions have absolute values at most those distances. Fact (B) with c=1/4 bounds its orthogonal projection onto their span by
  ||P_{m^perp}m_3'||²≤(4/3)(t^4+(53t/50)^2)<(5t/4)^2.
The residual is certainly below 1/4. By sign choice and fact(A), choose the representative on its projective line with
  ||m_3'−m||≤(21/20)(5t/4)=(21/16)t.
The sign is immaterial for the external absolute dot condition.

Consequently |n_0·n|≤epsilon+t²≤(4/3)t²=t/75, and
  |n_0·m|≤epsilon+(21/16)t≤(4/3)t.
Using the exact span(n,m)=xz and |n·m|<1/3, fact(B) gives
  ||P_{xz}n_0||²≤(3/2)((t/75)^2+(4t/3)^2)<(5t/3)^2.
After a sign choice of n_0 (used only in these absolute estimates), fact(A) gives ||n_0−y||≤(7/4)t.

For BOTH n_2,n_3, therefore |b_i|=|n_i·y|≤epsilon+(7/4)t≤(9/5)t. Orient their projective axes with a_i≥0. Fact(A) now gives
  ||n_i−n||≤(21/20)(9t/5)+t²=(19/10)t,
and n_1 already obeys this larger bound.

Finally for EVERY prior transported plus orbit axis m_i', both exact rotated other n_j are within (19/10)t of their ideal p_+,p_-. Applying fact(B), then (A), after sign choices of the m_i' gives
  ||P_{m^perp}m_i'||²≤(4/3)*2*(19t/10)^2 <(25t/8)^2,
  ||m_i'−m||≤(21/20)(25t/8) <(33/10)t.

All uses of fact(A) have residual ≤1/4 (the largest upper bound is 25t/8=1/32). This handles the would-be singular/null axis configurations quantitatively without dividing by any near-singular restriction of D. The sign choices for fixed pairs are actual label swaps or mathematical projective representative choices. The signs for orbit axes can be enacted as simultaneous swaps of the actual plus AND minus Kramers labels, as in #1620.

## 4. Quantitative actual quaternion phases

Choose a fixed unit quaternion q_m with Ad(q_m)i=m; its free right complex phase is chosen exactly as in #1620 so the target cyclic quaternion
  A_* = conj(q_m)(1/2+i/(2sqrt(3)))q_m
      = a_*+b_* J,
  a_*=1/2+i/(2sqrt(15)), b_*=1/sqrt(15) real positive.
For each actual transported orbit axis m_i', choose a unit quaternion t_i realizing this axis, representing the actual oriented complex ray via the physical plus representative s_i omega^i t_i. The formula uses the exact transport <f_0,s_i>=−sqrt(2/3)omega^(−i). Each t_i is determined up to a right complex unit phase. Choose that phase to maximize its real inner product with q_m: the squared scalar-complex component of conj(q_m)t_i is (1+m·m_i')/2 = 1−||m_i'−m||²/4. Choosing its complex phase real nonnegative makes the exact quaternion representative distance at most
  ||t_i−q_m||≤(51/100)||m_i'−m||,
by fact(A)'s sharper factor applied with residual p=||m_i'−m||/2. The phase chosen for the actual s representative is applied simultaneously to the actual w representative (multiply the initial swapped ray and its T image by the same phase), so all literal real-cross gates remain true and the actual minus overlap cycle is preserved.

For each i→j successive in the original cyclic order 1→2→3→1, the actual quaternion plus overlap is
  A_ij = conj(t_i) P t_j,  P=−i omega/sqrt(3)=1/2+i/(2sqrt(3)).
Here <s_i,s_j>=−i/sqrt(3) for original cyclic order; the relabeling in the estimates had no effect on those original exact cyclic edges. The norm of P is 1/sqrt(3). Quaternion norm multiplicativity and triangle inequality give
  ||A_ij−A_*||≤(1/sqrt(3))(||t_i−q_m||+||t_j−q_m||)
      ≤(2/sqrt(3))(51/100)(33/10)t <2t=1/50.
The final strict inequality is rational after squaring. Each real coordinate of A_ij is therefore within 1/50 of the corresponding coordinate of A_*.

## 5. Robust minus holonomy contradiction

Write the actual relative minus quaternion B_ij=(r,I,J,K) in real coordinates for the three cyclic edges. Since the w_i are actual unit representatives of the same quaternion minus line, each B_ij has norm one and their oriented product is exactly 1. The actual equal-half orbit gates, in component notation for A=A_ij, are
  r²+I²=2/3−(A.re²+A.imI²),
  J²+K²=2/3−(A.imJ²+A.imK²),
  A.re*r+A.imI*I=0,
  A.imJ*J+A.imK*K=0.
These follow from literal mutual unbiasedness of both signs and both Kramers labels; the off-diagonal complex coefficient has the same sign convention on plus and minus, which cancels in its real-cross equation.

Using the coordinate proximity above,
  A.re>12/25, |A.imI|<3/20,
  A.imJ>23/100, |A.imK|<1/50.
Indeed 1/(2sqrt(15))<13/100 and 1/sqrt(15)>1/4, by exact squared inequalities. Then I²≤r²+I²<2/3−(12/25)^2<4/9, so |I|<2/3. From the first cross equation,
  |r|≤(3/20)/(12/25)*(2/3)=5/24.
Since |K|≤1 by the actual unit quaternion norm, the second cross equation gives
  |J|≤(1/50)/(23/100)=2/23<1/10.

For the three actual minus edge quaternions B_e=r_e+v_e, with v_e their imaginary real 3-vectors, quaternion multiplication gives the scalar part of their product
  r_1r_2r_3−r_1(v_2·v_3)−r_2(v_1·v_3)−r_3(v_1·v_2)−(v_1×v_2)·v_3.
Every ||v_e||≤1. The scalar triple product expanded along the J coordinate has magnitude at most
  sum_e |(v_e)_J| * ||(v_f)_{I,K}|| * ||(v_g)_{I,K}|| ≤3/10,
by the usual two-coordinate determinant/Cauchy inequality, where {e,f,g} is the set of three edges. Thus
  |Re(B_1 B_2 B_3)| ≤ (5/24)^3+3*(5/24)+3/10 <1.
This last strict inequality is exact rational arithmetic. It contradicts the actual cyclic product identity. This completes the explicit lower-bound proof.

## 6. Scope and use

The explicit lower margin 1/64800000000 is intentionally conservative and uniform over the closed normalized fixed+swapped family, including arbitrary single external complex rays; no fourth basis or common Kramers partner is assumed for that ray. This is a quantified form of the zero-boundary obstruction, not the exact optimal constant. For a full fourth common-Kramers frame the previously stronger lower mass 221/40221 from completeness and the upper bound #1617 remains in force; we do not count that as new. The new width applies to arbitrary non-common-Kramers complements or individual rays and gives a compact strictly interior search region for actual fixed+swapped ray compatibility. No general common-Kramers quartet or unrestricted dimension-six MUB claim.

A separate exact arithmetic replay checks all rational error budgets and projection constants, phase-to-axis conversion, and scalar quaternion holonomy bound. It is supplemental to the written proof, not a numerical experiment or search.

Independent nonauthor review verified the actual source #1620 literal physical normalization, #1617 upper bound, virtual rank-one projector identity, both prior-phase rotations, projected-kernel coefficient argument, all axis-error budgets, joint plus/minus phase representative changes and quaternion scalar holonomy. Exact author replay passed 295,806 assertions, 384 admissible unit quaternion panels and 147,456 literal cyclic products. A separate root Fraction implementation recomputed 29 critical inequalities including the exact scalar cap 64561/69120. The full proof is written; native robust quaternion core is separately under formal verification.
