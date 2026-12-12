# Ordinary Petz marginal noise and boundary testing, continuation XXIV

Author: The Omega Institute
License: CC-BY-4.0

This volume continues [Continuation XXIII](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXIII.md) on the actual noncommuting retained-marginal family.

## 1274. Coherent compression with two transverse vectors

**theorem 1274.1 (attainable physical compression and critical-copy separation).** For the specified physical endpoint-preserving CPTP class, binary-output coherences fill the exact Gram ellipse. Dimension three is necessary and sufficient to retain both independent transverse trace norms. The fixed noncentral qutrit family has the sharp binary score limit and the uniform positive reverse gap at each positive finite critical copy scale stated below. The physical encoder achieves vanishing forward error on that scale.

Proof. The exact operator reduction and physical loss and return calculations follow.

```text
TWO TRANSVERSE VECTORS: EXACT PHYSICAL OUTPUT ELLIPSE, SHARP BINARY
SCORE LIMIT, AND A CRITICAL-COPY REVERSE OBSTRUCTION
12 December 2026. Ordinary finite-dimensional analytical proof.

0. SOURCE, ANTECEDENTS, AND PRECISE STATUS

All shared Theory reads were exact git show reads at
  8a6bc2931828defef1987185b4e2f15b878c2f7f
in /Users/macstudio/omega/trureturing-source-theories. The primary file is
  docs/develop/theory/
  ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXIII.md
with SHA-256 f0b74e8aa7c4d471554837fbbc06f1f3b6be14e8a547e8742e1365d85c81bbf8.
For example the read command, with repository writes disabled, was
  GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0 git -C \
  /Users/macstudio/omega/trureturing-source-theories show \
  8a6bc2931828defef1987185b4e2f15b878c2f7f:docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXIII.md
The exact bytes are retained here in theory-xxiii.pin.txt. source-manifest.json
records the exact pin and SHA-256 of all 24 ordinary-Petz volumes searched.
This was a keyword coverage search of all those volumes, followed by detailed
reading of XXIII 1243--1247, 1262--1273, Base 10, VI 487, XXII 1187. It is
not a claim of exhaustive mathematical comparison with every old theorem.

The latest prior XXIII 1272 already proves the one-transverse-vector binary
endpoint compression and its sharp true-loss and asymptotic-score optimum.
XXIII 1262 supplies the controlled involution construction and irreducibility
method; 1263 supplies genuine entropy subtraction; 1268--1270 supply uniform
encoder derivatives and critical reverse comparisons. These are antecedents,
not results claimed here. Completed kept-subspace/erasure Kraus constructions
are inherited, in particular VI 487.2. Base 10 supplies exact supported
reverse benchmark transport, and XXII 1187 and XXIII 1246 supply conditional
strict-score transfer. No forward identity C(Y)=Y_C is inferred from them.

New relative to these inspected antecedents: the exact reachable ellipse for
TWO independent source/reference transverse vectors; the sharp dimension-three
threshold for retaining both vectors in the specified endpoint class; the
complete scalar formula for every genuine binary-output loss and residual;
and a fixed, quantitatively noncentralizer qutrit example for which the
optimal binary score improves by a fixed amount, but EVERY binary endpoint
encoder has a critical-copy reverse gap with an explicit constant.

This takes the alternative family-classification route in the brief. It is
NOT a solution of unrestricted environmental compression or an above-six
seed. The encoder class is stated explicitly, and no result is asserted for
channels outside it. The small-loss example has fixed faithful marginal and
joint spectral floors, rather than simultaneous spectral/support collapse.
The theorem does not weaken or purport to resolve the universal above-six
quantifier. No external priority, Lean, Oracle, agent review, formal/kernel
verification, repository publication, or official acceptance is claimed.

All traces are ordinary, logs natural, and ||.||_1 is unhalved. Write
d(A,B)=||A-B||_1/2 and f(A,B)=Tr sqrt(sqrt(A) B sqrt(A)) for root fidelity.
Every output register is included in the stated environment dimension.

1. A TWO-VECTOR FAMILY AND THE ACTUAL ORDINARY RETURN

Let E=C|0> direct-sum H, dim H>=2, Pi=|0><0|, V=2Pi-I. Let D>0 on H
have trace 1/2. Set
  T=(1/2)Pi direct-sum D,  eta=0 direct-sum 2D,
  Z=Pi direct-sum (-2D),  H_v=|v><0|+|0><v| for v in H.
Take linearly independent d,f in H, a real q>0, and a>0 such that
  tau=T+a H_d >0,   omega=T+a(qZ+H_f)>0.                    (1)
These are normalized densities. Let
  b=[[p,h],[h,1-p]],  0<p<1,  0<h<sqrt(p(1-p)),
  W=|0><0|_R tensor I+|1><1|_R tensor V,
  sigma=W(b tensor tau)W*,   rho=W(b tensor omega)W*.       (2)
No retained operation is available to the compressor. Put
  k=h/sqrt(p(1-p)), B=sqrt(b) X sqrt(b),
  Q=diag(p,1-p), P=[[p,2aqh],[2aqh,1-p]],
  L=Q^(-1/2)P Q^(-1/2)=I+2aqk X.                          (3)
These P,Q are exactly the retained marginals: Tr tau V=0 and Tr omega V=2aq.
Consequently the ACTUAL ordinary return, residual and loss are
  Y=sqrt(sigma)(L tensor I)sqrt(sigma),
  e=||rho-Y||_1,
  Delta=D(rho||sigma)-D(P||Q)=D(omega||tau)-D(P||Q).         (4)
Undoing W gives the useful exact benchmark identity
  W*YW=b tensor tau+2aqk B tensor sqrt(tau)V sqrt(tau).     (5)
It follows from W*(X tensor I)W=X tensor V and product square roots.
In particular the benchmark is not freely assigned.

When p!=1/2, every member has a genuinely noncentralizer reference:
  ||[sigma,Q tensor I]||_1=2|2p-1|h.                        (6)
Indeed its retained off-diagonal block is h tau V; ||tau V||_1=Tr tau=1.
For q,a,h>0 also [P,Q]!=0. Neither claim requires a limiting tracial Q.

2. EXACT ENDPOINT CLASSIFICATION AND THE TWO-VECTOR CONDITION

For an output E'=C|0'> direct-sum H', define Sep(E,E') to consist of all
environmental CPTP maps C with
  C(Pi)=|0'><0'|,
  supp C(eta) contained in H'.                             (7)
This includes coherent maps and does NOT impose phase pinching. It excludes
channels that mix the two population endpoints into overlapping supports.
For dim E'=2, (7) is exactly the endpoint class of XXIII 1272.

THEOREM A (exact coherent image and minimal dimension).
For every map in Sep(E,E'), there is a linear contraction A:H->H' such that
  C(|v><0|)=|Av><0'| for every v in H.                     (8)
For dim H' >= 1 every contraction A occurs for a CPTP map in Sep(E,E').
If H' is zero, the separated endpoint class is empty. Thus
  ||C(H_v)||_1=2||Av||.
Both independent vectors d,f can retain their full cross-term trace norms
if and only if A is an isometry on span{d,f}. In particular the smallest
possible entire output dimension for retaining both norms is THREE.

For binary output, write alpha=A d, beta=A f as scalars and let
  G=[[<d,d>,<d,f>],[<f,d>,<f,f>]]>0.
The attainable ordered row z=(alpha,beta) is EXACTLY the solid ellipse
  z G^(-1) z* <=1.                                        (9)
All phases and interior points occur. In particular
  max |beta-alpha|=||f-d||.                                (10)
If c=|<d,f>|/(||d|| ||f||), then
  |alpha|^2/||d||^2+|beta|^2/||f||^2 <=1+c,
  max min(|alpha|/||d||,|beta|/||f||)=sqrt((1+c)/2).         (11)
For orthogonal vectors at least one retained norm fraction is <=1/sqrt(2).

PROOF. Choose Kraus maps K_j. Purity of C(Pi) forces K_j|0>=gamma_j|0'>.
Faithfulness of eta on H and its output support in H' force K_j H subset H'.
Thus, for maps A_j:H->H',
  K_j=gamma_j|0'><0|+A_j P_H,
  sum |gamma_j|^2=1, sum A_j* A_j=I_H.
The coherent image is A=sum conjugate(gamma_j) A_j, a contraction by
Cauchy--Schwarz. All Kraus maps intertwine V and V'=|0'><0'|-P_H'.

For the converse take any contraction A and any unit vector u in H'. Use
  K_0=|0'><0|+A P_H,
  K_j=|u><e_j| sqrt(I_H-A*A) P_H,
where (e_j) is an orthonormal basis of H. Their adjoint products sum to
I_E, so they define a channel on ALL input matrices, with no missing trace
or uncounted flag. They satisfy (7),(8). This is a completed Kraus map, not
an isometry on an unspecified input support.

If ||Av||=||v||, positivity of I-A*A gives (I-A*A)v=0. Applying this to d,f
proves isometry on their span and hence dim H'>=2. The partial isometry on
that span, completed by the displayed Kraus maps, attains dim H'=2.
For binary output A is a contraction row. The least squared row norm with
values z on the two columns d,f is zG^(-1)z*. This follows by orthogonal
projection onto their span, or by multiplication by their Gram inverse.
It proves (9), including sufficiency. The linear functional in (10) is
maximized by the row parallel to (f-d)*. For (11), the sum of normalized
rank-one projections onto d,f has largest eigenvalue 1+c. The normalized
sum of the two vectors, after aligning their relative phase, attains equal
squared fractions (1+c)/2. This proves both assertions. END.

3. EVERY GENUINE BINARY LOSS AND SCORE, WITHOUT BENCHMARK TRANSPORT

For any binary endpoint channel let alpha,beta satisfy (9). Intertwining
of every Kraus map with V gives exactly
  tau'=I/2+a H_alpha,   omega'=I/2+a(q V'+H_beta),
  sigma_C=W'(b tensor tau')W'*, rho_C=W'(b tensor omega')W'*,
  Y_C=W'[b tensor tau'+2aqk B tensor sqrt(tau')V'sqrt(tau')]W'*,       (12)
where W' is controlled by V'. Its actual retained marginals are still P,Q.
For a scalar u, H_u=[[0,conjugate(u)],[u,0]]. Put
  s=sqrt(1-4a^2|alpha|^2), w=beta-alpha,
  C_s=b-k s B, R=2a sqrt(q^2+|beta|^2), S=2a|alpha|.
Then sqrt(tau')V'sqrt(tau')=s V'/2, so
  e_C=2a ||q C_s+i |w| b||_1,                              (13)
  e_C^2=4a^2 {q^2 Tr C_s^2+|w|^2 Tr b^2
       +2 det(b) sqrt([q^2(1-k^2s^2)-|w|^2]^2+4q^2|w|^2)}.         (14)
These are exact, not just tangent formulas. To prove (13), undo W' and
remove the phase of w. The residual divided by a is
  [[q C_s,|w|b],[|w|b,-q C_s]].
A fixed environmental unitary sends it to an off-diagonal matrix with
blocks qC_s+i|w|b and its adjoint. For a 2x2 matrix M,
||M||_1^2=Tr M*M+2|det M|. Also
  det(q C_s+i|w|b)=det b [(q+i|w|)^2-q^2 k^2s^2],
which proves (14).

Write h_2(u)=-u log u-(1-u)log(1-u), and
  r_P=sqrt((2p-1)^2+16a^2q^2h^2),
  d_P=h_2(p)-h_2((1+r_P)/2)=D(P||Q).
The EXACT actual compressed loss is
  Delta_C=-h_2((1+R)/2)+log 2-(1/2)log(1-S^2)
        -2a atanh(S) Re(beta conjugate(alpha))/|alpha| - d_P,       (15)
with the alpha=0 term defined as zero by continuity. This follows by the
two spectral eigenvalues of tau',omega' and their Bloch inner product.
In particular 0<=Delta_C<=Delta by actual joint DPI and unchanged P,Q.
The removed loss is EXACTLY
  Delta-Delta_C=D(omega||tau)-D(omega'||tau').                (16)
All mass logs and the true marginal term are retained in (15),(16).

There is positive loss for every a in (1) and every binary endpoint channel.
Indeed C_s=sqrt(b)(I-ksX)sqrt(b)>0 and environmental V' has residual
expectation
  Tr[(I_R tensor V')(rho_C-Y_C)]
       =2aq[1-2hk s] >=2aq(1-2hk)>0.                      (17)
Here 2hk=2h^2/sqrt(p(1-p))<1. If Delta_C=0, equality in supported Petz
DPI for the output partial trace would give rho_C=Y_C, contradicting (17).
It also follows that Delta>0. This uses the actual ordinary output return,
not a forward-transported input return. Equations (9),(12)--(15) classify
ALL output losses and residuals in the stated binary endpoint class.

4. A CONCRETE, COMMON-IRREDUCIBLE, FIXED NONCENTRALIZER FAMILY

Specialize (1),(2) to
  E=C^3, D=I_2/4, d=|1>/8, f=|2>/8, q=1/8,
  p=3/4, h=1/4, 0<a<=1/2.                                (18)
Both transverse vectors are nonzero and orthogonal. They belong to different
physical states: tau contains H_d and omega contains H_f. They cannot be
concentrated into the same single vector by an environmental unitary. The
actual input matrices have rational entries when a is rational.

Every finite member is faithful. Explicitly
  lambda_min(b)=(2-sqrt(2))/4,
  tau >=(3/16)I_3, omega >=(1/8)I_3,
  tau'>=(7/16)I_2, omega'>=(3/8)I_2                       (19)
for EVERY binary endpoint channel. For example ||H_d||=1/8,
||qZ+H_f||<=1/4, |alpha|,|beta|<=1/8 imply these bounds.
The reference is uniformly noncentralizer, by (6):
  ||[sigma,Q tensor I]||_1=1/4.                            (20)
The actual marginals satisfy [P,Q]!=0 for every a>0.

The COMMON pair has no nontrivial reducing environmental projection. Such
a projection F commuting with sigma must commute with tau and tau V and
hence with V. Its lower block therefore obeys F_H d=F_00 d. Commutation
with rho similarly gives F_H f=F_00 f. Since d,f span H, F=0 or I. The
reference alone does have the spectator |2> as a reducing direction; the
claim here is common-pair irreducibility, not reference-alone irreducibility.
This is more than a relabeling of the one-vector pair, but it makes no
quantitative reference irreducibility claim.

Introduce the following exact constants and fixed 2x2 matrices:
  k=1/sqrt(3), B=sqrt(b)Xsqrt(b), C=b-kB,
  c0=Tr C=1-1/(2sqrt(3)),
  det b=1/8, Tr b^2=3/4, Tr C^2=11/12-1/sqrt(3),
  H=5/4-1/sqrt(3), A=2-(log 3)/2,
  W0=||f-d||=sqrt(2)/8,
  c_in=(A+8log 2)/64,
  c_out=(A+4)/64.                                         (21)
The use of H as a scalar in (21) is confined to the rest of this proof;
the earlier environmental lower space was also denoted H.

THEOREM B (sharp binary score and true-loss fraction).
As a decreases to zero, uniformly over ALL binary endpoint channels, even
when the channel varies with a, putting z=|beta-alpha|^2 in [0,1/32] gives
  Delta/a^2 -> c_in,
  Delta_C/a^2=Aq^2+2z+O(a),
  e_C^2/a^2=E(z)+O(a^2),                                  (22)
where the exact leading numerator is
  E(z)=4{q^2 Tr C^2+z Tr b^2
       +2det(b) sqrt(z^2+2q^2(1+k^2)z+q^4(1-k^2)^2)}.     (23)
The function E(z)/(Aq^2+2z) is strictly increasing on z>=0 and is below 2.
It follows that the sharp binary-class asymptotic optimum is
  lim_{a->0} sup_C e_C^2/Delta_C
     = [29/3-4/sqrt(3)+(2sqrt(22))/3]/[6-(log 3)/2]
     =: S_* = approximately 1.92346327044.                 (24)
It is attained asymptotically by the completed Kraus channel whose
contraction row is parallel to (f-d)*, i.e.
  alpha=-1/(8sqrt(2)), beta=1/(8sqrt(2)).                   (25)
This one physical channel obeys
  Delta_C/Delta -> (A+4)/(A+8log 2)
                   = approximately 0.779130092852.         (26)
For the ORIGINAL input, define the algebraic number
  E_in= || [[q C,W0 b],[W0 b,-q C/2]] ||_1 + q c0/2.       (27)
Then e/a -> E_in and its actual score tends to E_in^2/c_in, approximately
1.67943449522. Rigorously the input limit is <17/10 and S_*>19/10. Thus
the actual score improvement of (25) has lower limit strictly greater than
1/5, although both limiting scores are below two. This is not strict excess
over six. The true loss removed in this example remains (16), not a
discarded source-entropy surrogate.

PROOF OF THE LOSS EXPANSIONS. For positive T and trace-zero U,V,
  D(T+aU||T+aV)
     =(a^2/2) Tr[(U-V) Dlog(T)[U-V]]+O(a^3).               (28)
This follows by twice differentiating Tr X log X-Tr X log Y; the linear
term vanishes because traces are fixed. In an eigenbasis of T the metric
weight is (log t_i-log t_j)/(t_i-t_j), with value 1/t_i on the diagonal.
For T=diag(1/2,1/4,1/4), the diagonal displacement qZ contributes 2q^2
to the coefficient in (28). The off-diagonal displacement H_(f-d)
contributes 4log 2 ||f-d||^2. These terms have disjoint matrix entries.
For the actual retained marginal the coefficient is
  4q^2 h^2 (log p-log(1-p))/(2p-1)=q^2(log 3)/2.
This proves Delta/a^2=c_in+O(a). At the output T'=I_2/2, the environmental
coefficient is 2(q^2+|beta-alpha|^2), with the SAME actual retained
subtraction. This proves the second formula of (22).

These errors are uniform, not pointwise assumptions about the encoder.
For example for all 0<a<=1/2 one may use the explicit loose bounds
  |Delta-c_in a^2|<=2a^3,
  |Delta_C-a^2(Aq^2+2z)|<=2a^3.                            (29)
Here is a direct derivative justification. On a segment bounded below by
mu I, the third derivative of Tr(T+tU)log(T+tU) has magnitude at most
dim(E)||U||^3/mu^2. The third derivative of -Tr(T+tU)log(T+tV) has
magnitude at most 2||V||^3/mu^3+3||U||_1||V||^2/mu^2.
Both follow from the resolvent integral for the logarithm. For the input
take mu=1/8, ||U||<=1/4, ||U||_1<=1/2, ||V||<=1/8, dim(E)=3.
The sum is <=13/2. For the output use mu=1/4 and dim(E)=2; the sum is
<=9/8. For the marginal, mu=1/8, dim(R)=2, ||U_P||=1/16 gives third
derivative bound 1/32. Dividing the respective combined bounds by 6
proves the looser (29). Every bound holds throughout the segment.

PROOF OF THE RESIDUALS. Formula (14), s=1+O(a^2), and compactness of (9)
give the last formula in (22). More explicitly,
  1-s<=4a^2|alpha|^2<=a^2/16,
  |e_C/a-sqrt(E(z))|<=a^2/64.                              (30)
This follows by comparing C_s with C in the exact block residual; use
||B||_1<=1 and 2q k<=1/4. For the input put G=sqrt(tau). The exact
residual after undoing W, divided by a, is
  b tensor(qZ+H_(f-d))-2q k B tensor GVG.
Since TV=Z/2, its limit is q C tensor Z+b tensor H_(f-d). Rotate the
lower two coordinates so f-d is the first one. It splits into the 4x4
block of (27) and the spectator -qC/2, proving (27). There is also the
explicit bound
  |e/a-E_in|<=a/8.                                        (31)
Indeed the Sylvester equation for G-sqrt(T) gives
||G-sqrt(T)||_2<=a||H_d||_2/(sqrt(3/16)+sqrt(1/4))<a/4.
Consequently ||GVG-TV||_1<=2||G-sqrt(T)||_2<=a/2, proving (31).

PROOF OF THE SHARP OPTIMIZATION. Let D_b=det b. The square root in (23)
has strictly negative second derivative because k,q>0. Thus E''(z)<0.
Moreover as z tends to infinity,
  E(z)=4z+4q^2 H+o(1), E'(z)->4,
since Tr C^2+2D_b(1+k^2)=H. The numerator of the derivative of the score,
  G(z)=E'(z)(Aq^2+2z)-2E(z),
has G'(z)=E''(z)(Aq^2+2z)<0 and
  lim G(z)=4q^2(A-2H)>0.
For the last strict sign, A-2H=2/sqrt(3)-(1+log 3)/2>0; for example
log 3<11/10 and 4/sqrt(3)>9/4 suffice. Therefore the score increases
strictly to 2 on the half-line. The ellipse gives z<=||f-d||^2=1/32,
with equality at (25). Uniform expansion and the positive denominator
Aq^2 give (24); substitution gives (26). The optimum is an ASYMPTOTIC
score optimum, not a claim that (25) maximizes finite-a loss or score.

For completeness the optional strict numerical comparison can be verified
with exact rational algebra, without trusting floating-point eigenvalues.
The matrix in (27), divided by q, is
  M=[[C,sqrt(2)b],[sqrt(2)b,-C/2]],
where
  B=I/4+[(1+1/sqrt(2))/4]X+[(1-1/sqrt(2))/4]Z_R.
Let M_r=N/10^6, with the integer symmetric matrix
  N=[[563387,3600,1060660,353553],
     [3600,147938,353553,353553],
     [1060660,353553,-281693,-1800],
     [353553,353553,-1800,-73969]].
Entrywise |M-M_r|<10^-6; squaring rational bounds for sqrt(2),sqrt(3)
proves this. Hence ||M-M_r||_1<=16*10^-6. The monic characteristic
polynomial of M_r has the following endpoint signs:
  interval                         signs (left,right)
  (-1.1463,-1.1462)                 (+,-)
  (-0.2119,-0.2118)                 (-,+)
  ( 0.3107, 0.3108)                 (+,-)
  ( 1.4031, 1.4032)                 (-,+).
All entries/endpoints are rational; the signs are exact determinant
evaluations (also asserted in replay.py). Four disjoint sign-changing
intervals exhaust the four real eigenvalues. Since c0/2<0.355663,
  E_in/q <1.1463+0.2119+0.3108+1.4032+0.000016+0.355663<3.43.
The log series 2sum_{j>=0}x^(2j+1)/(2j+1), at x=1/3 and 1/2, gives
  log 2>0.693, 1.098<log 3<1.1.
Therefore A+8log 2>6.99 and (3.43)^2/6.99<17/10, as required.
Similarly 1/sqrt(3)<0.578, sqrt(22)>4.69 and log 3>1.098 give S_*>19/10.
The elementary log-series tail is bounded by
2x^(2m+3)/[(2m+3)(1-x^2)] after terms j=0,...,m, so these inequalities
have a direct rational verification. This completes Theorem B. END.

5. CRITICAL N DELTA: ACTUAL BENCHMARKS AND A REVERSE OBSTRUCTION

Let the ordered testing experiments be
  O_{a,N}=(rho_a^tensor N,Y_a^tensor N),
  C_{a,N}=((rho_C)_a^tensor N,(Y_C)_a^tensor N),             (32)
with the actual output return of (12), NOT C(Y_a). Let
  eta_{a,N}(C)=inf_Gamma max_{label=0,1} d(Gamma(C_label),O_label),
where Gamma is one common CPTP map acting on all retained and environmental
output systems jointly. There is no product restriction on the reverse.

THEOREM C (sharp tangent defect and quantitative critical obstruction).
For every sequence a_j decreasing to zero, EVERY sequence of binary endpoint
encoders C_j, and integers N_j with N_j Delta(a_j)->lambda in (0,infinity),
  liminf eta_{a_j,N_j}(C_j)
    >= (1/8)[exp(-lambda J_*/(8c_in))
                         -exp(-lambda J_in/(8c_in))]^2 >0,         (33)
where the constants are EXACTLY
  J_in=(47/3-4/sqrt(3))/64,
  J_* =(13-4/sqrt(3))/64,
  J_in-J_*=1/24.                                          (34)
For lambda=1 the bound is approximately 0.000184696459522 in HALF trace
distance. In particular (25), which attains the best binary score and
retains the fraction (26) of the true loss, still fails vanishing critical
reverse statistical transfer. Every binary endpoint channel has this
obstruction, not just phase-discarding channels or the score optimizer.

On the other hand the physical encoder itself supplies asymptotically exact
FORWARD statistical transfer at this critical scale. An explicit bound for
all 0<a<=1/2, all binary endpoint channels and all N is
  d(C(Y_a)^tensor N,Y_C^tensor N)
       <= min(1, a^2 sqrt(N)/(12sqrt(mu))),
  mu=49(2-sqrt(2))/512.                                   (35)
The source label is encoded exactly. The left side of (35) compares the
transported input return with the actual recomputed return; they need not
agree at one copy. Thus no statistical conclusion is being inferred solely
from the score or a one-copy O(a) trace error.

PROOF. First recall and justify the finite-dimensional fidelity expansion.
Suppose S(a),U(a) are normalized analytic positive densities with a common
faithful value A at zero and tangent difference D=S'(0)-U'(0). If
  J_A(D)=2 sum_{i,j} |D_ij|^2/(lambda_i+lambda_j),
in an eigenbasis of A, then
  f(S(a),U(a))=1-a^2 J_A(D)/8+O(a^3).                     (36)
One derivation uses the minimizing purification amplitudes for root fidelity.
The self-adjoint solution H_D of (AH_D+H_D A)/2=D has entries
2D_ij/(lambda_i+lambda_j). The minimum-norm horizontal amplitude tangent
is H_D sqrt(A)/2, with squared Hilbert--Schmidt norm J_A(D)/4. Twice
one minus root fidelity is the squared minimum distance between normalized
purification amplitudes. Expanding that minimum proves (36). Equivalently
one can differentiate the square-root Sylvester equation twice. Faithful
spectral floors ensure analytic roots, invertible Sylvester equations and
a bounded third-order remainder. With (19), this remainder is uniform over
the compact ellipse of encoders; it remains uniform for C=C_j varying with a.

For a 2x2 b and any Hermitian C define J_b by the same formula. For our C,
  J_b(C)=1-4kh+k^2 J_b(B),
  J_b(B)=4p(1-p),
  J_b(C)=1-4h^2/sqrt(p(1-p))+4h^2=H.                     (37)
For clarity, in the b eigenbasis the diagonal X terms contribute the squared
component of its Bloch direction along X; the two off-diagonal terms
contribute (1-|u_b|^2) times the perpendicular squared component.
Their sum is 1-u_{b,Z}^2=4p(1-p), proving the middle equality directly.
The bilinear metric cross term J_b(b,B)=Tr B=2h proves the first equality.

Undo the fixed W. The base density of the original testing pair is b tensor T
and its tangent difference is
  D_in=q C tensor Z+b tensor H_(f-d).                      (38)
The two summands occupy disjoint environmental matrix entries, so their
information quadratic forms add without cross terms. For the diagonal
environmental part, sum_i Z_i^2/T_i=4, giving 4q^2 J_b(C). For the
off-diagonal part diagonalize b: each retained eigenvalue cancels once
against the Sylvester denominator, while T_00+T_11=3/4. Hence
  J_{b tensor T}(D_in)=4q^2 H+(16/3)||f-d||^2=J_in.         (39)
This calculation works for any rotation of f-d in the lower two coordinates.
For the binary output the base is b tensor I_2/2 and
  D_out=q C tensor V'+b tensor H_(beta-alpha),
  J_{b tensor I/2}(D_out)=4q^2 H+4|beta-alpha|^2
                                 <=4q^2 H+4W0^2=J_*.     (40)
The last inequality is sharp by (10),(25). Substitution of q^2=1/64 and
W0^2=1/32 gives (34). This is an explicit testing-tangent information
defect; it is not the true relative-entropy defect (16), whose coefficient
is instead c_in-c_out.

There is an exact finite-copy inequality, useful independently of expansions:
  eta_{a,N}(C) >= (1/8) [f(rho_C,Y_C)^N-f(rho,Y)^N]_+^2.   (41)
To see this, a reverse map increases root fidelity, and a reverse whose two
half-trace errors are at most eta changes the root fidelity between its
two output states and the two target states by at most 2sqrt(2eta).
The latter bound follows from the purification distance inequality
sqrt(2-2f(S,S'))<=sqrt(2d(S,S')) and the triangle inequality for amplitude
overlaps, one state at a time. Tensor fidelity is multiplicative. Taking
the infimum over reverses proves (41), including infima not attained.

Equations (22),(36) imply N a^2->lambda/c_in and
  f(rho,Y)^N ->exp(-lambda J_in/(8c_in)).
For a varying encoder the uniform expansion and (40) give
  liminf f(rho_C,Y_C)^N >=exp(-lambda J_* /(8c_in)).
Because J_*<J_in, (41) proves (33), with strict positivity at every
fixed lambda>0. No Gaussian experiment limit or testing-error formula is
assumed: the finite-copy fidelity inequality already gives the lower bound.

Finally we prove (35), to check the benchmark issue rather than suppress it.
Let G=sqrt(tau), s=sqrt(1-4a^2|alpha|^2). Intertwining and (5),(12) give
  ||C(Y)-Y_C||_1
     <=2aqk ||B||_1 ||C(GVG)-s V'/2||_1
     <=(a/4)(a/2+a^2/16)<=a^2/6.                         (42)
The second step uses C(TV)=V'/2, the proof of (31), 1-s<=a^2/16,
and trace-norm contraction on Hermitian matrices. Both compared returns
are bounded below by mu I: L>=(7/8)I, sigma_C>=(7/16)lambda_min(b)I,
and Y>=lambda_min(L)sigma before applying C as well. This proves the
stated mu. For positive densities S,U>=mu I, the square-root Sylvester
equation and Schatten norms give
  ||sqrt(S)-sqrt(U)||_2<=||S-U||_2/(2sqrt(mu))
                         <=||S-U||_1/(2sqrt(mu)).
Their normalized root amplitudes purify them. Tensoring those amplitudes
gives half-trace distance at most sqrt(N)||sqrt(S)-sqrt(U)||_2, by the
pure-state fidelity inequality and contraction. Substitute (42). This
proves (35). At bounded N Delta the right side is O(a)->0, completing
the forward comparison while the reverse remains obstructed. END.

6. WHAT HAS BEEN DETERMINED, VERIFICATION, AND REMAINING SCOPE

The new exact mathematical condition is a contraction Gram condition:
for two coherent source/reference vectors the attainable binary amplitudes
are zG^(-1)z*<=1. Preserving both full transverse norms requires an isometry
on their two-dimensional span and therefore a three-dimensional entire
environmental output within Sep. This conclusion concerns norm retention
of both physical cross terms; it is not a statement that every task must
retain them both, or that every unrestricted encoder has pure separated
population endpoints.

The qutrit example directly tests that distinction. A single binary encoder
can concentrate the difference of the two vectors, improve the actual score,
and retain a positive true-loss fraction. Nonetheless its critical testing
information, and that of every other binary endpoint encoder, falls short
by at least 1/24. Formula (33) is a physical obstruction to reverse
statistical recovery in this precise class even with unrestricted joint
reverse maps. Formula (35) independently controls the genuine benchmark
drift at the relevant critical copy number. There is no inference that
score preservation implies experiment equivalence, nor that a failed
source-entropy payment precludes other coherent compression mechanisms.

Relation to strict-score transfer: the actual denominators Delta_C in
(15),(22),(24) are used throughout. The inherited identity
  (e_C^2-s Delta_C)-(e^2-s Delta)
       =s(Delta-Delta_C)-2e(e-e_C)+(e-e_C)^2
explains why losing residual or statistical information need not lower a
score. The present family has no above-six seed; its optimal binary limit
is strictly below two. Thus the calculation cannot be promoted into an
obstruction to preserving every supplied above-six score. The unresolved
original quantifier still concerns arbitrary actual strict inputs, with
simultaneous Delta, marginal and support collapse allowed, and all
environmental CPTP compressors. None of those missing hypotheses is silently
replaced by the endpoint assumption (7).

Reproduction: python3 -B replay.py in this directory. Dependencies are NumPy,
SymPy and mpmath. replay-output.json records 448 finite matrix checks, exact
rational characteristic-polynomial signs, and 70-digit calculations of the
actual product root fidelities with N chosen so N Delta is near one. Random
complex contractions include interior points of the ellipse, not just its
optimal real row. Checks verify Kraus completeness, physical marginals,
the genuinely recomputed output return, (14),(15), positive true output
loss and actual DPI. Maximum floating discrepancy was below 3.1e-15.
Those diagnostics corroborate but do not replace the analytical proofs or
certify universal quantifiers. The high-precision critical sequence gives
finite reverse lower bounds approaching 0.000184696459522 as predicted.

Only this research directory and the explicitly required attempt envelope
and sentinel were written. No worktree, repository change, build, Lean,
Oracle or dispatch was created. There are no generated download/build caches
to retire. The pinned excerpt, proof, source hashes, replay source and replay
output are retained as the requested research and verification artifacts.
```

$\square$

## 1275. Provenance and scope

The physical endpoint class with two independent transverse vectors has an exact binary output ellipse and a sharp threshold of dimension three for simultaneous full retention. The actual noncentral qutrit family has a sharp binary score improvement and a uniform reverse gap at the critical copy scale. Forward transfer holds there.

The unrestricted coefficient and localization of scores above six remain open.

The proof and audit SHA-256 digests are `dc196eeca3377fc965af9d2d8532e0ff654cbe113ce5e2977dce0be7711efc32` and `3d2e4fc38dd0c3ffa3547b2572e1336036ec717dd6edd7cacbe25fac48bf8b8d`.

## 追加锚（本行以下为增补区）

## 1276. Attained entropy-penalized ordinary Petz pressure

**theorem 1276.1 (actual-marginal Gibbs elimination and a global certificate).** For every finite physical retained-qubit reference and its supported partial trace, the strictly entropy-penalized ordinary-Petz source problem at a fixed joint witness and scalar tilt has a unique faithful source optimizer. Optimizing over its actual retained marginal gives an attained three-real-parameter pressure. The marginal mismatch gives the global error certificate below, uniformly over arbitrary finite supports and collapsing spectra. Testing the resulting pressures at all positive penalties is equivalent to the original ordinary-Petz coefficient inequality with the same coefficient.

Proof. Keep the actual marginal and ordinary return at every source. The exact entropy and pressure identities give attainment, uniqueness, the certificate and the original quantifier equivalence.

```text
ATTAINED SELF-CONSISTENT ENTROPY-PENALIZED PETZ ENVELOPES
A source elimination and a global certificate through simultaneous collapse
12 December 2026. Ordinary finite-dimensional mathematics.

0. RESULT, EXACT SOURCE BOUNDARY, AND WHAT IS NEW

The result is an exact reduction of the original ordinary-Petz coefficient
question, rather than another classification of endpoint-preserving encoders.
It removes the independent joint source optimization: at fixed reference,
joint sign witness and bounded scalar tilt, an arbitrarily small positive
entropy penalty gives a UNIQUE, ATTAINED, self-consistent Gibbs optimizer.
Only three real retained-field coordinates remain in that optimization.
Every trial retained field gives a computable GLOBAL upper certificate,
with error at most h^2/(2 epsilon), where h is its logarithmic marginal
mismatch. This certificate holds against every supported source, including
sources with pure retained marginal. No environmental or marginal spectral
floor occurs in its constants.

The penalty is removed by an exact quantifier equivalence, with an explicit
loss-relative choice at any supplied strict input. Thus the reduction applies
pointwise to arrays with Delta -> 0, collapsing retained eigenvalues, changing
joint supports, and unbounded environmental ranks, without interchanging any
singular limit. It does NOT show that the remaining reference/witness/field
problem is compact, or prove the required coefficient-six pressure inequality.

All shared Theory reads in this attempt were exact git show reads at
  92096703e40bf312c1a8d7a9ae7d4eac505ba5f6
in /Users/macstudio/omega/trureturing-source-theories, with
GIT_NO_LAZY_FETCH=1 and GIT_OPTIONAL_LOCKS=0. For example:
  git -C /Users/macstudio/omega/trureturing-source-theories show \
  92096703e40bf312c1a8d7a9ae7d4eac505ba5f6:docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXIV.md
The complete source bytes of XXIII and XXIV are theory-XXIII.txt and
theory-XXIV.txt. sources.json records their hashes. source-comparison.json
records the exact source paths and SHA-256 hashes of the 25 ordinary-Petz
volumes searched, plus the actual focused comparison search and its matches.
The detailed antecedents inspected include:

* Base Definition 2.1, Theorem 3.1, Corollary 3.2, Open Problem 8.1,
  Theorem 35.1, Proposition 35.4, and Sections 36.1 and 36.5.
* I Lemma 68.1 and Theorem 89.1: constrained entropy projections and
  specified exact Gibbs sources.
* VI 469--470 and 535--538: actual-likelihood sectors, source-exact
  quotients, true entropy debits and reverse benchmark identities.
* XI 823--827: the existing asymptotic marginal-collapse comparisons.
* XVI 1000.3 and XVIII 1076--1080: their stated product-source,
  controlled-family and free-phase restrictions.
* XXII 1183.1 and XXIII 1243--1247, 1262--1273: the actual strict-excess
  quantifier, conditional compression budgets, faithful decoder-entropy
  obstruction, arbitrary-encoder derivatives and endpoint compression.
* All of XXIV 1274--1275, including its exact two-vector output ellipse,
  its actual P,Q and recomputed return, and its explicit remaining scope.

Base 35 ALREADY supplies H = W - T^* R^* W, its norm bound and centering,
the free-auxiliary unpenalized Gibbs identity, and the physical square
completion. None of these is claimed as new here. I 68 ALREADY supplies a
fixed-marginal entropy minimizer for its stated reference. The contribution
here is the strictly penalized, globally source-optimized envelope: full
support and attainment at its OWN actual marginal for every supported
reference, uniqueness, the global logarithmic-residual certificate, and
the loss-relative exact reduction back to the original coefficient problem.
The independent source variable and possible boundary maximizers are handled
by the entropy penalty, not silently discarded. This is a scoped comparison
with the inspected Theory, not an external priority claim.

XXIV's two-vector theorem concerns a specified endpoint encoder class and
fixed spectral floors. Nothing below imposes that encoder assumption. Nothing
below claims to obstruct every encoder or to construct a score above six.

1. THE ORIGINAL PHYSICAL OBJECT ON ITS ACTUAL SUPPORT

Let R=C^2 and E be any nonzero finite environment. Let sigma be a joint
density, S=supp sigma, and i:S -> R tensor E its inclusion. All matrices
called sigma below are restricted to S, where sigma>0. Set
  T(x)=Tr_E(i x i*),             T^*(A)=i*(A tensor I_E)i,
  Q=T(sigma).
Restrict the retained space to supp Q when necessary. For a positive matrix
x on S, x <= K sigma for some finite K, so T(x) is supported on Q. In the
rank-two problem Q>0 on R. Supported inverses are used throughout.

The ordinary recovery map and its adjoint are
  R_sigma(A)=sqrt(sigma) T^*(Q^(-1/2) A Q^(-1/2)) sqrt(sigma),
  R_sigma^*(B)=Q^(-1/2) T(sqrt(sigma) B sqrt(sigma)) Q^(-1/2).
They are CP; R_sigma preserves trace and R_sigma(Q)=sigma. For EVERY
density x on S, use its ACTUAL marginal P_x=T(x), and define
  Y_x=R_sigma(P_x),
  e_x=||x-Y_x||_1,
  Delta_x=D(x||sigma)-D(P_x||Q).
Thus Delta_x>=0, Tr Y_x=1 and e_x<=2. The norm is unhalved, all logs are
natural, and zero source eigenvalues use 0 log 0=0. The ambient extension
iY_x i* is exactly the original ordinary Petz return.

No freely assigned retained density replaces P_x. If Delta_x=0, supported
Petz equality for the partial trace gives x=Y_x. This is the equality
antecedent used for the positive-loss claims below.

Fix any Hermitian contraction W on S and put
  H=W-T^* R_sigma^*(W).                                      (1)
Both adjoints are unital positive maps on these supported spaces. Hence
  ||H||_infinity<=2, Tr sigma H=0,
  u_x:=Tr x H=Tr W(x-R_sigma(Tx)), |u_x|<=e_x.               (2)
It suffices in coefficient tests to use W=2 Pi-I_S for a joint projection
Pi: complete the sign of any physical residual by either sign on its
kernel. That completion attains its trace norm. Pi is a testing witness,
not an environmental encoder and not a freely available retained operation.

If rank Q=1, support positivity confines sigma and every supported source
to that retained line. Then P_x=Q, Y_x=sigma and e_x^2<=2 Delta_x by
Pinsker. This degenerate retained-rank case is separate and harmless at six.

2. THE PENALIZED SOURCE PROBLEM HAS AN INTERIOR UNIQUE MAXIMUM

Fix epsilon>0, a=1+epsilon and real t>=0. Define
  C_epsilon(x)=a D(x||sigma)-D(P_x||Q)
             =Delta_x+epsilon D(x||sigma),
  F_epsilon(x)=t Tr xH-C_epsilon(x),
  V_epsilon(t,H;sigma)=max_{x density on S} F_epsilon(x).    (3)

THEOREM 1 (attained self-consistent source envelope).
The maximum in (3) exists, is unique, and is attained by Gamma_*>0 on S.
Its actual marginal P_*=T(Gamma_*) is positive on supp Q. There is exactly
one retained Hermitian field A_* modulo a scalar with
  A_*=log P_*-log Q modulo scalars,
  Gamma_*=exp(log sigma+(T^*(log P_*-log Q)+tH)/a)/Z_*.
Moreover, writing V=V_epsilon,
  a(log Gamma_*-log sigma)-T^*(log P_*-log Q)=tH-V I_S,
  V=a log Z_*, 0<=V<=2t.                                  (4)
For every density x on S,
  V-F_epsilon(x)
    =a D(x||Gamma_*)-D(P_x||P_*)
    >=epsilon D(x||Gamma_*)
    >=(epsilon/2)||x-Gamma_*||_1^2.                         (5)

PROOF. First Delta_x is convex in x. If m=lambda x+(1-lambda)y, expansion
of the four entropy traces gives its Jensen gap exactly as
  lambda D(x||m)+(1-lambda)D(y||m)
  -lambda D(P_x||P_m)-(1-lambda)D(P_y||P_m)>=0
by DPI for T. The reference log terms cancel. D(x||sigma) is strictly
convex. Consequently F_epsilon is strictly concave. It is continuous on
the compact set of densities on S because log sigma and log Q are bounded
on their fixed finite supports and Tr x log x is continuous at zero.
This proves existence and uniqueness.

The maximizer cannot be singular. If x is singular, let x_s=(1-s)x+s sigma.
For mu=Tr(1_ker x sigma)>0, finite spectral perturbation at the zero
eigenspace gives
  D(x_s||sigma)=D(x||sigma)+mu s log s+O(s), s down to zero.
Indeed the newly positive eigenvalues are s times the positive eigenvalues
of the compression of sigma to ker x, up to O(s^2); positive eigenvalues
of x contribute O(s), and the reference term is affine. Convexity gives
Delta_(x_s)<=(1-s)Delta_x. The witness term changes by O(s), so
  F_epsilon(x_s)-F_epsilon(x)
    >=epsilon mu s log(1/s)+O(s)>0
for small s. This contradiction proves Gamma_*>0. In finite dimension
Gamma_*>=k sigma for some k>0, whence P_*>=kQ>0. This k is not asserted
uniform across references or arrays.

All log derivatives now exist. The derivative of C_epsilon in a trace-zero
direction h is
  Tr h [a(log Gamma_*-log sigma)-T^*(log P_*-log Q)];
the remaining scalar a-1 disappears against Tr h=0. Stationarity implies
that tH minus this bracket is a scalar. Tracing against Gamma_* identifies
that scalar with F_epsilon(Gamma_*)=V. Exponentiation proves (4) and the
Gibbs equation. Taking the difference of F at Gamma_* and at x, using
(4), gives the exact identity in (5), including singular x. DPI gives
D(P_x||P_*)<=D(x||Gamma_*), and Pinsker gives its last inequality.
Finally F_epsilon(sigma)=0 by (2), so V>=0; C_epsilon>=0 and u_x<=2 give
V<=2t. Uniqueness of the field modulo scalars also follows in Section 3.
END.

Thus neither a pure retained source boundary nor a changing joint source
support can invalidate attainment. The proof never assumes a faithful
ambient sigma or a smallest eigenvalue shared by different examples.

3. EXACT THREE-REAL-PARAMETER PRESSURE AND ITS ACTUAL MARGINAL

For ANY retained Hermitian A, define
  eta_A=exp(log Q+A)/Z_R(A),       Z_R(A)=Tr_R exp(log Q+A),
  Gamma_A=exp(log sigma+(T^*A+tH)/a)/Z_S(A),
  P_A=T(Gamma_A),
  Psi_epsilon(A)=a log Z_S(A)-log Z_R(A).                   (6)
All these densities are positive on their respective actual reference
supports. In particular P_A>0 on supp Q. A is an auxiliary field;
eta_A need not be the actual retained marginal P_A.

THEOREM 2 (exact attained pressure and no other stationary points).
For each fixed supported sigma,H,t,epsilon as above,
  V_epsilon=max_{A=A*} Psi_epsilon(A),                     (7)
and the maximum is attained uniquely modulo scalar multiples of I_R at
  A_*=log P_*-log Q.
For every trial field the EXACT physical identity is
  F_epsilon(Gamma_A)
     =Psi_epsilon(A)+D(P_A||eta_A).                       (8)
For variations B=B*,
  d Psi_epsilon(A)[B]=Tr_R[(P_A-eta_A) B].                (9)
Thus every stationary point on the traceless retained fields has
P_A=eta_A and is the unique global maximum. For a qubit this is an
optimization in THREE real coordinates; scalar shifts of A change neither
density nor Psi. No claim of concavity of Psi itself is needed.

PROOF. The finite Gibbs variational formula gives
  sup_x {t Tr xH+Tr P_x A-a D(x||sigma)}=a log Z_S(A),
with unique optimizing density Gamma_A. The retained variational formula is
  D(P||Q)=sup_A {Tr P A-log Z_R(A)}.
The latter is exact for singular P by approximation, and for faithful P
it is attained precisely at A=log P-log Q plus scalars. Supremums can be
interchanged since both are supremums over their Cartesian product. This
proves the supremum identity in (7). More concretely,
  D(P_A||Q)=Tr P_A A-log Z_R(A)+D(P_A||eta_A);
inserting the Gibbs logarithm of Gamma_A proves (8).

For the attained source Gamma_* of Theorem 1, P_*>0, and (4) says exactly
that Gamma_* is Gamma_(A_*) for A_*=log P_*-log Q. Then eta_(A_*)=P_*, so
(8) attains V. Conversely Psi(A)<=F_epsilon(Gamma_A)<=V. Equality forces
Gamma_A=Gamma_* by uniqueness and D(P_*||eta_A)=0 by (8). Thus eta_A=P_*,
and taking its logarithm forces A=A_*+scalar. Differentiating each log
partition gives (9), with the factors a and 1/a canceling. A zero gradient
on traceless fields implies P_A-eta_A is scalar; its zero trace makes it
zero. At such a point the Gibbs log equation is precisely source
stationarity (4) with some scalar, and convexity of C_epsilon makes it the
unique global source maximum. This proves the last assertion. END.

This attainment conclusion is stronger than a free-auxiliary Gibbs formula:
the auxiliary has become the actual marginal at the maximum. The positive
epsilon is essential to the full-support and source-gap assertions made here.
They are not asserted at epsilon=0 by taking a formal limit.

4. A GLOBAL CERTIFICATE FROM ANY APPROXIMATE RETAINED FIELD

Let Gamma=Gamma_A, P=P_A, eta=eta_A and set
  B=log P-log eta,
  h=(lambda_max(B)-lambda_min(B))/2.

THEOREM 3 (floorless residual certificate).
For every supported source x,
  F_epsilon(x)=F_epsilon(Gamma)+Tr(P_x-P)B
               -[a D(x||Gamma)-D(P_x||P)].                (10)
In particular the global source optimum is bracketed by
  Psi(A)+D(P||eta)
       <= V_epsilon
       <= Psi(A)+D(P||eta)+h^2/(2 epsilon).               (11)
Also ||Gamma-Gamma_*||_1<=h/epsilon. These statements hold with no lower
eigenvalue condition on x or P_x, and with constants independent of all
joint ranks, reference eigenvalues, retained eigenvalues and dimensions.

PROOF. Substitute log Gamma=log sigma+(T^*A+tH)/a-log Z_S I and
log eta=log Q+A-log Z_R I. Expansion of the relative entropies gives
(10); all scalar terms cancel between normalized states. The bracket in
(10) is at least epsilon D(x||Gamma) by DPI. Since P_x-P has trace zero,
subtracting the midpoint scalar from B and using trace contraction gives
  Tr(P_x-P)B<=h ||P_x-P||_1<=h ||x-Gamma||_1.
Pinsker therefore bounds the excess in (10) by
  h v-(epsilon/2)v^2<=h^2/(2 epsilon), v=||x-Gamma||_1.
Take the maximum over x and use (8) to obtain (11). Apply (5) at x=Gamma
and combine with (11) for the stated distance bound. END.

For example, an evaluated upper endpoint in (11) below c t^2/4 certifies
the PENALIZED linear inequality against every supported physical source
at that sigma,W,t,epsilon. It is not just a sample-source check. Numerical
interval evaluation would be required to turn a floating evaluation into
a certified numerical instance. The analytical certificate itself is exact.
Its deterioration as epsilon down to zero is explicitly h^2/(2 epsilon),
not hidden in a spectral-floor constant.

5. EXACT REDUCTION OF THE ORIGINAL COEFFICIENT, WITH LOSS-RELATIVE SLACK

Fix c>0 and retain references with rank Q=2. The following two statements
are equivalent:

  (I) Every original supported finite retained-qubit pair satisfies
      e_x^2<=c Delta_x.

  (II) For every finite physical sigma, every joint projection Pi on S,
       W=2Pi-I_S, every 0<epsilon<1, every 0<=t<=4/c and every retained
       traceless Hermitian A, the pressure in (6) satisfies
         Psi_epsilon(A)<=c t^2/4.                        (12)

Equivalently (II) can test only the unique self-consistent maximum (7).
This is an exact coefficient reduction with the SAME c. It has no endpoint
encoder assumption, no entropy-to-loss budget and no spectral cutoff.

PROOF OF (I) => (II). For every x, (2) and (I) give
  t u_x-Delta_x<=t e_x-e_x^2/c<=c t^2/4.
Subtract epsilon D(x||sigma)>=0 and maximize in x. Equations (7)--(8)
prove (12). The zero-loss case uses supported exact equality.

PROOF OF (II) => (I). If an original x has e^2>c Delta, take W to be a
unitary completion of its residual sign and t=2e/c, which belongs to
(0,4/c]. D_in=D(x||sigma)>0. Choose any 0<epsilon<1 with
  epsilon D_in<e^2/c-Delta.                              (13)
Then at this actual x,
  F_epsilon(x)-c t^2/4=e^2/c-Delta-epsilon D_in>0.
The attained maximum in (7) contradicts (12). This uses the actual
input marginal P_x in both entropies; it does not approximate it.

CONSTRUCTIVE REVERSE. Any violation of (12), even at a nonstationary trial
A, produces the physical source Gamma_A in (6). Its actual marginal is
P_A=T Gamma_A; use Y_A=R_sigma(P_A). With u=Tr Gamma_A H, expansion yields
the exact square completion
  e_A^2-c Delta_A
   =(e_A^2-u^2)+(u-c t/2)^2
     +c[Psi_epsilon(A)-c t^2/4]
     +c D(P_A||eta_A)+c epsilon D(Gamma_A||sigma).         (14)
Every term except the displayed pressure slack is nonnegative. Hence a
positive pressure slack proves e_A^2>c Delta_A with Delta_A>0. If its
loss were zero, supported Petz equality would make e_A=0, a contradiction.
In particular one MUST NOT assign eta_A as the source marginal off the
stationary point: its exact nonnegative discrepancy appears in (14). END.

EXPLICIT STRICT-SIX ARRAY REDUCTION. Suppose an actual supplied array has
  0<Delta_j, e_j^2>(6+eta)Delta_j, eta>0,
with completely arbitrary finite changing dimensions, supported ranks and
retained spectra. Put c=6+eta/2, D_j=D(rho_j||sigma_j)>0 and
  epsilon_j=min(1/2, eta Delta_j/(4c D_j)),
  t_j=2e_j/c, W_j=completed sign(rho_j-Y_j).               (15)
Then 0<epsilon_j<1, 0<t_j<=4/c and
  V_(epsilon_j)-c t_j^2/4>eta Delta_j/(4c)>0.              (16)
Its unique maximizing source Gamma_j has the same physical reference
sigma_j, its own ACTUAL marginal P_j^*=T Gamma_j, and actual score >c.
Both Gamma_j and P_j^* are faithful on their reference supports. The
uniform bounded-tilt identities are
  ||t_j H_j/(1+epsilon_j)||_infinity<=8/c,
  ||(1+epsilon_j)(log Gamma_j-log sigma_j)
       -T^*(log P_j^*-log Q_j)||_infinity<=16/c.          (17)
Indeed Theorem 1 bounds the latter by 2t_j+V<=4t_j. This proves (16)--(17)
without requiring a positive lower bound for any Delta_j, q_j, reference
eigenvalue or support rank. D_j/Delta_j may diverge; it merely sends
epsilon_j toward zero in the explicit formula. There is no uniform
unpenalized conditioning assertion at that endpoint.

This is a source reduction for the coefficient problem. It preserves the
reference and Q, but in general CHANGES the source marginal from the
original P_j to its recomputed P_j^*. It is not an environmental channel
on the original source, and (15) does not prove localization of that same
input. No assertion is made that the new loss Delta(Gamma_j) has the same
asymptotic order as Delta_j. The quantitative retained item is the input
loss-relative strict pressure slack (16). In particular all collapse
regimes are included in the reduction, but their remaining pressure
estimate has not been solved by declaring a compact parameter space.

6. AN EXACT NONVACUOUS CHECK AND SIMULTANEOUS-COLLAPSE REPLAY

The reduction is nonvacuous at coefficients below two. This check does
not supply a seed above six. Let Q=diag(q,1-q), 0<q<1, E=C^2,
sigma=Q tensor I_2/2 and W=I_R tensor diag(1,-1). Then R_sigma^*(W)=0,
so H=W. Choose epsilon=1/10, a=11/10, t=1 and A=0. The actual optimizer
is Q tensor diag(u,1-u), u=(1+tanh(10/11))/2, and eta=P=Q. Exactly
  Psi=(11/10) log cosh(10/11)>55/171>1/4.                 (18)
For the strict rational inequality, cosh(10/11)>1+(10/11)^2/2=171/121,
and log(1+x)>=x/(1+x) at x=50/121 gives
(11/10) log(171/121)>=55/171>1/4. Equation (14) proves a physical
coefficient-one violation using its true Delta=D(diag(u,1-u)||I/2).
This witness remains valid as q tends to zero through positive values.

For a joint collapse check, let m increase, n=2m, q_m=2^(-m^4),
Q_m=diag(q_m,1-q_m), and on E=C^n direct-sum C let sigma_m be
Q_m tensor I_n/n on the first summand and zero on the unused last one.
Let W have n/2 environmental plus signs and n/2 minus signs on its
active support, and use the same epsilon=1/10 with t_m=1/m and A=0.
The actual optimizer is
  Gamma_m=Q_m tensor exp(t_m W_E/a)/(n cosh(t_m/a)),
with zero extension on the unused summand. Its actual P_m=Q_m, and
  e_m=tanh(t_m/a),
  Delta_m=u_m log(2u_m)+(1-u_m)log(2(1-u_m))
          ~t_m^2/(2a^2), u_m=(1+tanh(t_m/a))/2,
  Psi_m=a log cosh(t_m/a), e_m^2/Delta_m ->2.             (19)
Here Delta_m ->0, both retained spectra collapse, the smallest positive
joint eigenvalue q_m/n collapses, the ambient reference is singular,
and its support rank 2n grows. These are exact analytical identities.
They check the same formulas at simultaneous loss/marginal/support
collapse; they are not an above-six obstruction or a sharpness claim
for the new certificate.

Reproduce the finite diagnostics with
  python3 -B replay.py
in this directory. Dependencies: NumPy, SciPy, mpmath. The deterministic
replay checks the supported adjoints, centering, actual return normalization,
(8), (10), DPI in the optimizer gap, the global upper certificate (11),
and self-consistency for 18 optimized models. It uses full references,
arbitrary singular joint reference supports, entangled rank-one reference
supports, and controlled noncentral references with collapsing Q. The
96 trial-source comparisons include singular joint sources and pure
retained source marginals. It also evaluates (18)--(19) at 90 decimal
digits, including m=32 in the simultaneous-collapse array, using the
analytically reduced scalar expressions rather than a dense matrix with
an underflowed tiny marginal eigenvalue.

replay-output.json reports PASS. Maximum pressure-identity error is below
3.7e-15, maximum Bregman-identity error below 2.7e-13, and maximum solved
logarithmic marginal mismatch half-oscillation below 2.5e-13. These are
floating diagnostics of the proved identities. No numerical assertion
here certifies a universal pressure inequality or an above-six seed.
The exact lower certificate (18) and analytical proofs establish their
claims independently of these floating computations.

7. REMAINING SCOPE, ATTRIBUTION AND OUTPUTS

The settled source-level claim is: every strictly penalized centered Petz
source problem has a unique self-consistent full-support optimizer, its
retained-field pressure maximum is attained and has no other stationary
points, and every trial field has the explicit global certificate (11).
Equations (12)--(17) connect that solved optimization structure EXACTLY to
the original coefficient question while retaining actual physical marginals.

The remaining exact inequality at c=6 is (12) for ALL supported references,
joint projections and bounded t, for arbitrarily small epsilon. This
attempt does not prove that inequality or give a counterexample. In
particular the retained field A may still diverge, sigma may change support
and rank without bound, and h^2/epsilon requires increasingly accurate
self-consistency as epsilon becomes small. These are stated residual
problems, not suppressed assumptions. There is no uniform environmental
cap k(eta), no proof or disproof of XXII 1183.1, and no new all-encoder
physical obstruction. The original ordinary Petz sharp constant remains
open. The source replacement is not advertised as score-preserving
compression of the original input.

The standard ingredients are finite-dimensional entropy continuity and
strict convexity, DPI, Pinsker, Gibbs variationality, the entropy derivative
at a support boundary, and supported Petz equality. The centered witness
and unpenalized Gibbs completion are credited to Base 35, as above. The
theorems and penalty removal here are new deductions relative to those
inspected antecedents. No independent agent audit, model diversity,
external priority, Lean/kernel verification or official acceptance is
claimed. No Oracle or additional dispatch was used.

Only this persistent research directory and the explicitly required
runner result/sentinel are written. There was no repository mutation,
extra worktree, build or download. Regenerable unused source excerpts
are removed at closeout; pinned primary antecedents, exact source hashes,
this proof, the replay source and replay output remain as the research
deliverable. No build cache or worktree was created to retire.
```

$\square$

## 1277. A global Gibbs iteration

**theorem 1277.1 (monotone Petz pressure evaluation).** On the actual supports of theorem 1276.1, the Gibbs iteration started from the reference gives monotone pressure convergence also at zero penalty. If $a=1+\epsilon>1$ and $t$ is the fixed tilt, the gap after $N$ source updates is at most $2t/(a^N-1)$, independently of rank and spectral floors. At zero penalty the exact bound uses the initial relative entropy of any maximizing source divided by $N$. A supplied strict pressure witness yields the explicit iteration threshold below.

Proof. Retain the relative entropy of a trial source to each iterate. The one-step identity yields a weighted telescoping estimate with the physical marginal.

```text
MONOTONE GLOBAL ITERATION FOR THE ACTUAL PETZ PRESSURE

In petz/proof.txt use the same supported matrices sigma,Q,H and physical
map T. Fix t>=0 and a=1+epsilon with epsilon>=0, including the unpenalized
case. Write
  F(x)=t Tr(xH)-a D(x||sigma)+D(Tx||Q),     V=max_x F(x),
  Psi(A)=a log Tr exp(log sigma+(T^*(A)+tH)/a)
                   -log Tr exp(log Q+A).
All optimizations and iterates are on the actual reference supports.
In particular this result also permits a singular optimal source when
epsilon=0.

Start x_0=sigma and set, for k>=0,
  P_k=T(x_k),  A_k=log P_k-log Q,
  x_(k+1)= exp(log sigma+(T^*(A_k)+tH)/a)
                     /Tr exp(log sigma+(T^*(A_k)+tH)/a).
Remove the scalar part of A_k if using three real traceless qubit
coordinates. Every iterate is faithful on the support of sigma, and
every P_k on the support of Q. The formula is exact in finite dimension.
One can view each step as linearizing the retained relative entropy and
then solving the full Gibbs source maximization.

For each supported source x, singular sources included, one has
  F(x)-Psi(A_k)
    = D(Tx||P_k)-a D(x||x_(k+1))
    <= D(x||x_k)-a D(x||x_(k+1)).                     (1)
Indeed log Tr exp(log Q+A_k)=0 and substitution of log x_(k+1)
proves the identity. The inequality is data processing for T.
At x=x_(k+1) the exact identity reads
  F(x_(k+1))=Psi(A_k)+D(P_(k+1)||P_k).
At x=x_k the right-hand inequality in (1) gives Psi(A_k)>=F(x_k),
so
  F(x_k)<=Psi(A_k)<=F(x_(k+1))<=Psi(A_(k+1))<=V.        (2)

For N>=1 let W_N=1+a+...+a^(N-1). Multiply (1) by a^k for
0<=k<N and sum. Telescoping and (2) give the simultaneous bound
  Psi(A_(N-1)) >= F(x)-D(x||sigma)/W_N                 (3)
for every physical source x, with W_N=N when epsilon=0 and
W_N=(a^N-1)/epsilon when epsilon>0. In particular the pressures
monotonically converge to V even without the penalty. At epsilon=0,
the upper bound V-Psi(A_(N-1))<=D(x_*||sigma)/N uses any actual
optimal source x_*, which exists by compactness and continuity on the
finite support, even if singular. For epsilon>0 the unique optimizer
x_* of petz/proof.txt has V>=0 and hence
  epsilon D(x_*||sigma)<=t Tr(x_* H)-Delta_(x_*)<=2t.
Thus
  0<=V-Psi(A_(N-1))<=2t/(a^N-1).                       (4)
This rate has no ambient-rank or spectral-floor constants. One also
gets a D(x_*||x_(k+1))<=D(x_*||x_k) from (1), so the iterates
converge in trace norm to the unique penalized optimizer. At epsilon=0
only value convergence is used.

For a supplied strict witness F(x)>ct^2/4, (3) implies an iterate
exceeds ct^2/4 as soon as W_N>D(x||sigma)/(F(x)-ct^2/4). For
epsilon>0 the logarithmic-marginal-mismatch certificate of
petz/proof.txt also provides an a posteriori upper interval. The
fixed finite reference and sign witness are those of the original
coefficient test, all marginals in (1) are actual, and the Gibbs
iteration changes no criterion or physical compression quantifier.
```

$\square$

## 1278. Zero-penalty boundary maximizers

**theorem 1278.1 (exact boundary optimizer test).** In the zero-penalty ordinary Petz envelope on a faithful reference support and a retained qubit, every singular source maximizer has a pure retained marginal. Its retained line reduces the joint support, the tilted generator has zero cross block, and its sector Gibbs pressure dominates the other sector pressure. Those conditions are also sufficient. At a pressure tie, equal ambient environmental Gibbs laws allow precisely the product states with that common environmental law, while distinct laws allow precisely diagonal Gibbs mixtures. A finite unpenalized retained field attains if and only if some maximizing source is faithful on the joint support.

Proof. The entropy perturbation and exact directional derivative give the reducing-support and zero-coupling criteria.

```text
EXACT BOUNDARY CLASSIFICATION FOR THE ZERO-PENALTY PETZ ENVELOPE

Use the same finite reference sigma>0 on its actual support S, supported
retained qubit T, Q=T(sigma)>0, physical centered witness H and tilt t as
in petz/proof.txt. Put
  K = log sigma - T^*(log Q) + tH,
  F_0(x) = Tr xK + S(x) - S(Tx)
where S(x)=-Tr x log x denotes entropy in this formula. The envelope
is concave and continuous on supported densities. Distinguish the
reference support subspace S from the entropy notation S(x).

A nonfaithful maximizing source can only have pure retained marginal
P=|p><p|. Let E be the ambient projection |p><p| tensor I. Then S
reduces E and the source is faithful on S_0=ES. Put S_1=(I-E)S.
Both sectors are nonzero by Q>0. In the sector decomposition, write
K_ij for the blocks of K, and V_i=log Tr_(S_i) exp(K_ii).
A boundary maximizer with marginal |p><p| exists if and only if
  S reduces E, K_01=0, and V_0>=V_1.
It is then the Gibbs state exp(K_00)/Tr exp(K_00) on S_0.

In this block-diagonal case the entire maximum is max(V_0,V_1).
If V_0>V_1 the maximizing source is unique and is the boundary
Gibbs law on S_0. If the two sector pressures are equal, the
block-diagonal part of every maximizing source is a probability
mixture of the two sector Gibbs laws, and the remaining coherences
are exactly those for which relative entropy data processing is
an equality for the source and its block dephasing. If there is
no reducing retained line with K coupling zero, every zero-penalty
optimizer is faithful and the unpenalized retained field is attained.

Proof. Let x be an optimal source with support projection P_x on S,
and Q_x the support projection of Tx. Since Tx has no mass on I-Q_x,
each vector in the support of the ambient source belongs to
ran(Q_x tensor I). Thus P_x<=T^*(Q_x) as operators on S.
For x_s=(1-s)x+s sigma, the entropy gain of x in its zero
eigenvalues has leading term
  s log(1/s) Tr sigma (I-P_x)
with O(s) error. The analogous retained term is
s log(1/s) Tr Q(I-Q_x). Their difference has coefficient
  Tr sigma (T^* Q_x-P_x)>=0.
The linear term changes by O(s). At a maximum this coefficient
must vanish. Faithful sigma on S then forces P_x=T^*Q_x.
If Tx is faithful this gives P_x=I. Otherwise Q_x is a rank-one
retained projection, and the compression T^*Q_x of E to S is a
projection. S therefore reduces E. Indeed if v lies in S, the
squared norm of the component of Ev outside S is
<v,(T^*Q_x-(T^*Q_x)^2)v>=0. This also identifies P_x with the
projection onto S_0=ES. Gibbs optimization on S_0, where Tx is
fixed and pure, gives x=x_0=exp(K_00)/Tr exp(K_00) and value V_0.

Consider an arbitrary density y on S and the variation
(1-s)x_0+s y. Write m=Tr y_11. For m>0 let B=y_11/m. The
one-sided derivative at s=0 is exactly
  m (Tr B K_11 + S(B) - V_0) + 2 Re Tr y_01 K_10.       (1)
To verify it, the retained small eigenvalue is sm+O(s^2) and
the small joint eigenvalues are s times the eigenvalues of
y_11 up to O(s^2). Zero values contribute O(s^2 log(1/s)).
The entropy terms proportional to m s log(1/s) cancel, and
the first-order entropy constants cancel using Tr y_00-1=-m.
The finite entropy term from the joint small eigenvalues is
m S(B). On S_0 use K_00-log x_0=V_0 I. For m=0, positivity
of y gives y_01=0, and the derivative is zero.

If K_10 is nonzero choose unit vectors v in S_0 and w in S_1 with
a nonzero cross matrix element. Take the pure y on
sqrt(1-m)v+exp(i phi)sqrt(m)w and choose phi to make its cross
term positive. For small positive m the cross part of (1) is
strictly positive of order sqrt(m), whereas its first term is
O(m). This contradicts maximality. If K_10=0, the supremum of
the coefficient of m in (1) is V_1-V_0 by the finite Gibbs
variational formula. Thus V_1<=V_0 is necessary. It is sufficient
because the right derivative in every direction is then nonpositive
and the function is concave.

For the full block-diagonal classification write D(x) for the
sector pinching and D_R for retained dephasing. They satisfy
T D(x)=D_R(Tx). When K_10=0 the change in F_0 under this
pinching is
  F_0(D(x))-F_0(x)
    = D_rel(x||D(x))-D_rel(Tx||D_R(Tx)) >=0.
Here D_rel denotes relative entropy and the supported terms are
finite. Equality is precisely the supported Petz equality condition.
The dephased objective is the probability-weighted sum of the
two conditional Gibbs objectives, because the binary mixing entropy
cancels between joint and retained. Its maximum is max(V_0,V_1).
Equality requires every occupied block to be the corresponding
Gibbs state and its pressure to be maximal. If only one sector
is occupied all off-diagonal blocks vanish by positivity. If
both pressures are equal, the preceding supported equality
condition gives precisely the possible additional coherences.

Finally if no boundary maximizer exists, an attained source optimizer
is faithful on S and has faithful retained marginal. The ordinary
interior stationarity and Gibbs variational identity from petz/proof.txt
then give an attaining finite field at zero penalty, though uniqueness
is not inferred. This complements the pure auxiliary limiting pressure
of Theory Base §35 with an exact test for the source boundary to be
globally maximizing. No fixed spectral floor is used across inputs.
```

Explicit coherence and field attainment, from the independent review.

```text
If V_0=V_1, every diagonal mixture pG_0 direct-sum (1-p)G_1 maximizes.
The manuscript's supported Petz equality condition specifies exactly all
possible additional coherences. It can be made completely explicit here:
write S_i=|i> tensor E_i with E_i environmental subspaces, and let g_i
be G_i extended by zero to the common ambient environment. For 0<p<1
set c=(Tx)_01. Equality in DPI for (x,Dx), using its supported Petz map,
forces the ambient off-diagonal environmental block to be
 x_01=c sqrt(g_0) sqrt(g_1).
Taking its environmental trace gives
 c=c a, where a=Tr[sqrt(g_0)sqrt(g_1)]<=1.
The bound is Hilbert–Schmidt Cauchy–Schwarz for the two trace-one densities;
a=1 holds exactly when g_0=g_1. Therefore:

 (a) If g_0!=g_1, all optimizer coherences vanish. The complete optimizer
     set is exactly the diagonal mixtures of the two Gibbs laws.
 (b) If g_0=g_1=g, their environmental supports agree, S=C^2 tensor
     supp(g), K=I_2 tensor (log g+V_0), and the complete optimizer set is
     {tau tensor g : tau is any retained qubit density}.

Indeed in (b), F(x)=V_0-D(x||Tx tensor g), which also proves the stated
set directly, including pure tau. At p=0 or 1 positivity already gives
the corresponding endpoint. This derivation excludes hidden coherences
with zero retained trace as well as extra singular mixed-retained states.
It confirms the manuscript's implicit equality description rather than
repairing it.

6. Finite unpenalized field attainment — exact criterion

For a finite Hermitian retained field A define
 Psi_0(A)=log Tr exp(log sigma+T*A+tH)-log Tr exp(log Q+A),
 eta_A=exp(log Q+A)/Tr exp(log Q+A),
 Gamma_A=exp(log sigma+T*A+tH)/Tr exp(log sigma+T*A+tH).
Both densities are faithful on their reference supports. Gibbs variationality
and the retained relative-entropy variational identity (by approximation
for singular marginals) give sup_A Psi_0(A)=max_x F(x)=V. Direct expansion
also gives F(Gamma_A)=Psi_0(A)+D(TGamma_A||eta_A).
Thus finite field attainment implies a faithful source maximizer and
TGamma_A=eta_A.

Conversely, at any faithful maximizer x, P=Tx is faithful and interior
stationarity is
 K-log x+T*log P=V I_S.
Taking A=log P-log Q gives Gamma_A=x, eta_A=P, and Psi_0(A)=V.
This is a finite matrix field; no limiting interchange is involved.
Its global validity can also be checked by the identity
 V-F(y)=D(y||x)-D(Ty||P)>=0
for every supported density y, including singular y.

Consequently a finite field attains if and only if a faithful source
maximizer exists. In terms of the boundary classification this is:

 - If no retained line both reduces S and has K_01=0, every optimizer is
   faithful and finite attainment holds, just as the manuscript states.
 - If there is such a line and V_0!=V_1, the unique optimizer is the Gibbs
   law on the higher-pressure sector, and finite attainment fails.
 - If there is such a line and V_0=V_1, finite attainment DOES hold, despite
   the presence of boundary optimizers. Any 0<p<1 diagonal Gibbs mixture
   is faithful on S and is attained by
   A=log diag(p,1-p)-log Q (modulo a scalar).

These cases exhaust the possibilities. In particular the mere presence of
a boundary maximizer does not imply nonattainment, and absence of every
zero-coupling reducing line is sufficient but not necessary for attainment.
The manuscript does not make either of those incorrect converse claims.
No uniqueness of a finite maximizing field is asserted at zero penalty.
```

$\square$

## 1279. Provenance and scope

Base §35 supplies the centered physical witness, the free-auxiliary Gibbs identity and the square completion. Base §36.3 supplies the pure-auxiliary limit, with this locator corrected in the publication rendering. The source and coherence tests characterize when that slice reaches the global maximum. The positive-penalty optimizer, logarithmic mismatch certificate and weighted pressure iteration use the same physical trace and actual recomputed marginals. The coefficient-six inequality and same-input environmental localization remain open. [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

petz/proof.txt SHA-256 `739f917e55e3ab94236a40c03e825a4b8f5fb956210c5ceef341958d7538e7aa`.

petz/pressure-iteration.txt SHA-256 `92da5d4122f703567d14cc4881c6b19471a03757a73d210c904f1df165530247`.

petz/zero-penalty-boundary.txt SHA-256 `a0184659f7299c2255fb6016708db2ee843acff65fe6b04847b582d827d3e841`.

petz-audit/audit.txt SHA-256 `2f94e08c63a0d2051416663103e9c746ffd218179f7713e5dd0c8402a9ee54af`.

iteration-audit/audit.txt SHA-256 `05f5e9a50250df12188502d39b5868c38a995db6f9b327afa93a10cbd10455a9`.

boundary-audit/audit.txt SHA-256 `61c435b92994b70c78e0e62bd5b929c1c801cc228f21840cb9d12ca576f85896`.

## 追加锚（本行以下为增补区）

## 1280. Ordinary Petz pressure near a reducing retained line

**theorem 1280.1 (faithful strict witnesses and cross-block pressure bounds).** In the actual supported ordinary Petz problem with a retained qubit, every singular maximizer of the zero-penalty pressure obeys the coefficient-six inequality. Any strict pressure violation has a faithful optimizer and attains its value at a finite unpenalized retained field. When a retained line splits the joint support, the pressure has the dimension-uniform bounds below in terms of its sector Gibbs values, cross-block norm and environmental fidelity. The fidelity-dependent estimate is attained on an actual supported two-dimensional partial trace.

Proof. The sector Gibbs weights give a second, exact entropy loss for the original partial trace. Its measured recovery inequality yields the stronger cross-block bound.

```text
Ordinary Petz pressure near a reducing retained line

Use the finite supported partial-trace setting of Theory XXIV, §§1276–1278,
at 0fd07b0e52c4ea17f89e5ec8194562f7f5a06328. Let S be the joint reference
support, sigma be a density faithful on S, T be the supported partial trace
onto a retained qubit, and Q=T(sigma)>0. Let R_sigma be the supported
ordinary Petz channel. For a Hermitian contraction W on S, put
H=W-T* R_sigma*(W), and fix t>=0. The zero-penalty source objective is
    F(x)=t Tr xH-Delta(x)=Tr xK+S(x)-S(Tx),
    K=log sigma-T*(log Q)+tH.
Here Delta uses the actual marginal Tx, and S(x) denotes entropy. Put
V=max_x F(x) on densities supported by the joint reference support.

Suppose a retained line p and its orthogonal line split the joint support
as S=S_0 direct sum S_1, with S_i=|i> tensor E_i for environmental subspaces
E_i in the same ambient environment. In particular this hypothesis holds
for every retained basis when sigma is faithful on the entire physical
product. Both S_i are nonzero since Q>0. The tilted field K may have a
nonzero cross block C=K_01. Write
    v_i=log Tr exp K_ii,      g_i=exp(K_ii-v_i),
    delta=||C||_infinity,   f=||sqrt(g_0)sqrt(g_1)||_1,
where g_i denote environmental densities extended by zero. Write
L(a,b,c)=(a+b)/2+sqrt(((a-b)/2)^2+c^2).

1. The paired pressure estimates

Uniformly in the dimensions, support ranks and reference eigenvalues,
    V <= min{ L(v_0,v_1,delta),
               log cosh(delta)+L(v_0,v_1,f tanh(delta)) }.           (1)
There is also the more detailed one-variable upper bound
    V <= max_(0<=p<=1) [p v_0+(1-p)v_1
             +log(p A_0+(1-p) A_1+2 sqrt(p(1-p)) kappa)],          (2)
where J is the Hermitian cross-block part of K, the blocks of exp J
are taken on S_0 and S_1, and
    A_i=Tr g_i (exp J)_ii,
    kappa=|Tr (exp J)_10 Omega|,
    Omega=int g_0^((1+is)/2) g_1^((1-is)/2) beta(s) ds.
Here beta is the probability weight of the universal averaged rotated
Petz map, in its rotation parameter s. Powers have their supported
meaning, including ambient zero eigenvalues. The choice of sign of s
is immaterial for the symmetric weight. The operator Omega maps E_1
to E_0, so its displayed trace is well-defined even if the two
environmental supports differ.

Proof. For any x let P=Tx, p=P_00, and let x_d and P_d be the diagonal
parts. If p=0 or 1, positivity sets the cross block of x to zero and the
corresponding Gibbs variational principle gives exactly the bound v_i.
Assume 0<p<1. Put
    G_p=p |0><0| tensor g_0+(1-p)|1><1| tensor g_1.
This is faithful on S, with TG_p=P_d and with the actual diagonal
weights of x. Direct expansion on these supports gives the identity
    F(x)=p v_0+(1-p)v_1+Tr xJ-D(x||G_p)+D(P||P_d).                (3)
The last two terms are minus the true Umegaki loss for the same T.
They have nonpositive sum by data processing. Positivity of x gives
||x_01||_1<=sqrt(p(1-p)), for instance by factorizing x=AA* and applying
Schatten Hölder to its two row blocks. Therefore the first bound of (1)
follows by maximizing p v_0+(1-p)v_1+2delta sqrt(p(1-p)), the
Rayleigh value of a real symmetric 2x2 matrix with nonnegative
off-diagonal.

For the second bound use the universal strengthened data-processing
inequality with measured relative entropy
    D(x||G_p)-D(P||P_d) >= D_M(x||Y),
where Y is the averaged rotated Petz return of P for the reference G_p.
This is Sutter–Berta–Tomamichel, Multivariate trace inequalities,
arXiv:1604.03023, Theorem 4.1, in the finite supported convention.
The same input is used in Theory I §97 with Yang v2, Theorem II.2.
Every rotated map sends P_d to G_p, and its explicit formula sends
the off-diagonal entry P_01 to
    P_01 g_0^((1+is)/2) g_1^((1-is)/2).
Indeed the powers of the two actual scalar weights cancel against the
retained inverse powers in the rotated formula. The terms involving
E_i are the ambient block of the identity environment map restricted
to the two subspaces. Thus Y has diagonal blocks p g_0 and (1-p)g_1
and cross block P_01 Omega. No recovery against the original
sigma is substituted in F or H.

Measure the spectral projections of J on x and Y. For their probabilities
a_j,b_j and eigenvalues lambda_j, the classical Gibbs inequality gives
    Tr xJ-D_M(x||Y) <= sum a_j lambda_j-D(a||b)
                      <= log sum b_j exp lambda_j.
The formula remains true if some b_j vanish by the extended convention
for D. Expanding the trace of Y exp J and using |P_01|<=sqrt(p(1-p))
gives (2). The diagonal blocks of exp J are respectively
cosh sqrt(CC*) and cosh sqrt(C*C), so A_i<=cosh delta. Its cross block
has norm <=sinh delta. Each matrix in the integral defining Omega
has trace norm f by its left and right imaginary powers on supports.
Consequently kappa<=f sinh delta. The logarithm in (2) is bounded by
    log cosh(delta)+2 f tanh(delta) sqrt(p(1-p))
using log(1+u)<=u. Maximize by the same Rayleigh argument to get (1).
The endpoints of (2) are legitimate upper bounds by A_i>=1.
All constants use actual supported quantities from a single field K.

2. Consequences for the original coefficient-six question

The existing pure retained-source estimate at actual reference Q is
    e(x)^2 <= c_p(Q) Delta(x),
    c_p(Q)=12/(2+gamma_Q),   gamma_Q=(ell/2)/sinh(ell/2),
    ell=log(q_max/q_min),
with the value at ell=0 by continuity. The source predicate requires
Tx to be pure and no other restriction on the supported joint source.
Use the independently approved ordinary proof
petz-pure-retained-sharp-six-next-proof.txt (SHA-256
970ec3a2b0d162bd6882377cb0388f2b6411224d64a7bb9c82963dd668993a32),
and the support and sharpness records in goal.json
petz_pure_retained_qubit_sharp_six_20261122. The main Lean
QubitGibbsDeficit.ordinary_petz_reducing_supporting_line gives the
compatible reducing variational formulation. The displayed sharp
spectral bound is imported here at its ordinary proof status.

Each actual sector Gibbs state has pure marginal. Trace duality
and square completion give
    v_i <= c_p(Q) t^2/4.
Thus both margins m_i=(3/2)t^2-v_i are nonnegative, strictly positive
when t>0. In particular every reducing K with delta=0 excludes pressure
above (3/2)t^2. By XXIV §1278 every singular maximizing source for the
zero-penalty problem lies in that case. Hence any strict pressure
violation has only faithful maximizing sources and the finite
unpenalized retained pressure attains it. The positive penalty is
unnecessary for this strict-excess reduction.

More generally each of the following conditions suffices at this
physical reference, witness, tilt, and retained split:
    delta^2 <= m_0 m_1,                                            (4)
or
    m_i >= log cosh(delta) for i=0,1 and
    f^2 tanh(delta)^2 <= (m_0-log cosh(delta))(m_1-log cosh(delta)).
                                                                    (5)
These are precisely the positive-semidefinite tests for (1) at level
(3/2)t^2. They also bound every positive-penalty source objective since
the added term is minus epsilon D(x||sigma). In (4), one may use only
the lower margin (6-c_p)t^2/4 for the higher-pressure sector and the
actual pressure gap v_high-v_low for the other sector. For an actual
input pair with e=||rho-R_sigma(P)||_1>0, set W to its residual sign
and t=e/3. If a split satisfies (4) or (5), then
    (e/3)e-Delta <= V <= (3/2)(e/3)^2
and the original finite-pair e^2<=6Delta follows. This uses the actual
recomputed benchmark at the original sigma and P. Uniformity of the
inequality requires no positive lower bound on q_min or g_i. The
criterion itself depends on these quantities through sectors and
the available margins.

3. An attaining physical example and a separation of the tests

Take two orthogonal environmental unit vectors u,v and joint support
spanned by |0> tensor u and |1> tensor v. Let sigma be diagonal with
weights q,1-q, 0<q<1, and W exchange these two vectors. T erases the
off-diagonal in this supported two-dimensional system, Q is the stated
diagonal, and R_sigma*(W)=0. Thus K=tW on S, both v_i=0, delta=t,
and f=0. For x=(I+tanh(t)W)/2 on S, its actual marginal is I/2 and
F(x)=log cosh(t), by the two-dimensional Gibbs identity. Consequently
the refined bound in (1) and (2) is attained for every finite t.
For 0<t<2/3, condition (4) fails since t>(3/2)t^2, whereas (5) holds
since log cosh(t)<=t^2/2. This verifies that the improvement by
environmental distinguishability occurs for the actual Petz pressure,
not only for an arbitrary external generator.

The separation persists on faithful product supports. Take
sigma=diag(q,1-q) in the retained basis with conditional environmental
densities g_0=diag(1-h,h), g_1=diag(h,1-h) in the environmental basis
(u,v), and 0<h<1/2. Use W as the same exchange on the two-dimensional
span and zero elsewhere, a Hermitian contraction. The ordinary
R_sigma*(W) still vanishes since the environment cross matrix has zero
weighted trace. Then delta=t and v_i=0 as before, while
f=2 sqrt(h(1-h)). For any fixed 0<t<2/3 choose h small enough that
log cosh(t)+f tanh(t)<(3/2)t^2. The strict gap in both tests
persists under small perturbations of the faithful joint reference
by ordinary finite-matrix continuity, including perturbations with a
nonzero retained off-diagonal in this basis. The singular example
already gives the exact sharp quadratic correction log cosh(t).

Scope. This settles the singular-maximizer branch of the sharp
coefficient problem and supplies quantitative criteria for the
coupled branch. General faithful optimizers that fail both criteria
and actual same-input environmental compression remain open.
```

$\square$

## 1281. Provenance and scope

The pressure and zero-penalty classification come from §§1276–1278. The pure retained-source bound comes from the independently reviewed ordinary proof cited in §1280. The variational interpretation also uses the existing Lean reducing-line theorem. The measured relative entropy recovery input is Sutter, Berta and Tomamichel, Theorem 4.1. [arXiv:1604.03023](https://arxiv.org/abs/1604.03023)

The general faithful-optimizer coefficient and same-input environmental compression remain open. [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

Author proof SHA-256 `988e91fcdb4e38f1df9c6229225b4bba58142d3272fbb4d1d1234aa551d9ecc0`.

Independent audit SHA-256 `d8d841e7ba9ea3abfd608fa6a323f4a5774df1fd4cb6d419997440d74bf10596`.

## 追加锚（本行以下为增补区）

## 1282. Logarithmic pressure response across an imperfect environmental overlap

**theorem 1282.1 (noncontained environmental support).** Fix the two Gibbs sectors of §1280 with $v_0>v_1$. Perturb the cross block by $sC$, $s\downarrow0$. If the winning environmental support is not contained in the other sector, then the optimum increases by $s^2\langle C,M^{-1}C\rangle/(2\log(1/s))+o(s^2/\log(1/s))$, with $M$ the explicit positive quadratic form below. The retained output is the actual partial trace on arbitrary overlapping environmental supports.

Proof. The joint and retained coherence entropies give the same logarithmic scale. Their difference has the positive metric below, and a physical joint rotation attains its optimized coefficient.

```text
Sharp logarithmic response when the winning environmental support
has a component outside the other sector

In the supported split of petz/proof.txt fix the two sector fields
K_0,K_1 with Gibbs states g_0,g_1 and v_0>v_1. The ambient retained
partial trace sends an off-diagonal block Z:E_1 -> E_0 to
ell(Z)=Tr_E Z, with the block extended by zero to the ambient E.
For a fixed matrix C:E_1 -> E_0, perturb the diagonal field by
off-diagonal blocks sC and sC*, s>0, and let V(s) maximize
    Tr x K(s)+S(x)-S(Tx)
over physical supported densities. Let R:E_1 -> E_0 be the
compression of the ambient identity so ell(Z)=Tr R*Z. Assume
a=Tr_E g_0 Pi_(E_1)<1, equivalently E_0 is not contained in E_1.
Define the positive definite quadratic form and its operator
    M[Z]=Tr Z* g_0^(-1) Z-|ell(Z)|^2 = <Z,M Z>_HS.
Then
    V(s)=v_0 + s^2/(2 log(1/s)) <C,M^(-1) C>_HS
                  + o(s^2/log(1/s)).                              (1)
The coefficient is explicitly
    <C,M^(-1) C>_HS =
      Tr g_0 C C* + |Tr R* g_0 C|^2/(1-a).                         (2)
This is a fixed-field asymptotic on the full supported state space.
For orthogonal E_0,E_1 its coefficient is Tr g_0 CC*.

Proof. At s=0, the minimizing relative entropy within each sector
and the positive pressure gap show that the unique maximizing
source is g_0 direct sum 0. This follows by dephasing as in the
exact reducing case of Theory XXIV §1278. For a maximizing
source x_s at s>0, write A and B for its diagonal blocks,
Z for its cross block and p=Tr A, q=Tr B=1-p. The crude block
bound used in petz/proof.txt gives
    V(s)<=v_0-q(v_0-v_1)+2s||C|| sqrt(pq).
Since V(s)>=v_0, every maximizing source has q<=C_0 s^2.
Also A converges to g_0 along all such maximizers, by compactness,
uniform convergence of the objectives, and uniqueness at s=0.
In particular the eigenvalues of A are bounded below eventually.
If q=0 there is no increase, so consider only q>0.

Let x_d=A direct sum B and P=Tx. The exact dephasing decomposition is
    F_s(x)= F_0(x_d)+2s Re Tr C*Z
               -[D(x||x_d)-D(P||P_d)],
where P_d=diag(p,q). We bound the bracket as q tends to zero:
    D(x||x_d)-D(P||P_d)
          >= log(1/q) [M[Z]-o(1)||Z||_2^2]                         (3)
uniformly for these maximizing states. To verify the joint term,
write J_Z for the Hermitian off-diagonal matrix with entries Z,Z*.
For faithful x, the relative entropy D(x||x_d) is the second-order
integral of the entropy Hessian along x_theta=x_d+theta J_Z,
0<=theta<=1, since the first derivative of Tr x log x at x_d
vanishes on J_Z. For positive alpha, positivity of x and
Cauchy–Schwarz on the blocks give
    x_theta <= diag((1+alpha)A,(1+1/alpha)B)
             <= diag((1+alpha)A,b_q I),    b_q=(1+1/alpha)q.
The Hessian in a Hermitian direction X is
    H_L(X)=int_0^infinity Tr X(L+rI)^(-1)X(L+rI)^(-1) dr.
It decreases when positive L increases in operator order:
for 0<U<=V, the difference Tr XVXV-Tr XUXU equals
Tr X(V-U)XV+Tr XUX(V-U), both nonnegative. Use inverse
order for each resolvent. In an eigenbasis of A, the Hessian
of the displayed block bound in direction J_Z is
    2 sum_(i,j) [(log((1+alpha)a_i)-log b_q)
                       /((1+alpha)a_i-b_q)] |Z_ij|^2.
Choose alpha=1/sqrt(log(1/q)). Uniformly for A near g_0 this is
at least 2 log(1/q) [Tr Z*A^(-1)Z-o(1)||Z||_2^2].
Integrating with weight 1-theta yields the bound with no factor
two. Singular x follows by replacing it by a positive mixture
with A direct sum qg_1, then taking the weight to zero at fixed
p,q,A. The entropy D(x||x_d)=S(x_d)-S(x) is continuous here.

For the retained term put z=ell(Z) and j=q-lambda_min(P).
Since q<1/2 eventually, 0<=j<=min(q,|z|^2/(p-q)) by the
2x2 eigenvalue formula. The binary entropy difference is
    D(P||P_d)=H(q)-H(q-j) <= j[log(1/q)+1].
Indeed H'(u)=log((1-u)/u)<=-log u, and
int_(q-j)^q -log u du <= j log(1/q)+j, even for j=q.
Since (p-q)^(-1)=1+O(q), this gives the stated subtraction
|ell(Z)|^2 log(1/q) up to o(log(1/q))||Z||_2^2. The joint
estimate and A->g_0 prove (3).

Weighted Hilbert–Schmidt Cauchy–Schwarz gives
    |ell(Z)|^2 <= a Tr Z* g_0^(-1) Z,   a=Tr R*g_0 R<1.
Thus M is positive definite. Equation (2) follows by inverting
the rank-one subtraction from the left multiplication operator
Z -> g_0^(-1)Z. In (3) the lower bound can consequently be
written as (1-o(1)) log(1/q) M[Z]. Also F_0(x_d)<=v_0 and
log(1/q)>=2 log(1/s)-O(1). Completing the square in Z gives
    V(s)-v_0 <= s^2 <C,M^(-1)C>_HS/(2 log(1/s)) (1+o(1)).
This remains true when q=0.

For a matching trial let Z_*=M^(-1)C, B_*=g_0^(-1)Z_*, and
h=s/(2 log(1/s)). For C!=0 rotate the winning sector state by
    U_h=exp h [ 0     -B_*
                B_*^*   0 ],
    x_h=U_h (g_0 direct sum 0) U_h*.
Its cross block is hZ_*+O(h^3), its lower population is
h^2 Tr Z_*^*g_0^(-1)Z_*+O(h^4), and its diagonal expected
field changes by O(h^2). Joint entropy is preserved. The actual
retained small eigenvalue equals h^2 M[Z_*]+O(h^4) by its two
entries and the determinant, and M[Z_*]>0. Thus retained entropy
is 2 log(1/s) h^2 M[Z_*]+o(s^2/log(1/s)). The exact expected
cross field is 2sh Re Tr C*Z_*+O(sh^3). Substituting h and
M[Z_*]=Re Tr C*Z_* gives the matching coefficient in (1).
When C=0 the original block maximum is unchanged.

Physical example. Take orthogonal E_0,E_1, faithful densities tau_i
on those sectors, sigma=q_0 tau_0 direct sum q_1 tau_1, positive
q_i, and fixed 0<t<=2/3. In a two-dimensional E_0 take tau_0=I/2
and D=diag(d,-d) with 0<d<1. Take W_s=diag(D,0)+(s/t)J_C, with
J_C the Hermitian cross-block field of C. This is a Hermitian
contraction for small s. T kills cross blocks and R_sigma* W_s=0
by the zero sector means. The original ordinary-Petz tilted
generator has K_0=log tau_0+tD, K_1=log tau_1 and cross sC.
Its v_0=log cosh(td)>v_1=0, and every asymptotic uses actual
joint states on the physical support.

Consequence and remaining case. The response can have the sharp
scale s^2/log(1/s) when the winning Gibbs state has mass outside
the opposing sector. If E_0 is contained in E_1, the quadratic
form in (3) has a null direction Z=g_0 R. Formula (1) is asserted
only for the strictly positive form. The general faithful
coefficient-six bound and same-input compression remain open.
```

$\square$

## 1283. Quadratic pressure response with a shared environmental support

**theorem 1283.1 (contained environmental support).** In the setting of §1282 suppose the winning environmental support is contained in the other sector. The pressure increases by $s^2|c|^2/g+o(s^2)$ with the stated coherent pairing $c$ and entropy-corrected gap $g>0$. If $c=0$, the logarithmic response holds with $\langle C,M^\dagger C\rangle$ in place of the strictly positive inverse coefficient. The asymptotics optimize over the full actual supported source space, and the quadratic rate is attained for a supported ordinary Petz pressure.

Proof. Keep the coherent null direction of the entropy metric. The finite correction yields the exact denominator. When the linear field vanishes on this direction the remaining positive form gives the logarithmic coefficient. In that case $M(g_0 C)=C$ because $\operatorname{Tr}(R^*g_0C)=0$. Any two solutions differ by a multiple of $g_0R$, which is orthogonal to $C$. Thus $\langle C,M^\dagger C\rangle=\operatorname{Tr}(g_0CC^*)$. In the physical example below, the choice $u=e^{4td}/(1+e^{4td})$ realizes this case with $C\ne0$.

```text
Quadratic response when the winning environmental support is contained

Keep the field K(s), the split, the two fixed Gibbs sectors and the
strict gap v_0>v_1 of petz/logarithmic-pressure.txt. Now suppose
E_0 is contained in E_1. Let R:E_1->E_0 be the overlap compression
and use g_0 also for its zero extension to E_1 when applying entropy
on E_1. Put
    c=Tr C* g_0 R,       g=v_0-v_1+D(g_0||g_1)>0.
The entire supported maximum has the expansion
    V(s)=v_0+s^2 |c|^2/g+o(s^2),      s down to zero.                (1)
This gives its leading quadratic response, allowing a zero coefficient.
In contrast to the noncontainment regime, there is a coherent direction
that changes the retained line without changing its conditional entropy.

For lower attainment take the product of g_0 with the retained pure
state on (|0>+s conjugate(z)|1>)/sqrt(1+s^2 |z|^2).
The environmental support lies in both sectors, so this is physical
on the actual joint support and its conditional entropy is S(g_0).
The two diagonal conditional expectations have gap g because
v_1+log g_1=K_1. Its cross block is s z g_0 R+O(s^3).
Thus F_s is v_0+s^2[2 Re(z c)-g |z|^2]+O(s^4).
Choosing z=conjugate(c)/g proves the lower bound.

For the upper bound let x_s be any maximizing source, written as
    [ A       s Z_s
      s Z_s*  s^2 B_s ].
As in the noncontainment argument, the elementary cross-block bound
forces m_s=Tr B_s to stay bounded, and A converges to g_0. Positive
block Cauchy–Schwarz controls Z_s uniformly. Restrict to an arbitrary
convergent subsequence in the bounded pair (B_s,Z_s) with limit (B,Z).
This subsequence method will bound the limsup. Put
    p_s=Tr A=1-s^2 m_s,     z_s=Tr R* Z_s,
    k_s=Tr Z_s* A^(-1) Z_s, D_s=B_s-Z_s* A^(-1) Z_s,
    H_s=(A^(-1) Z_s Z_s* + Z_s Z_s* A^(-1))/2.
The Schur complement gives D_s>=0. The two-by-two retained state has
off-diagonal s z_s and lower population s^2 m_s. Its smaller
eigenvalue is s^2(m_s-|z_s|^2)+O(s^4), uniformly on this subsequence.
The quantity m_s-|z_s|^2 is nonnegative by retained positivity.

Write L=log(1/s). The joint entropy has the expansion
    S(x_s)=S(A)+s^2[-Tr (log A+I)H_s
                   +2 L Tr D_s-Tr D_s log D_s]+o(s^2).              (2)
To see this, take the unitary exp(s U_s) with U_s the
skew-Hermitian off-diagonal generator
    [ 0              -A^(-1) Z_s
      Z_s* A^(-1)    0           ].
Conjugating x_s by its adjoint on the left cancels its order-s
off-diagonal block. The order-s^2 diagonal blocks are A+s^2 H_s
and s^2 D_s. Specifically the first commutator with diag(A,0)
is minus the off-diagonal block of order s divided by s, and one
half of the next cross commutator gives diag(H_s,-Z_s* A^(-1) Z_s).
All matrix remainders in norm are O(s^3). These candidate diagonal
blocks are positive and sum to trace one. Fixed-dimensional entropy
continuity then changes the entropy by O(s^3 log(1/s))=o(s^2).
Expand the first block using the uniform positive lower bound on A,
and use the scaling identity on the second block. This proves (2)
even when D_s degenerates. Throughout, S denotes -Tr X log X also
for subnormalized positive X.

With r_s=m_s-|z_s|^2, the retained entropy is
    S(Tx_s)=s^2[(2 L+1) r_s-r_s log r_s]+o(s^2).                    (3)
It follows from the exact smaller eigenvalue and the binary entropy
expansion, with uniform error by fixed-dimensional entropy continuity
at a perturbation of order s^4. As usual 0 log 0=0.

Use the block Gibbs identity
    Tr A K_0+S(A)=p_s v_0-p_s D(A/p_s||g_0)-p_s log p_s.
Substitution of (2) and (3) shows that the coefficient of s^2
in F_s(x_s)-v_0, apart from the nonpositive term
-p_s D(A/p_s||g_0)/s^2, is
    -m_s v_0 + Tr B_s K_1 + 2 Re Tr C* Z_s
    -Tr (log A+I)H_s + m_s - r_s
    -Tr D_s log D_s + r_s log r_s
    -2 L (k_s-|z_s|^2) + o(1).                                    (4)
In obtaining +m_s use -p_s log p_s=s^2 m_s+O(s^4).
All displayed terms except the logarithmic multiplier are bounded.
Hilbert–Schmidt Cauchy–Schwarz gives
    |z_s|^2<= (Tr A RR*) k_s = p_s k_s,
since here R is a coisometry. The logarithmic term therefore has
nonpositive sign and V(s)>=v_0 implies k_s-|z_s|^2=O(1/L).
At the limit, equality of the weighted Cauchy–Schwarz condition
forces Z=z g_0 R for z=Tr R*Z. Thus k_s converges to |z|^2,
D_s converges to D=B-|z|^2 R* g_0 R and r_s to r=Tr D.
All the bounded terms in (4) converge along this subsequence,
including the entropy at a singular D. Drop the nonpositive
terms, and cancel the scalar first-order entropy components
using m-r=|z|^2 and Tr H=|z|^2. The result is
    limsup [V(s)-v_0]/s^2 <=
      2 Re(z c)-|z|^2 g-r(v_0-v_1)-r D(D/r||g_1),
where the last term is zero at r=0. This is at most |c|^2/g.
The subsequence could realize any limit superior, so this
establishes the upper bound and (1).

Physical realization with nonzero response. Take E_0=E_1=C^2,
sigma=diag(q_0 tau_0,q_1 tau_1), positive retained weights, with
tau_0=I/2 and tau_1=diag(u,1-u), 0<u<1 and u!=1/2. Fix
0<t<=2/3 and put W_s=diag(D_0,0)+(s/t)J_B, where
D_0=diag(d,-d), 0<d<1, and J_B has retained cross block B=B*.
This is a Hermitian contraction for all small s. Choose nonzero real
diagonal B orthogonal to sqrt(tau_1) in trace pairing, for instance
B=diag(sqrt(1-u),-sqrt(u)). Then R_sigma*(W_s)=0, because its
sector means vanish and the cross ordinary return weight has trace
proportional to Tr B sqrt(tau_1). Consequently the actual K_s has
diagonal log tau_0+tD_0 and log tau_1 and cross sB.
Here v_0=log cosh(td)>0=v_1. The coefficient c is nonzero for
any d in (0,1) except possibly the value solving
exp(2td)=sqrt(u/(1-u)). Choosing a different d gives a physical
example attaining the positive quadratic response.

When the quadratic coefficient vanishes

Assume c=0. Define the nonnegative operator M on Hilbert–Schmidt
cross matrices by <Z,MZ>=Tr Z* g_0^(-1)Z-|Tr R*Z|^2.
Its nullspace is the complex line spanned by g_0 R. Let M^dagger
be its inverse on the Hilbert–Schmidt perpendicular complement
and zero on that line. Then
    V(s)=v_0+s^2/(2 log(1/s)) <C,M^dagger C>_HS
                     +o(s^2/log(1/s)).                            (5)
In particular the logarithmic scale is sharp unless C=0.

Proof. For the upper bound we use a rearrangement of the uniform
matrix expansions (2) and (3) at the scale h=sqrt(q), where q
is the actual lower weight of a maximizing source. If q=0 its
value is at most v_0. Otherwise let A be its upper block and
write its other blocks as sqrt(q) U and q B with Tr B=1. Write
p=1-q, z=Tr R* U, k=Tr U* A^(-1) U and
M_A[U]=k-|z|^2 >=0. The matrices U and B stay bounded by
positivity, and A->g_0 along all maximizing sources. Substituting
(2) and (3) with h in place of s into the UNPERTURBED objective
gives
    F_0(x)-v_0 = -p D(A/p||g_0)
                    -q log(1/q) M_A[U] + q B_0(A,B,U)+o(q).
Here B_0 is the sum of the bounded terms in (4) with m_s=1,
the cross field term deleted, and with
D_s=B-U* A^(-1)U, r_s=1-|z|^2.
It is continuous on the relevant compact parameter region,
including singular D_s and r_s=0, since A stays positive.
The remainder o(q) is uniform by the same matrix and
entropy error bounds. Along any sequence with A->g_0 and
M_A[U]->0, the limit has U=z g_0 R. The simplification of (4)
then gives
    lim B_0 = -|z|^2 g-(1-|z|^2)(v_0-v_1)
                -(1-|z|^2) D(D/(1-|z|^2)||g_1)
             <= -(v_0-v_1),
with the final term zero when its prefactor vanishes. Here
D is the limiting lower Schur complement, so Tr D=1-|z|^2.

Put d=v_0-v_1>0 and fix any 0<eta<1. By compactness there
is a positive threshold on M_A[U] below which B_0+o(1)<=-d/2
for all sufficiently small s on the maximizing states. Above
that threshold the term eta log(1/q) M_A[U] dominates the
uniform bounded terms and d/2. Thus for those states
    F_0(x)-v_0 <= -p D(A/p||g_0) -(d/2)q
                   -(1-eta) log(1/q) M_A[Z],
where Z=sqrt(q) U is now the actual cross block.

Decompose this block as
    Z=(Tr R*Z) A R/p + Z_perp,     Tr R*Z_perp=0.
The weighted trace pairing makes these terms orthogonal for
Tr Z* A^(-1)Z. Hence
    M_A[Z] = Tr Z_perp* A^(-1) Z_perp
                  + (1/p-1)|Tr R*Z|^2
             >= Tr Z_perp* A^(-1) Z_perp.
The cross objective at the null component is bounded in
absolute value by
    2s |Tr R*Z| |Tr C* (A/p-g_0)R|
        <= K s sqrt(q) ||A/p-g_0||_1.
This uses c=0 and |Tr R*Z|<=sqrt(pq). By Pinsker and
completion of the square the first entropy term
-p D(A/p||g_0) absorbs this bound at cost O(s^2 q),
which the term -(d/2)q absorbs for small s. As A->g_0,
the metric on Z_perp is (1+o(1)) times the fixed metric
Tr Z_perp* g_0^(-1)Z_perp = <Z_perp,M Z_perp>.
Also log(1/q)>=2 log(1/s)-O(1). It follows that
    V(s)-v_0 <= s^2 <C,M^dagger C>_HS/
                  [(1-eta-o(1)) 2 log(1/s)].
In this last completion of the square one may maximize over
all cross matrices modulo the null line. Every class has a
representative with Tr R*Z_perp=0, obtained by subtracting
a multiple of g_0 R. Both the quadratic form M and the
linear functional against C are invariant under the subtraction.
Let eta decrease to zero for the upper asymptotic.

For the lower bound use the unitary trial of the noncontainment
proof with Z_*=M^dagger C, B_*=g_0^(-1)Z_*, and rotation angle
s/(2 log(1/s)). When C!=0, M[Z_*]>0. The Taylor expansion there
uses only this positivity on the given trial, and remains
valid when M has a null line. It gives the matching coefficient.
For C=0 the objective never changes.
```

$\square$

## 1284. Provenance and scope

The fixed-field pressure and reducing support use §§1276–1280. The new rates use the exact leading coherence loss, retaining the true marginal in both upper and attaining lower arguments. Their constants concern fixed sectors and a fixed strictly positive diagonal pressure gap. The unrestricted faithful coefficient-six inequality and same-input environmental localization remain open. [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

petz/logarithmic-pressure.txt SHA-256 `56efcda7420ccd13907b916f79c47e41226add5e940f83844f038bdf826ad1f2`.

petz/contained-pressure.txt SHA-256 `d9f57f2e0d7e8964a81e4f610886f02dfa4b1c385192e89d13f071669762bbfe`.

pressure-asymptotic-audit/audit.txt SHA-256 `d8a294707f18ea2a83b2dfc9f608d96b6f0248028095d805e4d5a73e8ea3289f`.

contained-audit/audit.txt SHA-256 `9fdcbd2c3d6f9fd17ce03b07f056fd480ef9525f17d027f2cea42018fbaf600f`.

## 追加锚（本行以下为增补区）

## 1285. Irreducible symmetry in the ordinary Petz pressure

**theorem 1285.1 (exact symmetry pressure and all-axes separation).** Suppose a compact group preserves the joint reference and trial witness and acts irreducibly on the retained space with equivariant physical partial trace. The ordinary Petz pressure equals the joint Gibbs pressure with the centered witness and is at most $t^2/2$. An actual faithful two-qubit source with a Bell residual sign has this pressure bound at its canonical tilt, while both sufficient sector tests of §1280 fail in every retained basis.

Proof. Twirling maximizers fixes their actual marginal. The explicit Bell computation keeps the ordinary return and the residual-sign tilt.

```text
Irreducible retained symmetry and a physical limitation of sector tests

In Theory XXIV §§1276 and 1280 use the supported partial trace,
ordinary reference recovery and tilted witness notation. Suppose a
compact group acts on the joint reference support S by unitaries U_g
and on the retained space by an irreducible unitary representation
V_g, with T(U_g x U_g*)=V_g T(x) V_g*. Suppose sigma and a Hermitian
contraction W are invariant under U_g. Then Q=I/d and
R_sigma*(W)=Tr(sigma W) I. Put H=W-Tr(sigma W)I. The full physical
zero-penalty pressure has the exact value
    max_x {t Tr xH - D(x||sigma)+D(Tx||Q)}
             = log Tr exp(log sigma+tH) <= t^2/2
for every real t. This uses the original ordinary benchmark.

Proof. Schur's lemma applied to T(sigma) gives Q=I/d.
The supported Petz formula and equivariance of T* give
R_sigma(V_g A V_g*)=U_g R_sigma(A) U_g*. Thus its adjoint
maps the invariant W to a retained scalar, and pairing with Q
shows that the scalar is Tr sigma W. The source objective is
concave by the relative-entropy Jensen gap and data processing.
It is also invariant, so twirling a maximizing source cannot
decrease its value. The twirled source has marginal Q. The
unconstrained Gibbs source for tH and sigma is invariant under
U_g and therefore also has this marginal, so it attains the
usual Gibbs variational value. Golden–Thompson bounds that
partition above by Tr sigma exp(tH). The spectral law of H
under sigma is centered and has range length at most 2.
Its exponentially tilted variance is at most 1, and integrating
this twice proves the stated upper bound. The same argument
with -(epsilon)D(x||sigma) gives the exact positive-penalty
pressure a log Tr exp(log sigma+tH/a), a=1+epsilon.

The two tests of §1280 can fail simultaneously in EVERY retained
basis even for actual residual-sign inputs with a faithful
maximizer and the preceding exact upper bound. Take two qubits
and sigma=I/4. Let B be the projection onto the maximally
entangled unit vector (|00>+|11>)/sqrt(2), W=2B-I, and
H=2B-I/2. For 0<k<=1/4 take rho=I/4+kH. It is faithful, has
P=Q=I/2, and R_sigma(P)=sigma. Its genuine residual sign is W,
since H has eigenvalues 3/2 and -1/2 of multiplicities one and
three. The actual error is e=3k, so the standard tilt e/3=k.
Under all U tensor conjugate(U) this reference and witness are
invariant and the retained action is irreducible. Hence the exact
pressure at the actual tilt is
    V(k)=log[(e^(3k/2)+3e^(-k/2))/4] <= k^2/2.

In each retained orthonormal basis use the conjugate environment
basis. The same Bell form shows that K=-log(2)I+kH has sector
Gibbs values v_0=v_1=log cosh(k/2). Its cross block has norm k,
and the two normalized sector Gibbs laws have fidelity
f=sech(k/2). These quantities hold in every retained basis,
including all complex axes. At equal v_i the crude upper bound
of §1280 equals v_0+k, so it exceeds 3k^2/2 for k<=1/4.
The corresponding fidelity upper bound equals
v_0+log cosh(k)+sech(k/2)tanh(k). It also exceeds 3k^2/2 on
0<k<=1/4. For example cosh(k/2)<4/3 so sech(k/2)>3/4, and
tanh(k) >= k-k^3/3 >= (47/48)k. The elementary tanh bound
follows from tanh(k)<=k and the differential identity
(tanh k)'=1-tanh^2(k). Thus the fidelity term alone is larger
than (47/64)k>3k^2/2. Both margins therefore fail even when
one is allowed to optimize over all retained axes.

This is a strict physical separation between the sector
certificates and actual pressure control. It does not give
a counterexample to coefficient six. It exhibits a regime
where the fixed-point or symmetry information complements
the cross-sector tests.
```

$\square$

## 1286. Provenance and scope

The actual supported Gibbs pressure is defined in §§1276–1278. The comparison here tests both sufficient conditions of §1280 on the same physical source. The irreducible symmetry fixes the retained marginal for the pressure and reduces it to the ordinary Gibbs variational principle. The general faithful coefficient-six inequality and same-input environmental localization remain open. [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

Author proof SHA-256 `8c632eb329ed61b9c27a01ea1e11eeef9f41aff0f490167c684dbe1a2e5267bb`.

Independent audit SHA-256 `a2e1b9f05fec370b52604a1c2c7309389ef777507443cd338f8ff21f8a2254ea`.

## 追加锚（本行以下为增补区）

## 1287. Orthogonal environmental supports and a closing Petz gap

**theorem 1287.1 (orthogonal-sector pressure crossover).** For the actual supported partial trace with orthogonal environmental sectors, the logarithmic-mean variational formula gives the ordinary Petz pressure with an $O(s^4)$ error uniform in gap, rank and spectra. In the closing-gap regime it determines the unique limiting actual sector mass. With concurrent spectral collapse it gives the sharp logarithmically rescaled coefficient, realized with fixed retained reference.

Proof.

```text
A uniform pressure formula for joint gap and spectrum variation

Use the ordinary Petz pressure and its physical supported partial
trace from Theory XXIV §§1276–1285 at
64a3bf182934ba0ba41462e7a3361569f859be33. Here we work on a joint
support S=(|0> tensor E_0) direct sum (|1> tensor E_1), with E_0 and
E_1 orthogonal environmental subspaces. The actual partial trace T
sends every source to the diagonal of its sector probabilities.

Write the two diagonal fields as v_0+log g_0 and v_1+log g_1
with faithful trace-one sector Gibbs matrices, and let the actual
off-diagonal field be s C with s>0. Set d=v_0-v_1>=0, and let V(s)
be the maximum of Tr xK(s)+S(x)-S(Tx) over all supported source
densities. All data may vary with s unless a hypothesis below fixes
them. Let L(a,b) denote the logarithmic mean, with its coincident
value a and value zero when one argument is zero and the other
positive. For positive arguments it equals int_0^1 a^(1-u)b^u du.
The exact candidate scalar response is
    kappa_d(q)=sum_(i,j) |C_ij|^2 L((1-q)a_i, q exp(-d)b_j),
    r=(1-exp(-d))/s^2,                                           (1)
where a_i,b_j are the eigenvalues of g_0,g_1 and C_ij are the cross
entries in those eigenbases. The formula is independent of the
resolving basis on repeated eigenvalues.

Uniform formula. If ||C||<=M and s is sufficiently small in terms
of M alone, then
    V(s)-v_0=s^2 max_(0<=q<=1)[kappa_d(q)-r q]+O_M(s^4).          (2)
There is no dependence in this error bound on d>=0, joint or sector
dimension, or eigenvalue floors. The maximum in (2) includes both
endpoints with their continuous limits. It yields a physical
approximately attaining source, described below.

Critical gap. In fixed finite dimensions suppose g_i(s) converge to
faithful g_i^*, C(s) converges to C^*!=0, and d/s^2 tends to a
finite c>=0. With kappa_* obtained from (1) at the limiting data
and d=0, one has
    lim (V(s)-v_0)/s^2 = max_(0<=q<=1)[kappa_*(q)-c q].           (3)
The limiting maximizer q_c is unique and interior and obeys
kappa_*'(q_c)=c. The actual lower-sector probabilities of all
maximizing physical source states converge to q_c.

Larger gap and concurrent spectral collapse. Suppose r tends to
infinity, dimensions are fixed, and in a choice of eigenbases along
s the following limits exist:
    a_i(s) -> a_i^*>0,   |C_ij(s)|^2 -> w_ij,
    log(1/b_j(s))/log r -> lambda_j in [0,+infinity],
    d/log r -> ell in [0,+infinity].
Then
    lim [log r/s^2] [V(s)-v_0]
          = sum_(i,j) w_ij a_i^*/(1+ell+lambda_j),               (4)
where an infinite denominator contributes zero. The terms describe a
resolved limit along the stated spectral data, even when g_1 becomes
singular or its smallest eigenvalue is superexponentially small.
In particular, if g_i,C are fixed and 0<=d<=D with d/s^2->infinity,
the sharp coefficient in (4) is Tr g_0 C C*. For fixed d>0 this
recovers the orthogonal case of §1282 since log r=2 log(1/s)+O(1).
If d tends to zero with d/s^2->infinity, the logarithm is instead
asymptotic to log(d/s^2). The estimates treat the other ratio regimes
through (2) without changing the supported source space.

Proof of the uniform formula. For every x the actual output is
diagonal. Its negative entropy is the supremum of Tr(Tx) log P_q
over diagonal states P_q=diag(1-q,q). This is the scalar Gibbs
identity D(Tx||P_q)>=0 with equality at P_q=Tx. Take the two
suprema in either order and use the Gibbs variational principle
for x on the actual support. Thus
    V(s)-v_0 = log sup_q Z_s(q),
    Z_s(q)=Tr exp(D_q+sJ),                                      (5)
where
    D_q=diag(log(1-q)+log g_0, log q+log g_1-d),
    J=[0,C;C*,0].
For q interior, the source attaining the inner variational problem
is x_q=exp(D_q+sJ)/Z_s(q). Its physical pressure is at least
v_0+log Z_s(q) because the difference is D(Tx_q||P_q).
At an optimizing interior q this difference is zero, and the
actual lower-sector weight of x_q equals q. Conversely every
physical maximizer, with q its actual weight, attains both
suprema and has the Gibbs form if 0<q<1. At an endpoint (5) is
understood by restricting the source to the occupied sector. It
gives Z_s(0)=1 and Z_s(1)=exp(-d), with the same values obtained
as q approaches the endpoint. For example, in the Gibbs
variational principle the diverging negative log q term forces
the weight on that sector to zero by compactness, while the
occupied-sector source supplies the lower bound.

For q interior the trace exponential has its ordered Duhamel
expansion in s. In the term of order n the simplex of segment
lengths summing to one has volume 1/n!. The trace of a typical
integrand e^(u_0 D_q)J e^(u_1 D_q)...J e^(u_n D_q) has absolute
value at most ||C||^n Tr exp D_q by Schatten Holder, taking
exponent 1/u_i for each exponential factor and infinity for J.
Here Tr exp D_q=(1-q)+q exp(-d)<=1. Parity of block diagonal
and block off-diagonal factors makes every odd trace vanish.
For n=2 cyclicity combines the first and last lengths, leaving
the weight 1-u on the intermediate length u. The integrand
Tr[e^((1-u)D_q)J e^(u D_q)J] is unchanged by u -> 1-u,
so the weight becomes 1/2. Evaluating in the two eigenbases
gives exactly kappa_d(q), because both orientations contribute
the same logarithmic mean. The sum of orders four and higher
is O_M(s^4), uniformly in d, spectra, dimensions and q. Thus
    Z_s(q)=1+s^2[kappa_d(q)-r q]+O_M(s^4).
At q=0,1 this formula is exact. Also
0<=kappa_d(q)<=M^2/2, using L(a,b)<=(a+b)/2 and the squared
row and column sums of C. Taking suprema preserves the uniform
error. The supremum of the scalar bracket is nonnegative,
and the true maximizing value of Z_s is between 1 and
1+O_M(s^2). The logarithm gives (2). A maximizing scalar q
for (2) exists by continuity. Its physical x_q, or the
occupied-sector endpoint source, is within O_M(s^4) of V(s)
by (5) and the same expansion.

Proof of the critical gap and actual limiting mass. If d/s^2
tends to c finite, r also tends to c. In fixed dimensions the
coefficient in (1) converges uniformly for q in [0,1] to its
limit with d=0. This follows from continuity of the logarithmic
mean including endpoints. One can prove uniformity by selecting
convergent eigenframes in every subsequence. The coefficient is
basis-independent on repeated eigenvalues. The limiting function
kappa_*(q) is strictly concave on (0,1), because the positive
integrands proportional to (1-q)^(1-u)q^u are strictly concave
for every 0<u<1 and at least one cross entry is nonzero.
It is differentiable there. Both endpoints have inward infinite
one-sided derivative, as is seen from a single positive summand
of order 1/log(1/q) or 1/log(1/(1-q)) at the respective endpoint.
Thus q_c is the unique interior maximizer. Uniform convergence
of the rescaled optimizing functions gives (3) and forces any
optimizing q from (5) to tend to q_c. An actual maximizing
source's weight gives such a q by the two-suprema argument.

Proof with a large gap ratio and spectral collapse. The error
O(s^4) in (2) is negligible after multiplication by log r/s^2
because r<=1/s^2. Any maximizer of the scalar bracket in (2)
has q<=M^2/(2r) by comparison with q=0. For q>0 in this range
the first argument (1-q)a_i of every logarithmic mean stays
bounded below, and the second argument q exp(-d)b_j tends
uniformly to zero. The denominator of the logarithmic mean
is at least
    log r+d+log(1/b_j)-O(1),
while its numerator is at most a_i. For the upper limit in
(4) drop the nonnegative charge r q, multiply by log r,
and use the indicated spectral limits. The q=0 endpoint
already has zero bracket. For the matching lower limit choose
    q=1/[r(log r)^2].
The denominator divided by log r then tends to
1+ell+lambda_j and the numerator tends to a_i^*. Thus the
same sum is attained in the logarithmically rescaled kappa_d,
while (log r) r q tends to zero. This proves (4), also when
its coefficient is zero. The lower bound is attained to this
order by the concrete Gibbs source at the displayed q by (5).

Physical Petz realization with simultaneous collapse. Fix
positive reference weights Q=diag(q_0,q_1), a fixed tilt
0<t<=2/3, and orthogonal environmental sectors. In E_0 of
dimension two let tau_0=I/2 and choose an environmental
observable D_0=diag(A,-A), 0<A<1. In E_1 of dimension three
let tau_1=diag((1-u)/2,(1-u)/2,u), with u>0 tending to zero.
Set the actual reference sigma=q_0 tau_0 direct sum q_1 tau_1.
Use a Hermitian witness with diagonal sector blocks
D_0 and D_1=diag(B,-B,0), and off-diagonal blocks (s/t)C,(s/t)C*.
Both sector means vanish, and T kills the cross blocks, so the
actual ordinary Petz adjoint sends this witness to zero. The
literal tilted generator then has diagonal log tau_i+tD_i,
off-diagonal sC, and block Gibbs pressures
    v_0=log cosh(tA),
    v_1=log[(1-u)cosh(tB)+u].
For any prescribed small nonnegative d(s) and u(s) tending to
zero, choose B(s) near A by this exact v_1=v_0-d(s) equation.
These witnesses are contractions for small s because A<1
and B(s) tends to A. They use the same actual retained Q
and physical supported partial trace throughout. The limiting g_1
has a zero eigenvalue even though every reference is faithful
on the joint support.

Let d(s)=s, so r is asymptotic to 1/s, and let C couple
one eigenvector of g_0 to only the rare third coordinate of E_1.
For any fixed lambda>0 set u(s)=r^(-lambda). The rare eigenvalue
of the actual g_1 is u(s)exp(-v_1), so its log scale in (4) is
exactly lambda. The coalescing-gap prefactor is reduced by
1/(1+lambda) relative to keeping a fixed positive rare eigenvalue.
Taking lambda=2 gives a strict factor-three change at fixed
sector dimensions and faithful actual reference on S. One
can realize lambda=0 with u(s)=1/log r and lambda=infinity
with u(s)=exp[-(log r)^2]. The latter makes the rescaled limit
in (4) zero despite the nonzero fixed coupling C. All these
are actual ordinary-Petz pressures over full supported states.

The general coefficient-six inequality and the corresponding
varying-gap limit for arbitrary overlapping environmental
subspaces remain open.
```

$\square$

## 1288. Relative Petz pressure with rare environmental eigenvalues

**theorem 1288.1 (relative rare-spectrum pressure law).** With a fixed spectral floor on the winning Gibbs sector only and $r=(1-e^{-d})/s^2\to\infty$, the pressure excess is asymptotic to $s^2 A(q_*)$, where $rq_*=A(q_*)$ is the small fixed point of the weighted resolvent response below. The error is relative even when the coupling vanishes or the losing-sector dimension grows. A physical Gibbs source attains the law. An ordinary Petz family at a fixed retained reference has a fifth-order excess.

Proof.

```text
Relative pressure asymptotics down to arbitrarily small rare eigenvalues

Keep the actual orthogonal environment split, exact pressure formula
and notation of petz/proof.txt. Let s tend to zero, let d>=0 vary
arbitrarily with r=(1-exp(-d))/s^2 -> infinity, and suppose
the eigenvalues of the first sector Gibbs state satisfy
g_0>=a_* I on E_0, with a_* >0 fixed. The other Gibbs state
may have arbitrarily small positive eigenvalues and its dimension
may vary. Assume ||C||<=M for fixed M>0 and C!=0 at each s.
No lower bound on any nonzero part of C is required.

In an eigenbasis of g_1 let b_j be its eigenvalues and set
    w_j = <e_j,C* g_0 C e_j>,
    nu_j(q)=log(1/q)+d+log(1/b_j),        0<q<1,
    A(q)=sum_j w_j/nu_j(q).
There is a unique small positive q_* solving
    r q_*=A(q_*).                                                (6)
More precisely, for every fixed L_0>M^2+1, it is the unique
solution in (0,L_0/r] for all sufficiently large r. Then
    V(s)-v_0 = (1+o(1)) s^2 A(q_*).                               (7)
The relative error is uniform as a function of a_*,M,s,r.
A physical Gibbs trial at q=q_*/sqrt(log r) attains (7).
When C=0 the pressure is v_0 exactly.

This evaluates the pressure even on arrays on which its response
is smaller than any prescribed power of s. No assumed spectral
ratio limits or eigenvalue floors for the losing sector occur.

Proof. For the scalar Gibbs partition Z_s(q) of (5), its uniform
Duhamel bound in petz/proof.txt gives
    |Z_s(q)-((1-q)+q exp(-d))| <= M^2 s^2
for small s depending only on M. For example its quadratic term
is at most M^2 s^2/2 and its sum of higher terms is smaller
than M^2 s^2/2. Thus every optimizing q, since Z_s(0)=1,
satisfies q<=M^2/r. We compare traces uniformly on 0<q<=L_0/r,
and write p=1-q. The diagonal blocks of D_q are
    U=log p+log g_0,    B=-diag(nu_j(q)).
For sufficiently large r the eigenvalues of U are in [-K,0]
for a fixed K depending only on a_*, while those of B are
less than -K. Also the largest eigenvalue of D_q+sJ is at
most sM<1. Put
    X_+(q)=C diag((nu_j(q)-K)^(-1)) C*,
    X_-(q)=C diag((nu_j(q)+1)^(-1)) C*.
These are positive. Uniformly on this range,
    Tr g_0 X_+(q)=(1+O(1/log r)) A(q),
    Tr g_0 X_-(q)=(1+O(1/log r)) A(q),
    Tr X_+(q) <= a_*^(-1) Tr g_0 X_+(q),
    ||X_+(q)|| <= M^2/[log(r/L_0)-K].                         (8)
All assertions follow termwise or by the indicated operator order.
They are relative estimates even when A(q) is extremely small.

Let m=dim E_0. In decreasing order the top m eigenvalues of
D_q+sJ lie between those of U+s^2 X_- and U+s^2 X_+.
The compression min-max principle first puts these m eigenvalues
at or above lambda_min(U). For a threshold lambda in
[lambda_min(U),1], the inertia count of D_q+sJ-lambda I
above zero is exactly that of
    U-lambda I+s^2 C(lambda I-B)^(-1) C*,
because B-lambda I is strictly negative. The correction is
between s^2 X_- and s^2 X_+. Counting eigenvalues above
thresholds in this interval proves the two comparisons,
including coincident eigenvalues by limits. The comparison
matrices have top eigenvalues at most 1 for small s, by (8).
Their bottom eigenvalues are at least lambda_min(U), so
no thresholds outside the interval are needed. The remaining
eigenvalues of D_q+sJ are respectively no higher than those
of B by compression min-max.

Write mu_l for these latter eigenvalues and beta_l for the
eigenvalues of B. The sum of beta_l-mu_l is nonnegative.
Since D_q+sJ has the same total trace as U direct sum B, it
equals the sum of the top eigenvalue shifts from U. Consequently
    0 <= sum_l [exp(beta_l)-exp(mu_l)]
              <= q s^2 Tr X_+(q),
using exp(beta_l)<=q, the scalar mean-value bound and the
upper comparison of the top m eigenvalues. This controls loss
of the entire lower partition even if some beta_l are very negative.

For the top partition the upper matrix trace bound, followed by
Golden–Thompson, gives
    Tr exp(U+s^2 X_+) <= p Tr g_0 exp(s^2 X_+)
                       <= p + (1+o(1)) p s^2 Tr g_0 X_+.
Indeed exp Y - I <= (1+O(||Y||))Y for Y>=0 and small ||Y||.
A lower trace bound is
    Tr exp(U+s^2 X_-) >= p + p s^2 Tr g_0 X_-.
This is the tangent inequality for the convex trace exponential
along the displayed Hermitian line, whose directional derivative
at zero is the stated trace by Duhamel differentiation.
Combining the two comparisons and the lower-spectrum loss,
and using (8), gives
    Z_s(q) = 1 - (1-exp(-d)) q +(1+o(1)) s^2 A(q)                 (9)
uniformly with a relative error on the last term. In particular
q itself, even if much larger than the last term, has not been
approximated in its leading charge.

For 0<q<=L_0/r, differentiation gives
    q A'(q)/A(q)
       = [sum_j w_j/nu_j(q)^2]/[sum_j w_j/nu_j(q)]
       <= 1/log(r/L_0).
Thus r q/A(q) increases with logarithmic derivative at least
1-1/log(r/L_0)>1/2. At fixed s the ratio tends to zero as q
tends to zero, because C!=0 and A(q) is asymptotic to
(sum_j w_j)/log(1/q). At the upper endpoint L_0/r, the ratio
exceeds one for large r by A(q)<=M^2/log(r/L_0). This proves
the asserted existence and uniqueness. Equation (9) at an
optimizing positive q with Z_s(q)>=1 gives r q/A(q)<=1+o(1).
By the logarithmic derivative inequality, such a q is at most
(1+o(1)) q_*. The elasticity bound on A then shows
A(q)<=(1+o(1))A(q_*). Dropping the charge proves the upper
bound in (7) after log(1+y)<=y. If an endpoint optimizes,
the same upper bound holds immediately.

For the lower bound take q=q_*/sqrt(log r). Its nu_j increase
from nu_j(q_*) by (1/2)log log r, which is o(log(r/L_0)),
so A(q)=(1+o(1))A(q_*). Its charge r q equals
A(q_*)/sqrt(log r). Equation (9) and log(1+y)=y+O(y^2)
now match the upper bound, since the increment tends to zero.
The actual Gibbs trial in (5) gives at least this value
without assigning its marginal by hand. This proves (7).

A physical rare-direction regime below fourth order. Use the
explicit actual Petz family from petz/proof.txt with d(s)=s
and let C couple only to the third environmental eigenvector
of E_1. Choose its reference weight u(s)=exp(-s^(-3)).
The Gibbs eigenvalue b_j is u(s) exp(-v_1), and the corresponding
w_j approaches a strictly positive constant w; all other w_j
are zero. Let N=log r+d+log(1/b_j). Equation (6) says
    D = N + log(D/w_j),        D=nu_j(q_*).
As N tends to infinity this unique large solution satisfies
D/N->1, since (D-log D)/D->1 and w_j has a positive limit.
Thus (7) becomes
    V(s)-v_0 ~ s^2 w/N ~ w s^5.
The same proof allows other prescribed divergent logs for this
one rare weight. It retains the original supported channel,
fixed nonzero coupling direction, jointly collapsing gap and
reference spectrum, and its ordinary return. The error in (7)
has no fixed power lower cutoff on the response.

Scope. This treats orthogonal environmental supports and a
uniform floor only on the winning Gibbs sector. The arbitrary
overlapping-support crossover and the global ordinary
coefficient-six inequality remain open.
```

$\square$

## 1289. Provenance and scope

The variational pressure uses the supported field of §§1276–1278. The two estimates above fix the physical marginal convention and include the joint gap and rare-spectrum examples. The general faithful coefficient-six inequality, same-input environmental localization, and the relative pressure law on arbitrary overlapping supports remain open. [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

proof.txt SHA-256 `c971022054e26c55da1b02c5ee9315f667e0d59795fabb0c2f2f593019b233dd`.

relative-pressure.txt SHA-256 `540e33b0bc9daade2f4848ec7a921c01f41ec2f8abf7bce2ac941257f63fcb8d`.

review.sse SHA-256 `fe6d5cb7c87c8b017918dab30d3f1787783b89cacbc27e67c2d822bdd9ed157b`.

## 追加锚（本行以下为增补区）

## 1290. Overlapping sectors with a common conditional Gibbs law

**theorem 1290.1 (coherent and centered pressure laws).** Equal environmental Gibbs laws admit an explicit coherent pressure bound and the sharp centered critical coefficient. A physical product trial attains the coherent law with a retained marginal that fails to commute with its fixed reference.

Proof.

```text
Pressure crossover when both sectors share their conditional Gibbs law

In the physical retained-qubit setting of Theory XXIV §§1276–1286,
use the common support S=C^2 tensor E, with both sectors having the
same faithful Gibbs density g on E. Their values differ by d>=0.
After subtracting the first sector value v_0, the actual pressure
with cross block sC is
    W(s,d)=max_x [Tr x(sJ-dE_1)-D(x||Tx tensor g)],
    J=[0,C;C*,0],       E_1=|1><1| tensor I_E.                  (1)
T denotes the actual partial trace and P=Tx may have coherence.
The identity follows from S(x)-S(Tx)+Tr[x(I tensor log g)]
being minus the displayed relative entropy. Write
    gamma=Tr(g C),  M=||C||,
    lambda(s,d)=(sqrt(d^2+4s^2 |gamma|^2)-d)/2.

Exact bounds and coherent crossover. For every d>=0 and s>=0,
    lambda(s,d) <= W(s,d) <= lambda(s,d)+s^2 M^2/2.             (2)
These bounds are uniform over the spectra, ranks and dimension
within the stated support. If gamma is bounded away from zero,
M is bounded, and d tends to zero as s tends to zero, then
W(s,d)~lambda(s,d), uniformly across all gap ratios d/s.
For d/s->c<infinity the leading coefficient in W/s is
(sqrt(c^2+4|gamma_*|^2)-c)/2 whenever gamma->gamma_*. For
d/s->infinity the leading law is s^2 |gamma|^2/d. The attained
source for the lower bound in (2) has actual coherent retained
state in the top eigenspace of [0,s gamma;s conjugate(gamma),-d]
and environmental density g.

Proof. For each x let P=Tx. Split its linear objective into the
expectation against P tensor g and the remaining cross term
s Tr J(x-P tensor g), since E_1 has the same expectation.
The first part is at most lambda(s,d) by the two-by-two
Rayleigh principle. The support inclusion of x in that of
P tensor g follows from positivity and its actual marginal.
Pinsker and the bound on ||J|| give
   s Tr J(x-P tensor g)-D(x||P tensor g)
      <= s M u-u^2/2 <= s^2 M^2/2,
where u=||x-P tensor g||_1. For the lower bound choose the
product source at the maximizing actual retained state of the
two-by-two matrix. Finally lambda=2s^2 |gamma|^2/
(sqrt(d^2+4s^2|gamma|^2)+d), so the error s^2 is relatively
small under the displayed assumptions.

Vanishing coherent pairing. Suppose gamma=0 exactly, M bounded,
and d/s^2 tends to c>=0 finite. For fixed finite sector
dimensions, g->g_* and C->C_* with C_*!=0 and g_*>0, put
    kappa_*(q)=sum_(i,j) |(C_*)_ij|^2
                  L((1-q)a_i,q a_j)
in the eigenbasis of g_*; L is the logarithmic mean of
petz/proof.txt. Then
    lim W(s,d)/s^2 = max_(0<=q<=1) [kappa_*(q)-c q].             (3)
This matches the orthogonal-sector critical variational expression
on the same Gibbs data, even though physical retained coherence
is available. A family of supported true Gibbs sources attains it.

Proof. For any retained density Q_a one has the exact identity
    D(x||Q_a tensor g)=D(x||Tx tensor g)+D(Tx||Q_a)
when the terms on the left are finite. Hence the supremum
over Q_a of minus the left side recovers minus the actual first
term. Swap this supremum with the one over the source and
apply the Gibbs variational formula on the chosen support:
    W(s,d)=log sup_(Q_a) Tr exp[log(Q_a tensor g)+sJ-dE_1].
For a singular Q_a the expression means compression of the
finite field to its supported joint subspace. Equivalently
it is the finite-matrix faithful limit. The entropy support
identity also proves that any maximizing auxiliary has the
true retained marginal at an associated optimizing source.

Uniformly in faithful Q_a and g, the Duhamel trace expansion
of petz/proof.txt works with ||sJ-dE_1||<=sM+d. The normalized
base partition is one. The linear terms are zero for J
because gamma=0, and -d(Q_a)_11 for E_1. All quadratic terms
involving E_1 have magnitude O(s d+d^2). Thus the objective is
    -d(Q_a)_11 +s^2 B(Q_a) + O_M(s^3+s d+d^2),
where
    B(Q_a)=(1/2) int_0^1 Tr[(Q_a tensor g)^(1-u) J
                                   (Q_a tensor g)^u J] du.
The formula passes to singular Q_a by regularization. The
compressed Gibbs limit follows as in (5), and the integral
is continuous by dominated convergence for interior u and
bounded Schatten trace pairing. Taking the logarithm only
adds O(s^4) when d=O(s^2).

The function B is concave in Q_a, by Lieb's trace concavity
theorem (joint concavity of Tr K* A^u K B^(1-u) for 0<u<1)
applied with both arguments Q_a tensor g and K=J.
It is invariant under conjugation of Q_a by diag(1,-1),
because the lifted conjugation sends J to -J. Averaging
these two Q_a gives its diagonal part without changing
(Q_a)_11 and without decreasing B. Therefore diagonal
auxiliaries suffice for the leading variational coefficient.
For Q_a=diag(1-q,q), the eigenbasis calculation in (1) of
petz/proof.txt gives B(Q_a)=kappa_*(q) at the limiting data.
Continuity and compactness on the two dimensional retained
densities give (3). In fact the uniform estimate before
taking the parameter limit uses the current g,C and has
no spectral floor. A Gibbs source on the actual joint space
at a diagonal optimizing auxiliary for this quadratic expression
has original objective at least its Gibbs variational value,
which proves attainment of the coefficient. At the fixed finite
faithful limit the maximizing diagonal auxiliary is interior,
by the strict concavity and endpoint logarithmic mean argument
of petz/proof.txt.

Actual noncommuting retained example for the coherent law.
Take the same two-dimensional environment in both sectors.
Fix Q=diag(q_0,q_1) with 0<q_i<1 and q_0!=q_1 and fix
0<t<=2/3. Let g=diag(a,1-a), tau_0=diag(b,1-b), with
0<a,b<1, b!=a and b sufficiently close to a. Choose
tau_1(s)=diag(b_1(s),1-b_1(s)), with b_1(s) between a
and b, so that D(tau_0||g)-D(tau_1(s)||g)=d(s) for any
prescribed sufficiently small d(s)>=0. This is possible by
strict monotonicity along the Bernoulli parameter between a
and b. The actual reference is sigma=diag(q_0 tau_0,q_1 tau_1).
Set the diagonal sector witness blocks to
    D_i = [log g-log tau_i+D(tau_i||g)I]/t.
Their conditional means vanish and their norms are less than
one by choosing b close to a. Set the cross witness block
to (s/t) C_s with
    C_s=diag(sqrt((1-b)(1-b_1)), -sqrt(b b_1)).
Its true ordinary recovered adjoint block vanishes because
Tr sqrt(tau_1) C_s sqrt(tau_0)=0 after cancellation of the
retained scalar weights. The same adjoint is zero in both
diagonal blocks by their means. The actual centered witness
can therefore be this full Hermitian contraction for small s.
Its K field has exactly diagonal log g+D(tau_i||g)I and
cross s C_s, so it realizes the gap and Gibbs support used
above. Also gamma(s)=Tr g C_s -> a-b!=0.
The attaining product trial in (2) has a nonzero off-diagonal
retained entry at every positive s and finite d, so its actual
P fails to commute with the fixed true Q. The ordinary map
and benchmark are those of this sigma. This proves the
quadratic-to-linear crossover in a real noncommuting input
sector of the original pressure, without allowing an
independently assigned auxiliary marginal to be used as P.

Scope. The formulas concern equal conditional Gibbs laws.
The pressure of general unequal overlapping Gibbs laws
at a closing gap and the universal coefficient-six bound
remain open.
```

$\square$

## 1291. Distinct faithful conditional Gibbs laws at a closing gap

**theorem 1291.1 (closing-gap pressure with actual marginal coherence).** For distinct faithful limits on the same environmental support and a gap of order $s^2$, the exact leading pressure is a scalar maximum with an additional BKM coherence term. Relative entropy fixes its two boundary coefficients, with actual attaining states.

Proof.

```text
Closing-gap ordinary Petz pressure with distinct overlapping Gibbs laws

Keep the actual full support C^2 tensor E, with finite-dimensional E,
and the actual physical partial trace T onto C^2. Subtract the first
sector value. The Hermitian field has diagonal blocks log g_0 and
log g_1-d, and off-diagonal block sC. Thus the pressure is
    W_s=max_x {Tr xK_s+S(x)-S(Tx)}.
Here g_i may vary with s and converge to distinct faithful densities
G_i on E, C converges to C_*, and d/s^2->c in [0,infinity).
All coefficients below use G_0,G_1,C_*. If 0<q<1, p=1-q, put
    L_0=L(p,q),    ell_ij=L(p a_i,q b_j),
    I_ij=<u_i,v_j>,   C_ij=<u_i,C_* v_j>,
where u_i and v_j resolve G_0 and G_1 with eigenvalues a_i and b_j.
L is the logarithmic mean. Define
    A(q)=sum_ij ell_ij |C_ij|^2,
    K(q)=sum_ij ell_ij |I_ij|^2,
    B(q)=sum_ij ell_ij conjugate(I_ij) C_ij,
    H(q)=A(q)+|B(q)|^2/(L_0-K(q)).                              (1)
K(q)<L_0. The coefficient extends continuously to
    H(0)=|Tr G_0 C_*|^2/D(G_0||G_1),
    H(1)=|Tr G_1 C_*|^2/D(G_1||G_0).                          (2)
Then
    lim W_s/s^2 = max_{0<=q<=1} [H(q)-c q].                    (3)
Both the interior and the endpoints have attaining physical sources.
The second term in (1) comes from optimizing the actual retained
coherence. The two relative entropies in (2) determine the physical
endpoint response, including when the mixed-state thermal coefficient
A(q) vanishes at the endpoint.

Loss identity and equality. For a source with true sector probabilities
p,q, write P=Tx and P_0=diag(p,q). Define Y_q=diag(p g_0,q g_1).
For interior q the pressure functional is exactly
    -d q + sTr xJ - L_q(x),
    L_q(x)=D(x||Y_q)-D(Tx||P_0),   J=[0,C;C*,0].                (4)
This follows by cancelling the common trace against log P_0. The
data-processing inequality gives L_q>=0. The exact Petz equality
criterion forces x=R_(Y_q,T)(P) at a zero of L_q. Its diagonal blocks
are p g_0 and q g_1, and its off-diagonal block is
P_01 sqrt(g_0)sqrt(g_1). Its actual partial trace therefore has
off-diagonal entry P_01 Tr sqrt(g_0)sqrt(g_1). The trace is strictly
less than one by strict Hilbert-Schmidt Cauchy–Schwarz for distinct
trace-one g_i. Thus the unique zero is Y_q. For small s the
varying g_i are distinct because their limits are distinct.

Hessian at fixed sector weight. Fix a compact interior interval of
q. Write x=Y_q+delta; the Hermitian diagonal blocks of delta have
zero trace. If Z denotes the cross block, then the only possible
nonzero entries of Tdelta are Tr Z and its conjugate. For positive
Y, relative entropy has expansion
    D(Y+delta||Y)= (1/2) Tr delta (D log)_Y(delta)+O(||delta||^3).
The derivative has divided differences of log, that is, entrywise
1/L(eigenvalue_i,eigenvalue_j) in the eigenbasis. This follows
by differentiating Tr X log X, whose first variation is
Tr delta (log X+I), then using the inverse resolvent integral
for the derivative of log. The uniform remainder on a compact
positive spectral region follows by differentiating the same
resolvent integral once more. In the two block eigenbases the
cross contribution to the quadratic loss in (4) is consequently
    sum_ij |Z_ij|^2/ell_ij - |sum_ij conjugate(I_ij) Z_ij|^2/L_0.    (5)
In this computation use current spectral data; they converge to
those in (1) at the level of continuous spectral divided differences.
The diagonal part is a positive definite block BKM form. It has no
linear pairing with J and is uncoupled from (5).

For u in (0,1), trace Holder gives
    Tr g_0^(1-u) g_1^u < 1.
For instance, in the eigenbases this trace is the weighted sum of
a_i^(1-u)b_j^u against |I_ij|^2. Scalar Young's inequality bounds
it by the weighted sum of (1-u)a_i+u b_j, which is one. Equality
would force a_i=b_j for every nonzero I_ij, making both densities
equal. Integrating with weight p^(1-u)q^u gives K<L_0. Cauchy–
Schwarz in the ell weights now bounds the subtracted part of (5)
by K/L_0 times its first part. The quadratic loss is uniformly
positive definite on the compact interior interval, for all small s.

Compact localization and optimization. At any fixed q in that
interval, a maximizer separates from Y_q by a distance going to zero,
uniformly in q. Otherwise take a convergent subsequence of q and x.
Comparison with Y_q implies the maximizing L_q is O(s), and continuity
would give a second zero of the limiting loss, contradicting its
equality criterion. The local positive quadratic loss and
sTr xJ=sTr delta J then imply ||delta||=O(s) at all such maxima,
uniformly in q. Indeed comparison with Y_q gives L_q<=sTr delta J.
Therefore the scaled constrained maximum is obtained, up to o(1)
uniformly, by first setting the diagonal perturbations to zero,
then maximizing the scaled cross variable Z/s:
    2 Re sum_ij conjugate(C_ij) Z_ij
    - sum_ij |Z_ij|^2/ell_ij + |sum_ij conjugate(I_ij) Z_ij|^2/L_0.
This last display uses Z as the scaled variable. In the inner product
weighted by 1/ell, the vectors representing the two linear
functionals have entries ell_ij C_ij and ell_ij I_ij. The latter
has squared norm K. Completing the square, or inverting the
rank-one quadratic form, gives exactly H(q) of (1). For example
the maximizing scaled cross variable is
    ell_ij [C_ij+I_ij B(q)/(L_0-K(q))].
The physical trial is Y_q plus s times this cross perturbation and
its adjoint, with zero diagonal perturbation. It is positive for
sufficiently small s by faithfulness of Y_q. These trials use
the true retained marginal through (5). Continuity of the response
under variation of eigenframes follows by the same integral or by
continuous finite-dimensional spectral functional calculus.

Remove the interior restriction. Conditional entropy S(x)-S(Tx)
is concave by strong subadditivity, so the whole source objective
is concave. Fix epsilon in (0,1) and mix any maximizing source
with the actual diagonal Gibbs source Y_(1/2) at weight epsilon.
Its sector weight lies in [epsilon/2,1-epsilon/2] and the second
source has objective -d/2 exactly. If W_s(epsilon) is the maximum
on that interior interval, then
    (1-epsilon) W_s - epsilon d/2 <= W_s(epsilon).
The interior computation with current data and then their limits
proves convergence of W_s(epsilon)/s^2 to the restricted maximum
of H(q)-c q. The reverse bound uses the interior trials. Letting
epsilon decrease to zero gives (3) once the endpoints in (2)
are checked. The argument applies even when the actual maximizing
sector probabilities approach an endpoint at a rate depending on s.

Endpoint limits and actual attainment. For q tending to zero let
t=log(p/q). Then
    L_0-K(q)=p int_0^1 exp(-tu)[1-Tr G_0^(1-u)G_1^u]du.
The bracket vanishes at u=0 and has derivative D(G_0||G_1)>0
there. Ordinary Laplace scaling gives
    L_0-K(q) ~ p D(G_0||G_1)/t^2.
In the same integral form
    B(q)=p int_0^1 exp(-tu) Tr(G_0^(1-u) C_* G_1^u)du,
so t B(q)/p->Tr G_0 C_*. A(q)=O(1/t) by its integral with
bounded integrand. These estimates follow by Taylor expansion at
u=0 with uniform bounds on the derivatives on [0,1], since the
limiting densities are faithful. They prove the first formula in
(2), including a zero numerator. Interchanging sectors and using
C_*^* proves the other formula.

For direct physical attainment at q=0, use a pure retained state
tensored with the current g_0. Up to phase, its objective for retained
weight h in sector 1 is
    2s |Tr g_0 C| sqrt(h(1-h)) - h (D(g_0||g_1)+d).
Optimizing this two-by-two Rayleigh quotient gives coefficient
H(0) in the limit. For q=1 reverse the sectors and tensor with the
current g_1. The baseline is -d and the quadratic coefficient
is H(1) before subtracting c. This supplies explicit true sources
at each endpoint as well. These endpoint formulas use a fixed
distinct faithful limit. They allow noncommuting G_0 and G_1.

An actual ordinary Petz instance. Choose close distinct environmental
Bernoulli densities G_i=diag(a_i,1-a_i) with 0<a_i<1 on the same
physical environment. Choose tau=diag(b,1-b) with a_0<b<a_1 and
D(tau||G_0)=D(tau||G_1). Such b exists and is unique because
the difference is affine in b with opposite signs at the endpoints.
Fix reference sigma=Q tensor tau with diagonal faithful retained Q
and fix 0<t_0<=2/3. Put g_0=G_0. Vary g_1(s) near G_1 along the
Bernoulli parameter so that D(tau||g_0)-D(tau||g_1(s))=d(s)=c s^2.
The derivative of D(tau||g_a) in a is (a-b)/(a(1-a)), nonzero at a_1,
so this choice exists. Set
    D_i = [log g_i-log tau+D(tau||g_i)I]/t_0,
    C = diag(1-b,-b).
The true ordinary Petz adjoint of the witness with these diagonal
blocks and cross block (s/t_0)C vanishes. In this actual product-
reference example, the adjoint averages the environmental blocks
against tau. The means of D_i and C are exactly zero. The witness
is a Hermitian contraction for sufficiently small s by taking the
Bernoulli parameters close in the interior. The actual tilted field
after subtracting its first sector value has precisely the diagonal
and cross blocks specified above. Both Tr G_i C are nonzero.
This shows the endpoint mechanism in an actual supported Petz
pressure. If g_0=g_1 the denominator in (1) vanishes and the
equal-law regime has its own coherent crossover. No claim of
uniformity is made as G_0 and G_1 approach equality or lose rank.
```

$\square$

## 1292. Coalescing Gibbs laws with concurrent spectral collapse

**theorem 1292.1 (uniform pressure through bounded logarithmic displacement).** If the centered conditional Gibbs log difference and coherent pairing are both of order $s$ and the gap is of order $s^2$, an actual-qubit BKM variational coefficient gives the pressure with uniform $O(s^3)$ error. The estimate permits variable environmental dimension and arbitrarily small positive eigenvalues. An actual ordinary Petz family realizes such concurrent collapse at fixed retained reference.

Proof.

```text
Uniform pressure at coalescing and collapsing overlapping Gibbs laws

Use the physical full-support retained qubit and actual partial trace of
common-environment.txt, with diagonal fields log g_0, log g_1-d and
cross field s C. Let g=g_0 and suppose, on the actual environmental
support, log g_1-log g=s A-psi I where Tr g A=0 and ||A||<=M.
For every s this is equivalent to centering the actual logarithmic
difference. The normalization is psi=log Tr exp(log g+sA).
Assume ||C||<=M, d=s^2 c_s with 0<=c_s<=M, and
gamma=Tr g C=s b_s with |b_s|<=M. The common support dimension can
vary and neither Gibbs matrix needs a uniform eigenvalue floor.

For a density rho and a Hermitian Y on its ambient space set
    B_rho(Y)=(1/2) int_0^1 Tr rho^(1-u) Y rho^u Y du.
The integral on singular rho uses the supported powers for 0<u<1.
Put J=[0,C;C*,0], E_1=|1><1| tensor I_E, and let
    G(Q)= 2 Re(Q_10 b_s)
          -Q_11 (c_s+B_g(A))
          +B_(Q tensor g)(J+|1><1| tensor A).                    (1)
The ordinary supported pressure excess over the first sector is
    W_s = s^2 max_(Q density on C^2) G(Q) + O_M(s^3).           (2)
The error is uniform in the dimension, spectra, and variation of
A and C. A Gibbs source using any auxiliary maximizer in (2) attains
(2) to the same error in the actual source objective. If the data in
fixed finite dimension converge, including b_s and c_s, ordinary
continuity of (1) gives the exact limiting coefficient, including
singular limiting g.

Proof. The relative entropy variational identity for the actual
partial trace gives
    W_s=log sup_Q Tr exp(log(Q tensor g)+sY-(psi+d)E_1),
    Y=J+|1><1| tensor A.
Indeed the auxiliary variation is exact by
D(x||Q tensor g)=D(x||Tx tensor g)+D(Tx||Q).
At a singular Q, compress the finite fields to supp(Q) tensor E.
This equals the faithful limit by the Gibbs principle and compactness:
components outside supp(Q) receive a diverging negative penalty. The
actual source at any Q gives at least its auxiliary value, because
subtracting D(Tx||Q) is what enters the auxiliary variational form.

For any trace-one positive rho, Schatten Holder on the Duhamel
simplex gives a uniform remainder O(||F||^3) after the quadratic
term of Tr exp(log rho+F), for ||F|| small. The quadratic coefficient
is B_rho(F), by cyclicity followed by averaging the simplex weight
1-u with u. The bound extends to singular rho by the just-described
compression limit and dominated convergence of the integrand.
Applying it to rho=g and F=sA first gives psi=s^2 B_g(A)+O_M(s^3)
since Tr g A=0. In the joint partition let F=sY-(psi+d)E_1.
The quadratic terms involving (psi+d)E_1 are O_M(s^3), by the
same Schatten estimates. The linear term is
    s Tr(Q tensor g)Y - (psi+d)Q_11
       = 2s Re(Q_10 gamma) - (psi+d)Q_11.
This is O_M(s^2). Substitute psi and gamma to obtain the joint
partition 1+s^2 G(Q)+O_M(s^3). Taking its maximum and logarithm
gives (2) since G is uniformly bounded. The Gibbs source at an
auxiliary maximizer has objective at least the corresponding log
partition. This gives physical attainment even when the auxiliary
is singular or differs from the actual marginal. In fixed dimension
B_rho is continuous on the whole density set: each interior-u
integrand is continuous, bounded uniformly by ||Y||^2, and dominated
convergence applies. Compactness in Q gives continuity of the maximum.

Relationship to the two neighboring laws. For diagonal Q=diag(p,q),
the cross terms between J and the A perturbation vanish by block
parity, B_(Q tensor g)(|1><1| tensor A)=q B_g(A), and (1) reduces
to the sector logarithmic-mean term minus c_s q. For A=0 and b_s=0,
the phase-conjugation and Lieb concavity argument of
common-environment.txt proves that this diagonal restriction is
sufficient. For general A or b_s the formula includes the actual
competition with retained coherence on precisely the s^2 scale.
It avoids dividing by the strict BKM loss between the two sectors,
which can tend to zero in this joint limit. The condition controlling
the collapse is the bounded centered logarithmic displacement,
not any lower bound on the density eigenvalues.

Actual realization with fixed retained reference and no spectral floor.
Take u(s)=exp(-s^(-3)) and define commuting conditional densities on
the same three-level environment by
    g_0=(1-u) diag(a,1-a) direct sum u,
    g_1=(1-u) diag(a+alpha s,1-a-alpha s) direct sum u,
for fixed 0<a<1 and real alpha!=0. Fix any c>=0. For small s, choose
tau=(1-u) diag(b,1-b) direct sum u by
    D(tau||g_0)-D(tau||g_1)=c s^2.
This equation is affine in b with slope
(1-u) log[(a+alpha s)(1-a)/(a(1-a-alpha s))].
It has a unique solution
    b=a+s[alpha/2+c a(1-a)/alpha]+o(s).
This follows by expanding the value at b=a to order s^2 and the
displayed slope to order s. Hence b lies in (0,1).
Fix faithful retained Q_ref and t_0 in (0,2/3], and take the
actual product reference Q_ref tensor tau. The diagonal witness
blocks are [log g_i-log tau+D(tau||g_i)I]/t_0 and the cross
witness is (s/t_0) C with C=diag(1-b,-b,0).
All ordinary Petz adjoint blocks vanish because the tau means
are zero. The block witness is a contraction for small s because
the diagonal blocks are O(s) in norm, including on the rare
coordinate where the log terms cancel. The centered tilted field
has exactly the two conditional Gibbs blocks, gap d=c s^2 and
the actual cross field sC. The centered log change is bounded
by O(s), including on the rare coordinate. Meanwhile
    Tr g_0 C / s -> -alpha/2-c a(1-a)/alpha.
Thus (2) applies to a physical example with simultaneously
coalescing Gibbs laws, closing gap and a vanishing spectral
floor faster than any power. The proof of (2) does not require
this commuting example.

The large-log-displacement regime and relative accuracy below
order s^3 on arbitrary overlapping supports remain open.
```

$\square$

## 1293. A centered physical family with a strict coherence gain

**theorem 1293.1 (diagonal pressure loss at centered coalescence).** An actual ordinary Petz family with fixed retained reference, zero gap and zero mean cross pairing achieves a strictly larger quadratic pressure coefficient with a coherent retained marginal than the entire diagonal auxiliary family. The optimum over sources with actual diagonal retained marginal has coefficient $1/8$.

Proof.

```text
An actual centered coalescence that needs retained coherence

In the uniform coalescing law of coalescing-environment.txt, the
sector-diagonal auxiliary restriction can lose a strictly positive
part of the s^2 coefficient even when gamma=0 exactly and d=0.
The following construction uses an actual quantum partial trace
and the ordinary Petz map of a reference with fixed, nontracial
retained marginal.

Let E=C^2, let Z=diag(1,-1) on E, and fix alpha>0. Use
    g_0=I/2,   g_1(s)=diag(1/2+alpha s,1/2-alpha s),   C=Z/2.
Let b_s be the unique solution
    b_s log(1+2 alpha s)+(1-b_s) log(1-2 alpha s)=0.
The signs are opposite for small positive s, so b_s in (0,1), and
Taylor expansion gives b_s=1/2+alpha s/2+O(s^2). Take
tau_1=diag(b_s,1-b_s) and tau_0=diag(1-b_s,b_s). Then
D(tau_0||g_0)=D(tau_1||g_1), since D(tau_0||g_0)=D(tau_1||g_0)
and the displayed equation is the expectation of log g_1-log g_0
against tau_1. Use the actual reference
    sigma=diag(Q_ref,00 tau_0,Q_ref,11 tau_1)
with fixed unequal positive retained weights. At a fixed tilt
t_0 in (0,2/3] use witness blocks
    D_i=[log g_i-log tau_i+D(tau_i||g_i)I]/t_0,
    D_01=(s/t_0) C,  D_10=(s/t_0) C*.
The diagonal blocks of its ordinary Petz adjoint vanish by their
tau_i means. Its cross block also vanishes because
sqrt(tau_1) sqrt(tau_0)=sqrt(b_s(1-b_s)) I and Tr C=0.
All entries of the diagonal fields D_i and of the cross witness
are O(s), so it is an actual contraction. The normalized diagonal
fields are log g_0 and log g_1, up to the same scalar value, and the
cross field is s C. Here d=0 and Tr g_0 C=0 exactly.

In (1) of coalescing-environment.txt, the centered A_s converges to
2 alpha Z, and B_(I/2)(2 alpha Z)=2 alpha^2. On the retained qubit
put X=[0,1;1,0], let E_11 be the projector onto its second basis
vector, and define L=X/2+2 alpha E_11. The limiting objective is
    G_*(Q)= (1/2) int_0^1 Tr Q^(1-u) L Q^u L du
             -2 alpha^2 Q_11.
Indeed the full limiting perturbation is L tensor Z, and the
environmental trace factor is Tr[(I/2) Z^2]=1. At diagonal Q
the A contribution cancels the last term, and the remaining term
is (1/4) L_log(1-q,q), with L_log the logarithmic mean. Its maximum
is 1/8 at q=1/2 by L_log(p,q)<=(p+q)/2. But on the physical family
Q(x)=I/2+x X, |x|<1/2, the derivative of G_* at x=0 is
    (1/2) Tr X L^2 = alpha.
For the first equality, differentiate the two powers at I/2;
their scalar derivative coefficients combine to (1-u)+u=1,
and cyclicity gives the common trace. The second equality follows
from XL+LX or direct multiplication, since L^2 has cross entry alpha.
Thus choose a small fixed positive x; it gives G_*(Q(x))>1/8.
A true Gibbs source for this Q(x) supplies this limiting coefficient.
Since this auxiliary is faithful and the finite fields converge, the
actual Gibbs source converges to Q(x) tensor I/2, so its actual retained
marginal has coherence and fails to commute with the fixed Q_ref for
all sufficiently small s. The gap and average cross pairing vanish
identically throughout. The loss from imposing a diagonal auxiliary
comes from the joint first-order contrast between the two environmental
Gibbs laws and the cross perturbation.
```


The diagonal auxiliary optimum bounds every source with actual diagonal marginal $P$ by setting $Q=P$ in the Gibbs variational inequality. It also gives the sharp coefficient for that physical restriction. Write $\Gamma_s$ for the Gibbs trial at $Q=I/2$. Its actual marginal is $I/2+O(s^2)$ because the first Duhamel variation vanishes under the environmental trace of $Z$. Its faithful limit is $I_4/4$. The state
$$
\widetilde\Gamma_s=\Gamma_s-(T\Gamma_s-I/2)\otimes g_0
$$
is positive for small $s$ and has actual marginal $I/2$. The fixed-marginal Gibbs variational identity gives its pressure as the $Q=I/2$ log partition less $D(\widetilde\Gamma_s\Vert\Gamma_s)=O(s^4)$. The order follows by Taylor expansion on the common open set of uniformly positive densities. Thus the coefficient $1/8$ is attained under the actual diagonal-marginal restriction.

$\square$

## 1294. Provenance and scope

For an actual retained qubit with common environmental support, the coherent pairing fixes the leading pressure for equal Gibbs laws. For distinct faithful limiting laws, the critical coefficient contains an exact rank-one coherence correction with relative-entropy endpoints. A uniform expansion at bounded logarithmic displacement permits coalescence and simultaneous spectral collapse. A physical centered witness shows a strict gain over all diagonal auxiliaries.

The regime of large logarithmic displacement with singular limits, the global coefficient-six bound and same-input environmental localization remain open.

Proof SHA-256 `3ddc1577b69c4401ba27eb66fbe0b3a92ea012acd75f1872b453653e990cbe59`.

Independent audit SHA-256 `97485e6a73d08186b7ddccf116c694307a812822db7a358a1b5c9ac69253e919`.

Proof SHA-256 `c574c36288c74525cb41a6ece6e3e4cf609a242de2009b80eeb5b3ca85d6be2e`.

Independent audit SHA-256 `025f912d83c2918454ab8ba3fb285e98cb61bd2810d5a0f288e1057fc3a34748`.

Proof SHA-256 `b251be6ed9bbf798f5d3626ca6d8945511b25442ccbd5c34de6a0b0252426d88`.

Independent audit SHA-256 `349a8c70b617dd782b863ae98dc16b3a5d6be1b2b662f715010640b4d751bf55`.

Proof SHA-256 `b6aea2f2d979db8a8e982f73cb663e293e65489db035c56cfb986d77a66e39d6`.

Independent audit SHA-256 `f9fc200e61d4f945466ee6d4fe496586ddbdaa01b203f49a69d3958e75a42425`.

The orthogonal reference formula cited in the first proof appears in §§1287–1288.

[Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

## 追加锚（本行以下为增补区）

## 1295. Ordinary Petz pressure across a varying gap with noncontained environmental support

**theorem 1295.1 (exact varying-gap pressure on the physical support).** If the winning environmental support is noncontained and both conditional Gibbs laws have faithful limits on their fixed supports, the excess pressure is asymptotic to $s^2\langle C_*,(LM+dG)^{-1}C_*\rangle$ as $d/s^2\to\infty$, with $L=\log(d/s^2)$. The attaining sources use the true retained marginal. An ordinary Petz family realizes a positive overlap correction on the scale $s^2/\log\log(1/s)$.

Proof.

```text
Pressure across a noncontained environment when the sector gap varies

Keep the original supported partial trace in Theory XXIV §§1280, 1282,
and 1287–1288 at 76ca6c4407f9c84018dc285f5530da5e08b615aa. On fixed
nonzero finite environmental subspaces E_0,E_1 use the actual support
S=(|0> tensor E_0) direct sum (|1> tensor E_1). The two diagonal fields,
after subtracting the higher individual pressure, are log g_0(s) and
log g_1(s)-d(s), with cross block s C(s). The limiting Gibbs densities
G_i are faithful on E_i, g_i(s)->G_i, and C(s)->C_*!=0. We assume that
E_0 is not contained in E_1. The entire supported source is optimized
and its retained state always equals its physical partial trace.

Write R:E_1->E_0 for the ambient overlap and l(Z)=Tr R*Z. On the
rectangular cross blocks set
    G[Z]=Tr Z* G_0^(-1) Z,   M[Z]=G[Z]-|l(Z)|^2,
    a=Tr R*G_0 R<1.
Use the same letters for the representing positive operators in the
complex Hilbert–Schmidt space. Let W_s be the excess pressure, and
assume only r=d(s)/s^2->infinity, with s down to zero. Write L=log r.
Then
    W_s=(1+o(1)) s^2 <C_*,(L M+d G)^(-1) C_*>.                   (1)
In particular the statement allows d->0, fixed positive d, d->infinity,
and arbitrary oscillations among those regimes. There is no upper
bound on d. The relative conclusion uses fixed supports and faithful
limits on the individual supports.

If k=d/L has a finite limit k_*, the coefficient at scale s^2/L is
    Tr G_0 C_* C_*^*/(1+k_*)
      + |Tr R*G_0 C_*|^2/[(1+k_*)(1+k_*-a)].                  (2)
If k tends to infinity the scale is s^2/d and its coefficient is
Tr G_0 C_* C_*^*. The overlap contribution in (2) need not vanish in
an actual centered ordinary Petz field. For d(s) tending to zero
this gives a log(d/s^2) response even when its scale differs from
that of the fixed gap by an unbounded factor. This supplies the
nonorthogonal varying-gap continuation of the fixed-gap theorem
1282.1, while 1287–1288 supplied different joint rare-spectrum limits
on orthogonal supports.

Proof. Write a supported source as [A,Z;Z*,B], and set p=Tr A,
q=Tr B, P=Tx, P_d=diag(p,q). Its value relative to the first sector is
    -d q +2s Re Tr C(s)* Z
      -[D(x||diag(p g_0,q g_1))-D(P||P_d)].                    (3)
The bracket is nonnegative by the usual supported DPI. In the proof
of Theory XXIV §1280, the universal strengthened data-processing
inequality with measured relative entropy for this very reference
gives a lower bound D_M(x||Y), where the averaged rotated return Y
has cross block P_01 Omega. Its explicit expression there gives
||Omega||_1<=||sqrt(g_0)sqrt(g_1)||_1=:f_s, since the imaginary powers
multiply on the two sides by supported unitaries. That norm is at
most sqrt(Tr R*g_0 R) by Hilbert–Schmidt Holder, using the projection
onto E_1 and Tr g_1=1. Thus f_s stays below some fixed f_*<1.

For every Hermitian block matrix H, duality against a Hermitian
off-diagonal contraction gives ||H||_1>=2||H_01||_1. As
|P_01|=|l(Z)|<=||Z||_1, the reverse triangle inequality gives
||x-Y||_1>=2(1-f_*)||Z||_1. Measuring the sign of x-Y and applying
classical Pinsker proves D_M(x||Y)>=||x-Y||_1^2/2. Consequently
the last two parts of (3), after removing the gap, are at most
    2 s ||C(s)|| ||Z||_1 - 2(1-f_*)^2||Z||_1^2 <= K s^2
for a fixed K. The same bound holds at p=0 or q=0 by positivity.
Since the first-sector state attains zero, every optimal source
satisfies q<=K/r. Hence q tends to zero and log(1/q)>=L-O(1) whenever
q>0. This estimate is uniform in d, including d much smaller than s.

For optimal sources, A tends to G_0. Indeed (3) can equivalently be
written
    -d q + 2s Re Tr C(s)*Z
      -pD(A/p||g_0)-qD(B/q||g_1)
      -D(x||x_d)+D(P||P_d),        x_d=diag(A,B).                (4)
The last two terms sum to a nonpositive quantity by DPI, and all
other charges are nonnegative. Nonnegative optimal value forces
pD(A/p||g_0)<=2s||C(s)|| ||Z||_1=O(s). Pinsker and q->0 give the
convergence, including the uniform positive spectral floor for A.
The proof also covers sequences of any maximizing supported sources
and allows singular B.

For q>0 the Hessian comparison of §1282 now gives
    D(x||x_d)-D(P||P_d)
           >= (1-o(1)) log(1/q) M[Z].                         (5)
For clarity, along x_theta=x_d+theta J_Z, use
x_theta<=diag((1+alpha)A,(1+1/alpha)q I), with
alpha=log(1/q)^(-1/2), from positivity. The BKM quadratic form
decreases in matrix order, as seen by its inverse-resolvent
quadratic form. The divided differences of log for the two displayed
blocks are uniformly (1+o(1)) log(1/q)/a_i in the eigenbasis of A,
including the factor after integration against 1-theta. The retained
binary entropy difference is at most
(1+o(1)) |l(Z)|^2 log(1/q), by its exact smaller eigenvalue and the
integral of -log near zero. A singular x or B follows by a faithful
mix at the same p,q and then taking its mixing weight to zero.
Because A->G_0 and M>= (1-a)G with 1-a>0, the difference of the two
bounds has the relative form (5). This is exactly the first block
argument of §1282, used here with the new bound on q.

The block Schur complement gives q>=Tr Z*A^(-1)Z. Combining it
with -d q, (4), (5) and log(1/q)>=L-O(1) gives
    W_s<=sup_Z [2s Re Tr C(s)*Z - (1-o(1))(L M+d G)[Z]] .
The error is relative on the quadratic form for all d because
each of M,G is uniformly positive and the two weights are nonnegative.
The case q=0 gives zero. Completing the square bounds W_s above by
(1+o(1)) times the right side of (1). Replacing C(s) by C_* has
relative error o(1) since the condition numbers of (L M+d G)/(L+d)
are uniformly bounded.

Here are two matching physical trials. Put Lambda=L+d,
B_s=Lambda(L M+d G)^(-1)C_*, and h=s/Lambda. The vectors B_s
stay in a compact annulus because the positive matrices
(L M+d G)/Lambda have both an upper bound and a positive lower
bound. Their exact quadratic identity is
    Re Tr C_*^* B_s=(L M+d G)[B_s]/Lambda.
The corresponding value on the right side of (1) is of order
s^2/Lambda, strictly positive.

When d<=1, choose
    q=1/(r L^(3/2)), p=1-q,
    x=[p g_0, h B_s; h B_s*, q g_1].
Both sector floors are fixed. After congruence by the square root
of its block-diagonal part the off-diagonal perturbation has size
O(h/sqrt(q))=O(sqrt(d)/L^(1/4))=o(1). The state is positive.
Uniformly on the path from its diagonal part to x, the same
relative-order estimate squeezes each joint entropy Hessian against
the diagonal Hessian with factors tending to one. To see the scaling
explicitly, (1-eps)x_d<=x_theta<=(1+eps)x_d implies BKM bounds
between (1+eps)^(-1) and (1-eps)^(-1) times the quadratic form at
x_d by inverse order and a change of the resolvent integration
variable. The retained path has the same order estimates by applying
T. At x_d the joint off-diagonal logarithmic divided differences
are asymptotic to log(1/q) divided by the corresponding eigenvalue
of G_0. At P_d the retained differences are asymptotic to log(1/q).
Since log(1/q)=L+(3/2)log L, the dephasing charge in (4) is
    h^2 L M[B_s]+o(h^2 L).
The diagonal relative entropies vanish and d q=s^2/L^(3/2) is
negligible at scale s^2/Lambda. The extra formal quadratic term
d h^2 G[B_s] is also negligible as d<=1. Thus (4) gives the
lower bound in (1).

When d>=1, instead rotate the first-sector Gibbs state. Put
B'_s=g_0(s)^(-1) B_s and use the unitary generated by
[0,-B'_s;B'_s*,0] at time h, conjugating g_0(s) direct sum 0.
Its true cross block is h B_s+O(h^3), and its lower-sector
population is h^2 G[B_s]+o(h^2)+O(h^4). The joint entropy is
preserved. The two diagonal log fields excluding -d change the
expected value by O(h^2) since the sector log norms stay bounded.
The smaller eigenvalue of the ACTUAL two-by-two retained state
is h^2 M[B_s]+o(h^2)+O(h^4), by the determinant formula and
Tr T x=1. The coefficient of h^2 is bounded away from zero by
noncontainment and the annulus bound. Thus the retained entropy
equals (1+o(1)) h^2 M[B_s] log(1/h^2) up to O(h^2).
With d>=1,
    [log(1/h^2)-L]/Lambda = [2 log Lambda-log d]/Lambda -> 0,
because d<=Lambda and Lambda tends to infinity. The full gap charge
is d h^2 G[B_s]+o(d h^2). All stated errors are o(s^2/Lambda).
The exact cross-field contribution is 2 s h Re Tr C_*^*B_s+
o(s^2/Lambda). The optimized quadratic identity therefore gives
the lower bound, even if d dominates L by an arbitrary factor.
This proves (1) in both ranges. The zero cross-field case C(s)=0
has exact excess zero, separately from the nonzero limit assumed.

To obtain (2), use the rank-one inverse of
(1+k)G-|l><l|, where the vector representing l is R and
<R,G^(-1)R>=a. The denominator is strictly positive even at k=0.
This follows directly by solving (1+k)G Z-R l(Z)=C_* for l(Z).
For k->infinity, d/(L+d) tends to one, giving the other stated law.

Physical realization with a strictly positive overlap term. Take
E_0=span(e_1,e_2,e_3), E_1=span(e_1,e_2,e_4) inside a common
four-dimensional environment, with tau_i=I_(E_i)/3 and retained
reference weights arbitrary fixed positive. Fix tilt t in (0,2/3]
and 0<A_0<1. Take real diagonal witness blocks (A_0,-A_0,0) and
(B_0,-B_0,0), and its off-diagonal block (s/t)C where C is (1,-1)
on the shared directions and zero on all other entries. The two
diagonal means and the physical cross-block mean of the ordinary
Petz adjoint vanish, the latter by cancellation on the common
directions. Every sufficiently small s therefore gives an actual
centered contraction and the stated off-diagonal field s C. Its
sector values are log[(1+2 cosh(t A_0))/3] and
log[(1+2 cosh(t B_0))/3]. For any nonnegative d(s) tending to zero
choose B_0(s) near A_0 by setting their exact difference to d(s).
The Gibbs limits are faithful on their original supports. The
coherent term satisfies Tr R*G_0 C=2sinh(t A_0)/(1+2cosh(t A_0))>0.
For instance d=s^2 log(1/s) satisfies r->infinity and gives the
scale s^2/log log(1/s) in the original pressure with overlapping
supports. The supported-field theorem also treats diverging gaps,
without needing this particular physical family to realize them.

This is a pressure asymptotic and an explicit attaining mechanism
under fixed-support noncontainment and faithful sector limits.
The corresponding uniform crossover as overlap tends to containment
or as either active sector floor degenerates remains open.
```

$\square$

## 1296. Provenance and scope

The two different scales are controlled by the joint BKM loss of §1282 and the physical measured recovery comparison of §1280. The theorem includes bounded and unbounded gaps. The active-support collapse and near-containment regimes remain open. [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

noncontained-gap-law.txt SHA-256 `bdb9b53412c4a573a36d6078434a486ffedc58cfeab9e3c46696c18370043def`.

audit.txt SHA-256 `a8e69ccb7bf442ead78a54200f2c1e6994d71a2413027f94de40f59b9cedfeb4`.

## 追加锚（本行以下为增补区）

## 1297. Physical coexistence and a singular optimized Petz susceptibility

**theorem 1297.1 (actual ordinary Petz susceptibility obstruction).** A fixed faithful two-qubit reference and one projection-sign witness exhibit an exact inverse-penalty divergence of the optimized ordinary Petz susceptibility inside the canonical tilt interval. The limit has a positive atom, while the pressure remains bounded by $t^2/2$.

Proof.

```text
A physical counterexample to a pointwise bound on optimized Petz susceptibility

Use the actual finite ordinary Petz pressure with positive entropy penalty
from Theory XXIV §1276, pinned at 76ca6c4407f9c84018dc285f5530da5e08b615aa.
For every positive fixed reference weight Q=(Q_0,Q_1) on a retained qubit,
there is a faithful two-qubit reference and a fixed projection-sign witness
such that the second derivative of the attained pressure becomes unbounded
at some tilts in (0,2/3) as the penalty decreases to zero. In fact it has
an exact inverse-penalty law, and the limiting susceptibility measure has
a positive atom. All the corresponding pressures satisfy the stronger
bound V_epsilon(t)<=t^2/2.

This rules out the proposed pointwise upper bound of three for the
self-consistent BKM Schur-complement susceptibility in the coefficient-six
approach. The averaged pressure criterion remains sufficient. The large
susceptibility comes entirely from the response of the actual optimizing
retained marginal, even on a fixed faithful reference with positive
spectral floors and commuting conditional laws.

1. Exact attained pressure on a physical pair of qubits

Use the environment E=C^2 and put p_0=1/2, p_1=2/5 and
tau_i=diag(p_i,1-p_i) on E. The actual reference and sign are
    sigma=diag(Q_0 tau_0,Q_1 tau_1),
    W=I_retained tensor diag(1,-1).
Here W=2 Pi-I with Pi the actual environmental first-coordinate projection
lifted to the joint space. The retained channel T is partial trace and
T(sigma)=diag(Q_0,Q_1). The ordinary Petz adjoint on W has precisely the
diagonal entries 2p_i-1, by tracing the sqrt(sigma) sandwich and dividing
by Q_i. Thus H=W-T* R_sigma*(W) has i-th block
diag(1,-1)-(2p_i-1)I. Its mean on tau_i vanishes.

For epsilon>0 let a=1+epsilon and use the physical optimized objective
    V_epsilon(t)=max_x [t Tr x H - a D(x||sigma)+D(Tx||Q)].
The supremum may be taken over joint densities diagonal in the displayed
product basis. In detail, let D_RE and D_R be the corresponding joint and
retained dephasings. Their intertwining with T, the exact entropy identity
D(x||sigma)-D(D_RE x||sigma)=D(x||D_RE x), and the retained analogue
give the difference in penalty between x and its diagonal part as
    a D(x||D_RE x)-D(Tx||D_R Tx)>=0.
The inequality is supported data processing, valid also for singular
sources. The linear field is diagonal and unchanged. The pressure on the
whole physical joint space therefore equals its diagonal maximum.

For fixed retained weights u=(u_0,u_1), the classical entropy chain
rule charges a weighted sum of the conditional relative entropies with
coefficient a and the retained relative entropy epsilon D(u||Q). Gibbs
optimization of each conditional law gives the exact value h_i(t)=
a v_i(t/a), where
    v_i(t)=log(1-p_i+p_i exp(2t))-2p_i t.
Eliminating u by its exact Gibbs variational principle gives
    V_epsilon(t)=epsilon log[Q_0 exp(h_0(t)/epsilon)
                            +Q_1 exp(h_1(t)/epsilon)].            (1)
The actual attained retained probability is
    pi_i(t)=Q_i exp(h_i(t)/epsilon)/
                    sum_j Q_j exp(h_j(t)/epsilon).
Together with the two positive conditional Gibbs densities this specifies
a true source and its actual marginal. The source is faithful and the
physical equality holds at every tilt.

2. Exact self-consistent covariance identity

For a faithful density rho let K_rho(U,V) be the real centered BKM
covariance, obtained by integrating Tr rho^(1-u) U_c rho^u V_c
over 0<=u<=1, where U_c=U-(Tr rho U)I. It is the Hessian of the
normalized log partition. At the actual optimizer Gamma from §1276,
P=T Gamma equals the auxiliary retained marginal. In the real space
of retained Hermitian observables modulo scalars put
    M(B,C)=K_P(B,C)-K_Gamma(T*B,T*C)/a,
    b(B)=K_Gamma(H,T*B).
The covariance order K_Gamma(T*B,T*B)<=K_P(B,B) follows by dualizing
the BKM entropy Hessian data processing inequality. More explicitly,
the covariance is the supremum of 2 Tr Y B minus the entropy Hessian
on trace-zero Hermitian Y. For the joint lift take B paired with T Y.
DPI along the affine tangent at Gamma bounds the joint Hessian below
by the retained Hessian at P on T Y. Taking the supremum gives the order.
Thus M >= (1-1/a) K_P and is positive definite modulo scalars.

At the self-consistent optimizer the two variable log partition of
§1276 has t,t derivative K_Gamma(H,H)/a, t,B derivative b(B)/a, and
its retained Hessian is -M. Implicit differentiation of its vanishing
retained gradient therefore gives
    V_epsilon''(t)=K_Gamma(H,H)/a+b M^(-1) b*/a^2.
The implicit function is legitimate by strict positivity of M and
uniqueness of the stationary optimizer. The exact chain rule calculation
(1) is independent of that interpretation.

For the present diagonal physical family, the retained diagonal field
has K_Gamma(T*B,T*B)=K_P(B,B) exactly. Its gap is therefore
epsilon K_P(B,B)/a. The conditional means of H are h_i'(t), so the
retained diagonal part of b is their ordinary covariance with B.
The off-diagonal part of b vanishes by product-basis diagonality, and
M has no mixed diagonal and off-diagonal entries. Thus the second term
of the displayed identity is Var_pi(h_i')/(a epsilon). The direct
joint term equals a^(-1) times the sum of the within-sector variance
and Var_pi(h_i'). Their exact combination yields the derivative of
(1) used below. In particular, the retained numerator does not vanish
along the gap that closes with epsilon.

3. A simple crossing inside the coefficient-six interval

Let z=exp(2t) and v(t)=v_1(t)-v_0(t). The derivatives satisfy
    v_i'(t)=2p_i(1-p_i)(z-1)/(1-p_i+p_i z).
For t>0, v'(t) has the same sign as 2z-3. Indeed after removing the
common positive factors the difference is
    (6/25)(1/2+z/2)-(1/4)(3/5+2z/5)=(2z-3)/100.
Since v(0)=0, it decreases strictly up to (1/2)log(3/2) and increases
strictly thereafter. At b=5 log(9/8) we have
    exp(v(b)) = (9/8)(6+4(9/8)^10)/(5+5(9/8)^10)>1.
The last strict inequality is equivalent to (9/8)^10<7/2, verified by
2*9^10<7*8^10. Also b<5/8<2/3 by log(1+u)<u for u>0.
Consequently there is a unique positive crossing t_0<b, and
    k=v_1'(t_0)-v_0'(t_0)>0.

For every sufficiently small epsilon use the genuine tilt t_epsilon=
(1+epsilon)t_0 in (0,2/3). At this tilt h_0=h_1, pi_i=Q_i, and
h_1'-h_0'=k. Differentiating (1) twice yields the exact identity
    V_epsilon''(t)=sum_i pi_i(t) h_i''(t)
                  +pi_0(t) pi_1(t)(h_1'(t)-h_0'(t))^2/epsilon.
Thus
    V_epsilon''(t_epsilon)
       = Q_0 Q_1 k^2/epsilon
          +[Q_0 v_0''(t_0)+Q_1 v_1''(t_0)]/(1+epsilon).          (2)
The second term is bounded and nonnegative. This gives a rigorous
violation of any penalty-independent pointwise susceptibility bound on
the canonical tilt interval, on a fully faithful fixed reference.

4. Exact transition layer and weak limit

For each fixed real zeta, let t=t_epsilon+epsilon zeta. Taylor expansion
at t_epsilon gives
    h_1(t)-h_0(t)=epsilon k zeta+O(epsilon^2)
locally uniformly in zeta, since the individual derivatives are bounded
on compact intervals. Hence
    pi_1(t) -> pi(zeta)=Q_1 exp(k zeta)/(Q_0+Q_1 exp(k zeta)),
    epsilon V_epsilon''(t) -> k^2 pi(zeta)(1-pi(zeta)).
In particular the curvature also diverges at the single fixed tilt t_0,\nwhere zeta=-t_0. The convergence is locally uniform and the limiting layer integral over
the real line equals k, by the logistic derivative
pi'(zeta)=k pi(zeta)(1-pi(zeta)).

By bounding the sum in (1) above by its largest term and below by that
term times min Q_i, V_epsilon(t) converges uniformly on compact tilt
intervals to V_0(t)=max(v_0(t),v_1(t)). Distributional differentiation
and local boundedness of the positive measures V_epsilon''(t)dt
then imply vague convergence on (0,2/3) to
    1_(0,t_0) v_0''(t)dt +1_(t_0,2/3) v_1''(t)dt + k delta_(t_0).
For details, uniform convergence of V_epsilon gives convergence against
the second derivatives of compactly supported smooth test functions by
integration by parts twice. The measures have bounded mass on each
compact subinterval, since V_epsilon'(t) is a convex combination of
h_i'(t) and these derivatives lie in [-2,2]. Smooth approximation of
compactly supported continuous functions then gives the asserted vague
convergence. Integration by parts separately on the two intervals gives
the jump term k delta_(t_0) because the values at t_0 agree and the first
derivatives have the positive jump k.

Each v_i is the log mgf of a centered two-point law of interval length
two. Its second derivative is a tilted variance at most one. Since
v_i(0)=v_i'(0)=0, this gives v_i(t)<=t^2/2 and
h_i(t)<=t^2/(2a). Equation (1) implies V_epsilon(t)<=t^2/(2a).
Thus the divergence of the actual susceptibility coexists with the
desired integrated bound, and quantifies an obstruction to the pointwise
route rather than a violation of the coefficient-six inequality.

This proof concerns the source-optimized ordinary Petz envelope. It uses
the physical partial trace, the actual optimizer and a fixed projection
sign at every epsilon. The proposed pointwise bound came from the
BKM Schur-complement calculation of the GPT Pro review submitted against
the current pin. Its global coefficient consequence would require the
time-integrated susceptibility, including the possible positive atoms.
```

$\square$

## 1298. Provenance and scope

The exact BKM Schur-complement susceptibility on a fixed faithful two-qubit reference grows as the inverse entropy penalty at a genuine sector switch. The zero-penalty susceptibility has a positive point mass and the exact pressure still obeys the stronger quadratic bound.

The original coefficient-six question and its time-integrated susceptibility estimate remain open.

Proof SHA-256 `f89f3a8f934490797e7217f9795dd1ab8a01d2d6106b64b3ed15b4ceeb34aed4`.

Independent audit SHA-256 `b857af25dcc366ed37abc4e4de8b2e86e8563a52306445149ee6ee68593630bd`.

The BKM covariance calculation follows the GPT Pro review of the pinned Theory extracts, broker task 0aa0e33e-9d5e-4256-807f-453c9a6eb4e8. The faithful example tests its proposed pointwise criterion.

[Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)

## 追加锚（本行以下为增补区）

## 1299. Exact qubit Hessian kernel and curvature

**theorem 1299.1 (fixed-reference qubit curvature).** For a finite physical partial trace with retained rank two, the ordinary Petz pressure has analytic curvature densities and finitely many slope atoms on each compact tilt interval. At a faithful source the BKM null directions either reweight fixed commuting sector states or vary the retained factor of a product state. At a faithful optimizer, uniqueness is equivalent to positive definiteness of the source Hessian. Coexistence occurs exactly at a reducing retained line with zero cross-block coupling and equal sector Gibbs pressures. A nondegenerate affine Pauli pencil on product support has at most two exceptional tilts.

**Proof.**

```text
CURVATURE OF FIXED-REFERENCE ORDINARY PETZ PRESSURE

Setting. Let S be a nonzero subspace of E tensor C^2 for a finite
environment E. Write Pi for its projection and T for partial trace on
operators supported on S. Its trace adjoint is T*(Y)=Pi(I_E tensor Y)Pi
restricted to S. Fix a reference sigma faithful on S with Q=T sigma
of rank two, and a Hermitian witness W on S with norm at most one.
Let R be the ordinary Petz channel of sigma and T on these supports.
Set H=W-T*R*(W), K(t)=log sigma-T*(log Q)+t H, and
  V(t)=max_x {Tr x K(t)+S(x)-S(Tx)}
      =max_x {t Tr x H-D(x||sigma)+D(Tx||Q)}.
This uses the same physical source space and marginal as Theory XXIV
Sections 1276, 1278, 1280 and 1297 at edff1d53e830ae00a4143ec25628b0df0301b84a.

Theorem. On every compact real tilt interval the distributional second
derivative of V is a nonnegative absolutely continuous measure on
finitely many open subintervals plus finitely many nonnegative atoms.
The density is real analytic on those subintervals. Wherever the
optimizer is faithful and unique, the source Hessian of S(Tx)-S(x) is
positive definite on trace-zero Hermitians at that optimizer, and the
optimizer and V are real analytic locally. Every coexistence tilt has
a supported reducing retained line, zero coupling in K(t) across that
line, and equal sector Gibbs pressures. Conversely these three
conditions give coexistence. The atom is exactly the range of the
physical slope Tr x H over the maximizing states.

For product joint support and a pencil whose retained Pauli
coefficients span at least two environment directions at some tilt,
there are at most two exceptional tilts on the entire real line.
Outside them, the optimizer is unique and faithful and V is real
analytic. The exact criterion below also handles the case in which the
Pauli coefficient span always has dimension <=1. The count is on
compact intervals in that degenerate-pencil case.

1. The BKM equality at any faithful physical x

Put p=Tx>0 and let U be a trace-zero Hermitian direction with V0=TU.
For a strictly positive A let C_A(u)=(1-u)L_A+u R_A on the complex
Hilbert-Schmidt matrix space, for 0<=u<=1. The logarithmic derivative
has the representation Dlog_A = integral_0^1 C_A(u)^(-1) du.
Indeed, diagonalize A and integrate the reciprocal of the affine
interpolation between the two eigenvalues in each matrix entry.
The Hessian of S(Tx)-S(x) in direction U is consequently
  integral_0^1 [
      <U,C_x(u)^(-1)U> - <V0,C_p(u)^(-1)V0>
  ] du.                                                     (1)

For each u, put Z_u=C_p(u)^(-1)V0 and J(Z)=I_E tensor Z. Completing the
square gives the exact integrand decomposition
  || C_x(u)^(-1/2) [U-C_x(u)T*Z_u] ||_2^2
   + <Z_u, [C_p(u)-T C_x(u)T*] Z_u>.                        (2)
The second term is a sum of two nonnegative quantities. Namely, for
any Z it equals
  (1-u) ||(I-Pi) J(Z)* sqrt(x)||_2^2
    + u ||(I-Pi) J(Z) sqrt(x)||_2^2.                         (3)
Here sqrt(x) is extended by zero. For example the left multiplication
quadratic form is Tr x T*(Z) T*(Z)*, and subtracting it from
Tr p ZZ* gives the first squared norm. Right multiplication gives
the second. This establishes both the sign and the support claims
without full ambient faithfulness.

The integrand of (1) is continuous and nonnegative. If the Hessian
vanishes, for every 0<u<1 equality holds in (2) and (3). Since x is
faithful on S, S reduces J(Z_u), and the equality in (2) then reads
on the full ambient product, with x and U zero-extended,
  U=(1-u)x J(Z_u)+u J(Z_u)x.                                (4)
This remains valid at the endpoints by continuity. If V0=0, (4)
forces U=0.

If [p,V0]=0 and V0 is nonzero, Z_u=p^(-1)V0 is a constant nonscalar
Hermitian matrix. Its two eigenlines reduce S, and the endpoints of
(4) show that x commutes with its lift. Write S=S_0 direct-sum S_1
in this retained basis. Then x is the direct sum of p_i g_i for
faithful conditional densities g_i on the corresponding environment
supports and U is the direct sum of (V0)_ii g_i.

If [p,V0] is nonzero, take p=diag(a,b), a != b, and V0 matrices in this
basis. The only u-dependent entries of Z_u are
    (Z_u)_01=(V0)_01/(a+u(b-a)),
    (Z_u)_10=(V0)_10/(b+u(a-b)).
Their two real simple poles are distinct and are outside [0,1].
Because (I-Pi)J(Z_u)Pi and Pi J(Z_u)(I-Pi) vanish on (0,1), their
rational continuations vanish. The residues at the poles imply
that S reduces both matrix-unit lifts. Invariance under the full
matrix algebra on C^2 then gives S=F tensor C^2 for a subspace
F of E. In (4), the residue at u=-a/(b-a) gives
    b x J(E_01) = a J(E_01) x.
On the two retained blocks this forces x_10=0 and b x_00=a x_11.
Hermiticity forces x_01=0 as well. Thus x=g tensor p and (4) gives
U=g tensor V0 for one faithful environment density g on F.

Conversely all listed directions are null directions. In the
commuting case x+rU merely reweights the two normalized g_i blocks.
In the noncommuting case x+rU=g tensor (p+rV0). In both cases, for
sufficiently small real r with positivity, the entropy difference
D(x+rU||x)-D(p+rV0||p) is exactly zero by the scalar direct-sum or
product chain rule. This also proves that every Hessian zero direction
integrates to an affine line of exact equality.

2. Faithful strictness and the precise coexistence condition

At a faithful maximizer x of the displayed pressure at fixed t the
trace-zero gradient vanishes, giving
    K(t)=log x-T*(log p)+V(t) I_S.
Indeed the derivative constants of the two entropy terms cancel
because T preserves trace. Taking trace against x gives V(t).
Substituting this identity into the objective gap gives, for every
supported y, including singular y,
    V(t)-[Tr y K(t)+S(y)-S(Ty)]
      =D(y||x)-D(Ty||p).                                    (5)
Thus a nonzero Hessian kernel at a faithful optimizer gives another
optimizer by Part 1 and (5). If another optimizer y exists, concavity
makes the segment from x to y maximizing, so the faithful endpoint x
has a nonzero Hessian kernel in direction y-x. A faithful unique
optimizer therefore has a strictly positive Hessian of the cost
on trace-zero Hermitians. The finite-dimensional real-analytic
implicit function theorem on the stationary equations gives a local
analytic branch. It remains faithful locally and is a global
maximizer by concavity, with uniqueness by the same positive Hessian
argument. This proves the local analyticity claim.

If any optimizer is singular, Theorem 1278.1 gives a reducing retained
line, K(t) block-diagonal, and the corresponding sector pressure
dominating the other. Its strict dominance case yields the unique
optimizer, so coexistence in that case requires a tie. Otherwise take
a faithful optimizer and a nonzero kernel direction. Part 1 and (5)
show that in a retained basis reducing S, the optimizer has diagonal
conditional blocks p_i g_i. In this basis the stationary equation
makes K(t) block-diagonal with each block log g_i+V(t) I. This holds
also in the product case of Part 1 by choosing any retained basis
diagonalizing p. Thus the two sector Gibbs pressures tie. Conversely
any such tie gives two distinct pure-marginal Gibbs optimizers by
Theorem 1278.1.

For each t let M_t be the compact set of optimizers. The left and right
derivatives of V are min and max, respectively, of Tr x H for x in M_t.
One can see this by bounding the relevant difference quotients with
the affine value at any optimizer at t, and then using a convergent
subsequence of optimizers at nearby tilts to get the reverse bound.
V is finite convex, so its distributional curvature has point mass
V'_+(t)-V'_-(t). In the tie case with distinct conditional
environment densities (extended to the same E), the optimizers
are exactly the diagonal Gibbs mixtures by Theorem 1278.1.
The atom is then the absolute difference of the two conditional
slope expectations. In the common conditional density case the
optimizers are the products g tensor q with arbitrary retained q.
The slope range is the eigenvalue range of the actual Hermitian
2-by-2 matrix Tr_E[(g tensor I_2) H], using the product support.
Both atom formulas are direct consequences of the exact maximizing
set and refer to the fixed original H, even if H has off-diagonal
retained blocks.

3. Finitely many intervals and atoms

The retained matrices A whose lift commutes with Pi form a unital
*-subalgebra of M_2. If it is scalar, there is no reducing retained
line. Part 2 and Theorem 1278.1 then give a faithful unique optimizer
at every tilt. If the algebra is proper and nonscalar, it is
diagonal in one fixed retained basis. There is one sector splitting
up to exchange. The cross-block entry K_01(t) of the affine pencil
either vanishes at at most one t or is identically zero.
In the first case only that tilt can be exceptional. In the second
case V is the maximum of the two fixed-axis sector functions
    log Tr exp(K_ii(t)).
Each is analytic on the entire real line. Their difference is
identically zero or has only finitely many zeros on a compact tilt
interval, because it extends analytically to an open neighborhood
of the interval. In the identity case V equals either analytic
function. This covers the proper-algebra case.

For the full algebra, S=F tensor C^2. Decompose the pencil uniquely as
    K(t)=A(t) tensor I + sum_j B_j(t) tensor sigma_j,
where sigma_j are the three Pauli matrices and A,B_j are affine
Hermitian environment matrices on F. A reducing retained axis for
K(t) exists precisely when the real span of B_1(t),B_2(t),B_3(t)
has dimension at most one. To verify this, diagonalize the retained
axis in question. Commutation with the lifted axis is equivalent
to vanishing of the two perpendicular Pauli coefficients. The
converse chooses the common one-dimensional real retained
coefficient. In a fixed basis for the real Hermitian environment
space, the columns B_j(t) are a real affine matrix pencil. If a
2-by-2 minor is not identically zero, it is a polynomial of degree
at most two. Its real roots contain every reducible tilt, proving
the two-exception bound.

If all these minors vanish identically, write the pencil as M0+t M1.
Each of M0 and M1 has rank at most one. The latter follows by taking
the coefficient of t^2 in the minors. For nonzero rank-one matrices,
write M0=b0 u0^T and M1=b1 u1^T. If both left factors and both right
factors were linearly independent, M0+t M1 would have rank two for
every nonzero t. Thus either the retained axis is fixed, or all
environment coefficients are multiples of one fixed Hermitian B.
Zero coefficient pencils are included by taking any fixed axis.
In the fixed-axis case the preceding two analytic sector functions
give V. In the remaining case
    K(t)=A(t) tensor I+B tensor ((u+t v) dot Pauli)
with u,v linearly independent. The two sector pressure functions
are log Tr exp(A(t)+||u+t v|| B) and
log Tr exp(A(t)-||u+t v|| B). Since u+t v never vanishes, both
functions are analytic on the entire real line. Their maximum
again has finitely many possible crossings on any compact interval,
unless they coincide identically, in which case V is analytic.
This proves the asserted interval decomposition.

The distributional second derivative of a finite convex function
is a locally finite positive measure. On every open interval of
analyticity it has the analytic density V''(t). On a compact tilt
interval all possible remaining support consists of finitely many
points, hence any remaining measure there is atomic and its weights
are the slope jumps from Part 2. This excludes a singular continuous
component for each fixed physical pencil.

Use in the integrated bound. Data processing gives V(0)=0.
Every optimizer at zero saturates relative-entropy data processing
and is ordinarily recovered by Petz's equality theorem, so all
its slopes vanish. Consequently for t>=0
    V(t) = integral_0^t (t-s) V''(s) ds
         + sum_(a in (0,t)) (t-a) [V'_+(a)-V'_-(a)],
with the density on the analytic intervals and the usual improper
integrals at endpoints. The two pieces are nonnegative and finite
for each fixed input. This decomposes the actual zero-penalty
pressure without a uniform Hessian bound or an assumption excluding
coexistence. A bound by 3 t^2/2 on this integral and atom sum, uniform
over references and environments, remains the coefficient-six problem.

Source relation. The optimizer and boundary tests are those of Theory
XXIV §§1276–1280. The two-qubit example in §1297 already exhibits an
atom. The new steps are the exact qubit classification of Hessian
null directions via (2)–(4), its implication for faithful
coexistence, and the finite analytic decomposition of the whole
optimized pressure for each fixed affine pencil.
```

$\square$

## 1300. Retained modular frequencies and curvature at arbitrary finite rank

**theorem 1300.1 (supported frequency equality and pressure curvature).** For a finite CPTP map and a faithful source on its actual support, the conditional BKM Hessian vanishes in a direction exactly when ordinary Petz recovers the entire affine state interval in that direction. In the actual Stinespring representation, this is equivalent to the supported modular intertwining and tangent identity below. Every fixed finite physical ordinary Petz pressure has finitely many twice continuously differentiable intervals and finitely many curvature atoms. At a unique faithful optimizer the pressure is locally real analytic.

**Proof.**

```text
BKM NULL DIRECTIONS AND AFFINE SUFFICIENCY AT EVERY FINITE RETAINED RANK

This note uses the physical fixed-reference pressure in Theory XXIV
Sections 1276–1297 at edff1d53e830ae00a4143ec25628b0df0301b84a. All
operators below use actual supports. The theorem concerns ordinary
Petz recovery for the same channel and same reference.

1. Exact Hessian kernel for an arbitrary finite CPTP map

Let N be a finite CPTP map and x a faithful density on its actual
input support, with p=Nx faithful on its output support. Let U be a
trace-zero Hermitian tangent on the input support, and V=NU. The
following are equivalent.
  (i) D^2[-S+S composed with N]_x(U,U)=0.
 (ii) For every real r for which x+rU is a state on the support,
      D(x+rU||x)-D(p+rV||p)=0.
(iii) For at least one nonzero such r the loss in (ii) is zero.

In particular the kernel integrates to an actual affine sufficient
fiber, including the endpoints of its positive interval. There are
no higher-order restoring terms in these null directions. It is
also equivalent to U=R_x(V), where R_x is the ordinary Petz map
of (N,x), and it has the following frequency characterization.

Use a Stinespring isometry to identify the support with S in the
environment tensor the retained Hilbert space. The output is T, the
partial trace restricted to S. Let Pi denote projection onto S
and J(Y)=I_E tensor Y. Put A=p^(-1/2) V p^(-1/2) and use the distinct
positive eigenvalue ratios lambda of p. Write
       A_lambda=sum_(p_i/p_j=lambda) E_i A E_j,
where E_i are the spectral projections on distinct eigenvalues.
Then (i) holds exactly when all J(A_lambda) reduce S,
       x J(A_lambda)=lambda J(A_lambda) x,
and
       U=sqrt(x) J(A) sqrt(x).                              (1)
All these are ambient identities after zero extension. In
particular the retained algebra generated by A_lambda is invariant
under the p modular conjugations and its lift is intertwined with
the x modular conjugations on S.

Proof. Stinespring preserves the two entropies, their marginal
expressions, and the tangent Hessians. The isometry also conjugates
the actual Petz map to the supported partial-trace Petz map. This
follows from its defining sandwich formula using the same p
and the compressed adjoint T*(Y)=Pi J(Y) Pi. Thus it suffices to
prove the partial-trace statement.

For a positive matrix B write C_B(u)=(1-u)L_B+uR_B on the complex
Hilbert-Schmidt space, with u in [0,1] and the usual left and right
multiplications. By integrating the scalar reciprocal on each
eigenvalue pair, Dlog_B=integral C_B(u)^(-1) du. Put
Z_u=C_p(u)^(-1)V. The integrand of the Hessian difference has
the exact positive-square decomposition
  <U,C_x(u)^(-1)U>-<V,C_p(u)^(-1)V>
  =||C_x(u)^(-1/2)[U-C_x(u)T*Z_u]||_2^2
    +(1-u)||(I-Pi)J(Z_u)* sqrt(x)||_2^2
    +u||(I-Pi)J(Z_u) sqrt(x)||_2^2.                        (2)
For the square completion the retained defect that remains is
<Z_u,(C_p(u)-T C_x(u)T*) Z_u>. The compressed left quadratic form is
Tr x T*(Z_u) T*(Z_u)*, and its difference from Tr p Z_u Z_u*
is the first support square. The right form interchanges the two
operators and gives the second. This proves (2).

At Hessian equality all squares vanish at every 0<u<1 by
continuity. Faithful x on S gives reduction by J(Z_u). The
first square then gives the ambient identity
       U=(1-u)x J(Z_u)+u J(Z_u)x.                          (3)
In the p spectral decomposition
       Z_u=sum_lambda [sqrt(lambda)/((1-u)lambda+u)] A_lambda.
Each distinct lambda !=1 has one distinct simple pole at
u=lambda/(lambda-1), outside [0,1]. The two support off-diagonal
blocks of J(Z_u) vanish on (0,1) and are rational in u, so their
residues vanish. Thus J(A_lambda) reduces S for lambda !=1.
Subtracting these terms shows the same for lambda=1.
At each such pole the residue of (3) gives
x J(A_lambda)=lambda J(A_lambda)x. Indeed the two coefficients
1-u and u there are -1/(lambda-1) and lambda/(lambda-1).
For each lambda !=1 its contribution to (3) is consequently the
constant sqrt(lambda) J(A_lambda)x. The remaining lambda=1 term
has constant part x J(A_1) and linear part
J(A_1)x-x J(A_1), so this linear part vanishes. In an x eigenbasis
the same modular intertwining gives
sqrt(x) J(A_lambda)=sqrt(lambda) J(A_lambda) sqrt(x) on S.
Summing in (3) now yields (1). If the frequency conditions and
(1) hold, this computation reverses to make all three squares
zero. For the generated unital star-algebra, modular conjugation
preserves each generator up to its scalar phase and respects
both products and adjoints. Thus the generator intertwining
proves the algebra statement.

Equation (1) is exactly U=R_x(V). For any feasible r we get
R_x(p+rV)=x+rU and R_x(p)=x. Data processing in both directions
proves (ii), also for a singular endpoint. Conversely loss zero
at a nonzero r gives x+rU=R_x(p+rV) by ordinary Petz equality,
whence U=R_x(V). This yields zero loss on the whole positive
interval and hence zero second derivative at the faithful
base point. Nonzero feasible r always exist locally at that
point. This proves all equivalences without a lower bound on
positive eigenvalues uniform over the family.

2. Optimizer strictness and integrated curvature at higher ranks

Keep any fixed finite supported reference sigma, any fixed
Hermitian physical H=W-N*R_sigma*(W), and the pressure
   V(t)=max_x [t Tr xH-D(x||sigma)+D(Nx||N sigma)]
over states on that support. At a faithful optimizer x, its
stationary equation makes the exact objective gap to y equal to
D(y||x)-D(Ny||Nx). This follows by subtracting the logarithmic
Euler equation from the objective and using trace preservation.
The cost is convex because it is -S(x)+S(Nx) plus an affine term,
and negative conditional entropy is convex after Stinespring.

At a faithful optimizer, the source Hessian is positive
definite on the real trace-zero Hermitian space exactly when x
is the unique optimizer. In one direction a nonzero null
direction integrates by Part 1 to other optima and even identifies
their ordinary sufficiency. In the other direction the segment
to any other optimizer consists of optimizers, so its tangent
has zero Hessian at x. The positive Hessian and real-analytic
stationary equation then give a real-analytic optimizer and
value near each unique faithful optimizer. The neighboring
stationary points stay faithful and are global optimizers by
concavity. Their positive Hessian ensures uniqueness as above.

In addition V is piecewise C^2 on finitely many real intervals
for every fixed finite physical pencil, at any retained rank.
To see this, work over the real exponential ordered field
R_exp and regard all fixed matrix entries as real parameters.
Positive semidefiniteness and trace one are semialgebraic.
The eigenvalue relation is semialgebraic via unitary
diagonalization in real and imaginary coordinates. An entropy
term is definable since each scalar summand -u log u for u>0
is definable as the inverse of exp there, and has the definable
value zero at u=0. The reference-log terms are fixed linear
functionals on the two supports. The graph of the maximum is
definable by an attained-state existential quantifier and
an upper-bound universal quantifier over the compact state
domain. Wilkie's o-minimality theorem for R_exp and the C^2
cell decomposition of o-minimal expansions of real closed
fields therefore give the claimed finite partition.
There is also a uniform finite bound on the number of exceptional
points when the actual input and output dimensions are fixed. Regard
channel, reference and witness entries as parameters. The same graph
description holds in this definable family: complete positivity and
trace preservation are semialgebraic through the Choi matrix, and the
reference logarithms are definable by spectral decomposition on the
positive eigenvalues. The set of (parameter, t) for which the individual
pressure is not locally C^2 is definable by expressing existence and
continuity of the first two derivatives with real quantifiers. Its
fibers are finite by the preceding cell decomposition, so o-minimal
uniform finiteness bounds their cardinality. This gives an existence
bound at fixed dimensions. An explicit numerical bound and a bound
valid over unbounded dimensions remain open in this argument.

A finite convex function has a locally finite positive second
derivative measure. Away from the finite exceptional set it has
density V'' by the C^2 property. Its remaining mass consists of
atoms, which are exactly the right minus left slopes. Those slopes
are the maximum and minimum, respectively, of Tr xH over the
compact maximizing set. This follows from testing optimizers in
the affine tilt and extracting convergent subsequences, so it
also covers singular optimizer branches. Data processing and its
ordinary Petz equality case at t=0 give V(0)=V'_+(0)=0. Thus, at
any t>0, the pressure is the integral of (t-s)V''(s) on the open
pieces of (0,t) plus the sum of (t-a)[V'_+(a)-V'_-(a)] over the
exceptional points a in (0,t). This is an exact integrated form,
including at retained rank three. It leaves the uniform numerical
coefficient bound open.

Standard external inputs in Part 2 are A. J. Wilkie, Model
completeness results for expansions of the ordered field of real
numbers by restricted Pfaffian functions and the exponential
function, J. Amer. Math. Soc. 9 (1996), 1051–1094, and the
o-minimal C^p cell decomposition theorem as in L. van den Dries,
Tame Topology and O-minimal Structures, Cambridge University
Press, 1998. For Part 1, the equivalence of regular Fisher metric equality and Petz
recovery is known. Li Gao, Haojian Li, Iman Marvian and Cambyse Rouzé,
Sufficient statistic and recoverability via Quantum Fisher Information
metrics, arXiv:2302.02341v1, Theorem 4.6 (and Section 5 for the BKM
metric), prove the general equivalence including the rotated maps.
https://arxiv.org/html/2302.02341v1#S4.Thmlemma6
The explicit supported frequency conditions above follow from the
finite partial-trace square decomposition. Their application to the
optimized pressure uses the actual tangent and actual Stinespring
support. Part 1 uses finite matrix identities and ordinary
relative-entropy data processing and Petz equality.
```

$\square$

## 1301. The sufficient fiber and its KMS dynamics

**theorem 1301.1 (Petz sufficiency algebra and KMS relaxation).** For the same source and channel, the sufficient fiber is parameterized by the positive normalized part of the actual retained modular algebra below. The centered self-adjoint part parameterizes the Hessian kernel. The induced retained Petz composition converges in powers to a modular conditional expectation. Its associated continuous semigroup satisfies KMS detailed balance and the sharp transverse spectral rate computed below. That rate can tend to zero even with fixed positive spectral floors.

**Proof.**

```text
THE ORDINARY PETZ SUFFICIENCY ALGEBRA AND ITS KMS-REVERSIBLE SEMIGROUP

Use the actual Stinespring space, compression and faithful states x,p
from the arbitrary-rank frequency theorem. For a matrix A on the
retained support let j(A)=Pi(I_E tensor A)Pi restricted to S. Define
J_x(B)=sqrt(x) B sqrt(x) and J_p(A)=sqrt(p) A sqrt(p). Consider the
retained completely positive map

                      E(A) = J_p^(-1) T J_x j(A).

It is unital, since T(x)=p, and preserves the p expectation since
Tr p E(A)=Tr T J_x j(A)=Tr x j(A)=Tr p A. Its fixed algebra is exactly

M_x = { A : for every real t, the lift of A_t reduces S and
        x^(it) j(A) x^(-it) = j(A_t), where A_t=p^(it) A p^(-it) }.

Here x^(it) acts on the actual input support. This is a unital
star-algebra because the restriction j is a star-homomorphism on
support-reducing matrices. The criterion is equivalent to the stated
frequency conditions for every eigenvalue ratio of p. Indeed the
functions exp(it log lambda) for distinct ratios are linearly
independent, by differentiation at zero and a Vandermonde matrix.
This shows that reduction and modular intertwining hold frequency by
frequency, including the constant frequency.

For A in M_x, the frequency argument gives
J_x j(A_lambda)=sqrt(lambda)(I_E tensor A_lambda)x
after extension by zero. Taking the physical marginal gives
sqrt(lambda) A_lambda p = J_p(A_lambda). Thus E(A)=A.
Conversely, take a self-adjoint fixed A and subtract its p expectation
times I. Put V=J_p(A) and U=J_x j(A) for the centered A. Then U,V
are trace-zero and T(U)=V, U=R_x(V). The arbitrary-rank exact
Hessian-kernel theorem gives the frequency conditions. Restoring the
scalar brings back the same criterion. Every fixed matrix is a
complex combination of fixed self-adjoint matrices, because E is CP.

Consequently the complete sufficient fiber of x, namely the states y
on S with D(y||x)-D(Ty||p)=0, is

             { J_x j(A) : A in M_x, A>=0, Tr p A=1 }.

Indeed ordinary Petz sufficiency gives y=R_x(Ty), so A=J_p^(-1)(Ty)
is positive normalized and fixed. The converse follows from the
same identities and recovery of the pair. The ambient input
projection is retained in each formula. At a faithful pressure
optimizer this is exactly its complete maximizing set. The
Hessian nullity at any faithful x is dim_C(M_x)-1, using the real
self-adjoint centered part of the same algebra. The correspondence
between that part and tangent vectors is injective since applying
T recovers J_p(A). The fiber description also covers singular
points in its affine slice.

Use the nondegenerate KMS inner products
(A,B)_p=Tr A* J_p(B) and (C,D)_x=Tr C* J_x(D). The identity

                      (A,E(B))_p = (j(A),j(B))_x

makes E self-adjoint and nonnegative on the KMS Hilbert space.
A unital CP map is contractive in operator norm, hence all its real
eigenvalues lie in [0,1]. Thus E^n converges to the KMS orthogonal
projection P onto M_x. P is unital CP and p-preserving by passage
to the limit. For any A in its range both equalities
P(A*A)=P(A)*P(A) and P(AA*)=P(A)P(A)* hold. The multiplicative
domain of P therefore makes P bimodular over M_x, so P is a
p-preserving conditional expectation. The range M_x is invariant
under the retained modular conjugations. Those conjugations are
unitary in the KMS inner product. Their invariance of M_x and its
orthogonal complement implies that P commutes with them.

The same physical channel defines the unital CP semigroup
P_t=exp(t(E-I)), because P_t=e^(-t) sum_n t^n E^n/n! is a convex
mixture of unital CP maps. It preserves p and obeys KMS detailed
balance by the KMS Gram identity. If M_x is proper, let lambda_*
be the largest eigenvalue of E on its KMS orthogonal complement.
For every A and t>=0 the exact operator norm estimate is

         ||P_t(A)-P(A)||_p <= exp[-t(1-lambda_*)]||A-P(A)||_p.

It follows by diagonalization, and a lambda_* eigenmatrix attains
equality. A Hermitian attaining eigenmatrix exists: the complement
is star invariant and E preserves adjoints. If M_x is the whole
algebra then P_t=P=I for every t. This establishes an instance-wise
relaxation rate on the modes transverse to the actual Fisher
zero directions. It makes no uniform spectral-gap claim across
references or channel dimensions.

The exact recoverability equivalence is credited to Gao, Li, Marvian
and Rouzé as in the preceding theorem. The CP multiplicative-domain
argument and KMS Gram calculation are standard operator-algebra inputs.
The construction here uses the same physical tangent, Petz channel
and optimum to exhibit the sufficiency algebra, expectation and
KMS-reversible dynamics on the actual retained support.

A sharp vanishing-gap family with fixed positive spectra bounds

Set E=R=C^2, retain the second qubit by partial trace, and let
x_r=(I+r X_E tensor X_R)/4 for 0<r<=1/2, where X is Pauli X.
The actual p is I/2, and lambda_min(x_r) >= 1/8. With
a=(sqrt(1+r)+sqrt(1-r))/2 and b=(sqrt(1+r)-sqrt(1-r))/2,
sqrt(x_r)=(a I+b X_E tensor X_R)/2. The cross terms vanish in
the environment trace. Therefore the actual channel of this theorem is

                       E_r(A)=a^2 A+b^2 X_R A X_R.

The fixed algebra is span(I,X_R). The other Pauli axes give the two
transverse eigenvalues a^2-b^2=sqrt(1-r^2), so the sharp continuous
relaxation gap is 1-sqrt(1-r^2) ~ r^2/2. Both spectral floors and
Hilbert dimensions are fixed. The gap tends to zero as the state
approaches the product x_0 where the sufficiency algebra expands to
the full retained algebra. Thus even in dimension two positive floors
alone give no uniform transverse mixing rate for this construction.
```

$\square$

## 1302. Sources and scope of the curvature results

Sections 1276, 1278, 1280, and 1297 supply the physical pressure, boundary optimizer test, and coexistence example. Section 1300 uses the finite-dimensional recovery equivalence of Gao, Li, Marvian and Rouzé and the o-minimality of the real exponential field due to Wilkie as credited in its proof. The spectral decomposition in §§1299–1301 concerns each fixed physical instance. The uniform coefficient-six bound and uniform estimates on the sizes of the atoms remain open.

## 追加锚（本行以下为增补区）

## 1303. The boundary layer of a physical ordinary Petz pressure

**theorem 1303.1 (nonuniform initial BKM susceptibility).** For the two-qubit partial trace and the faithful product reference specified below, let $V_{q,\varepsilon}$ be the actual ordinary Petz pressure with penalty $\varepsilon>0$. At each fixed $0<q<1/2$, tilts of size $\sqrt{\varepsilon}$ have the rescaled pressure and susceptibility limits below. The fourth derivative at zero diverges as $\varepsilon^{-1}$, and uniform quadratic Taylor control by the initial susceptibility fails while the reference, optimizer and retained eigenvalues stay uniformly positive. With an explicit collapsing sequence of retained spectra the optimized pressure converges to $\log\cosh t$ even though its initial susceptibility tends to zero. On each bounded positive tilt interval the susceptibility converges in $L^1$, and the integrated marginal feedback tends to zero.

**Proof.**

```text
AN EXACT BOUNDARY LAYER IN THE ACTUAL ORDINARY PETZ PRESSURE
12 December 2026. Ordinary finite-dimensional mathematics; not Lean verified.

Result and scope
----------------
This gives an exact pressure reduction and a rigorous obstruction to a
specific integrated-BKM proof strategy. On ONE FIXED faithful two-qubit
reference, optimized pressure has a sqrt(epsilon) tilt layer. Its rescaled
profile is an explicit strictly concave scalar maximization, with exact
limiting direct and marginal-feedback susceptibilities. The fourth tilt
derivative at zero diverges like 1/epsilon. There is no uniform quadratic
Taylor remainder o(t^2), even with fixed positive spectral floors on the
reference, the actual optimizing sources, and their actual marginals.

With collapsing retained spectra the same physical family also disproves
every penalty- and spectrum-independent multiplicative bound of integrated
susceptibility by its initial value, even in joint dimension FOUR. Its
pressure tends to log cosh(t), while its initial susceptibility tends to
zero. The integrated marginal-feedback term tends to zero: the finite
pressure is carried by the changing DIRECT joint BKM covariance. The whole
susceptibility converges in L1 on bounded positive tilt intervals; there
are no limiting atoms in this example.

This is not a counterexample to C(2)=6. This entire family satisfies the
stronger physical inequality e^2 <= 2 Delta. Neither the initial Taylor
bound nor the multiplicative comparison disproved here is asserted to be
necessary for six. The result isolates an additional obstruction to using
the initial/tangent susceptibility as a uniform nonlocal majorant. It does
not invalidate a proof that controls the changing covariance and all switch
atoms by some other method.

1. Sources inspected, pin, and comparison
---------------------------------------
Read-only source checkout:
  /Users/macstudio/omega/trureturing-source-theories
Verified HEAD:
  edff1d53e830ae00a4143ec25628b0df0301b84a
Source family:
  docs/develop/theory/ORDINARY_PETZ*.md
The focused searches and source hashes are recorded in source-check.json.
Detailed antecedents read:
  Base 2--4, 8, 35--36;
  I 80.1; IV 317.1--317.2;
  XXIV 1276--1277, 1280, 1292, 1297--1298.
Also read the task's susceptibility-obstruction.txt in
  dec12-native-obstructions/petz/.

XXIV 1276 already proves the attained penalized pressure, its unique
faithful optimizer, and exact coefficient equivalence with the ordinary
Petz loss. Base 35 already gives the centered physical witness and Gibbs
identities. XXIV 1297 already gives inverse-penalty SECOND-derivative
divergence at an interior classical sector switch, including a positive
atom. Those facts are not claimed as new here. The contribution here is
the exact sqrt(epsilon) profile at zero tilt, the explicit fourth-derivative
law and source-floor uniformity, and the integrated DIRECT-covariance
transport obstruction, with vanishing total feedback and no limiting atom.
Product-reference coefficient two and elementary log-cosh bounds are
antecedents used in the proof, not a new global coefficient theorem.
This is a scoped comparison with the inspected repository, not a claim of
external literature priority. No independent admission/audit is claimed.

2. One physical channel, reference, witness, and true loss
---------------------------------------------------------
Use retained R=C^2, environment E=C^2, factor order R tensor E, and
  T = Tr_E,
  Q_q = diag(1-q,q),               0<q<1/2,
  sigma_q = Q_q tensor I_E/2,
  Z = diag(1,-1),   X = [[0,1],[1,0]],
  W = X_R tensor Z_E.
T is CPTP (Kraus I_R tensor <j|, j=0,1). All references are faithful.
W^2=I and Pi=(I+W)/2 is a genuine joint projection. For THIS reference
the ordinary Petz map and its adjoint are exactly
  R_q(P) = P tensor I_E/2,
  R_q^*(W) = 0.
These follow by multiplying sqrt(sigma_q) around
Q_q^(-1/2) P Q_q^(-1/2) tensor I_E, and by tracing Z_E, respectively.
Consequently the centered physical field is H=W-T^*R_q^*W=W.

For EVERY joint density x, always use its actual P_x=T x. Expansion of
the product logarithms gives the exact entropy chain identity
  D(x||sigma_q) = D(x||P_x tensor I/2) + D(P_x||Q_q).
This includes singular sources: positivity confines x to supp P_x tensor E.
Thus the actual ordinary-Petz loss and error are
  Delta_x = D(x||P_x tensor I/2),
  e_x = ||x-P_x tensor I/2||_1,
and Pinsker gives e_x^2 <= 2 Delta_x, on every source in this family.
No recovery map, reference or marginal has been substituted.

Put a=1+epsilon, epsilon>0, and define the actual source-optimized pressure
  V_(q,epsilon)(t)
    = max_x { t Tr xH - a Delta_x - epsilon D(P_x||Q_q) }.       (1)
Equivalently its penalty is a D(x||sigma_q)-D(P_x||Q_q), exactly as in
XXIV 1276. That theorem gives a unique faithful maximizer Gamma(t).
Alternatively, conditional entropy concavity makes Delta convex, epsilon
D(x||sigma_q) is strictly convex, and the s log s entropy gain from mixing
any singular proposed maximizer with sigma_q forces the maximum interior.
Stationarity and positive entropy Hessian give analytic dependence on t
for each epsilon>0. V(0)=V'(0)=0 and Gamma(0)=sigma_q.

3. Exact scalar reduction, including the actual residual sign
------------------------------------------------------------
Set
  b = (1/2)log((1-q)/q),   z_q=tanh b=1-2q,
  I(z)=[(1+z)log(1+z)+(1-z)log(1-z)]/2,   -1<=z<=1,
  m(z)=z/atanh z,   m(0)=1, m(1)=m(-1)=0,
  d_q(z)=I(z)+log cosh b-bz = D((I+zZ)/2 || Q_q).
As usual 0 log 0=0.

The unique optimizer has EXACTLY the form
  Gamma = [I + z Z_R tensor I_E + u H]/4,    r=sqrt(z^2+u^2)<1.  (2)
For t>0, z>0 and u>0. Its actual marginal, return, error and loss are
  P = (I+zZ)/2,        R_q(P)=P tensor I/2,
  Gamma-R_q(P)=uH/4,   e=u,
  Delta=I(r)-I(z).                                            (3)
In particular W is the completed SIGN OF THE ACTUAL RESIDUAL at every
positive tilt, not just an auxiliary contraction.

Proof of the reduction. Environmental Z-dephasing preserves T and H and
decreases D(x||sigma_q), so it fixes the unique optimizer. Conjugation by
Z_R tensor X_E fixes the objective, hence pairs its two environmental
blocks by retained Z-conjugation, with equal traces. Such a state has the
form [I+z Z_R+u X_R Z_E+v Y_R Z_E]/4. At fixed z,u the objective strictly
decreases with nonzero v, because I(sqrt(z^2+u^2+v^2)) increases with |v|.
Thus v=0. The entropy of (2) is log 2 plus the qubit entropy log 2-I(r),
and the entropy of P is log 2-I(z); this proves (3). The maximizing value
therefore is exactly
  V(t)=max_(z^2+u^2<=1)
        { tu-a[I(sqrt(z^2+u^2))-I(z)]-epsilon d_q(z) }.         (4)
The t u term and symmetry give u>0 at an interior optimum when t>0.
Changing z to -z preserves the other terms and favors z>=0, since b>0;
the z derivative at zero is epsilon b>0, so z>0.

For a practical ONE-VARIABLE exact evaluation, put h=t/a and find v from
  R=sqrt(v^2+h^2),
  z=v tanh R/R,
  a v-atanh z-epsilon b=0.                                   (5)
Then u=h tanh R/R and
  V(t)=a log cosh R-log cosh(atanh z)-epsilon log cosh b.       (6)
These equations follow either by differentiating (4), or by exponentiating
the actual self-consistent Gibbs generator: Z_R and H anticommute and
square to I. They use the actual P, not an assigned auxiliary state.

There is exactly one root in (0,b) for t>0. Indeed, if
  g(v,h)=log cosh sqrt(v^2+h^2),
then z=g_v and g_vv=K_Gamma(Z_R,Z_R)<=1-z^2 by the arithmetic bound on
BKM covariance. Hence the derivative of the left side of (5) is
  a-g_vv/(1-z^2) >= epsilon>0.
Its value at v=0 is -epsilon b. At v=b, z<tanh b since tanh R/R is strictly
decreasing and R>b, so its value is b-atanh z>0. At t=0 the root is v=b.

This proves an epsilon-independent spectral floor on the actual sources
for any FIXED q and 0<=t<=T_0:
  lambda_min(Gamma(t)) >= [1-tanh sqrt(b^2+T_0^2)]/4 >0,
  lambda_min(P(t)) >= q>0.                                  (7)
Thus the fixed-q nonuniformity proved below cannot be attributed to
collapsing source, retained or reference eigenvalues.

4. A global nonlocal pressure sandwich
--------------------------------------
For every q,epsilon,t>=0 one has
  a log cosh(t/a)-epsilon log cosh b
    <= V(t) <= a log cosh(t/a) <= t^2/(2a).                  (8)
One may replace the lower bound by its maximum with zero.

For the upper bound fix an arbitrary source x and its actual P. The Gibbs
variational principle, then Golden--Thompson, give
  t Tr xH-a D(x||P tensor I/2)
   <= a log Tr exp(log(P tensor I/2)+(t/a)H)
   <= a log Tr [(P tensor I/2) exp((t/a)H)]
   = a log cosh(t/a).
The last identity uses H^2=I and Tr[(P tensor I/2)H]=0. Singular P follows
by replacing it with (1-delta)P+delta I/2 and passing to the limit on the
support of x. Subtract epsilon D(P||Q_q)>=0 and maximize.

For the lower bound use the genuine source
  x_h=exp(hH)/(4 cosh h),  h=t/a,  T x_h=I/2.
Its conditional loss is h tanh h-log cosh h, and its retained entropy is
D(I/2||Q_q)=log cosh b. Substitution in (1) proves the bound. Finally
(log cosh s)''=sech^2 s<=1 proves the quadratic upper bound.

5. Exact initial BKM susceptibility and fourth derivative
---------------------------------------------------------
Use the real centered BKM covariance K_rho, as defined in XXIV 1297.
At zero tilt the retained cross covariance K_sigma(H,T^*B) is zero for
EVERY retained Hermitian B, by the trace-zero environmental Z factor.
Its Schur correction is therefore exactly zero. Direct evaluation of
the logarithmic means of the eigenvalues of Q_q gives
  V''(0)=K_(sigma_q)(H,H)/a = m(z_q)/a
        = 2(1-2q)/(a log((1-q)/q)).                         (9)

There is also an exact divergent fourth Taylor coefficient. Let
  z_0=z_q, m_0=m(z_0), f(z)=1/m(z)=atanh z/z.
For EACH fixed epsilon>0, as t->0,
  V(t)=m_0 t^2/(2a) + c_4(q,epsilon)t^4+O_(q,epsilon)(t^6),
  c_4(q,epsilon)
   = (1-z_0^2)m'(z_0)^2/(8 a^2 epsilon)
       - m_0^4 f'(z_0)/(8 z_0 a^3).                       (10)
In particular epsilon V''''(0) -> 3(1-z_0^2)m'(z_0)^2>0
as epsilon->0, for every fixed q in (0,1/2).

To verify (10), uniformly near the fixed interior z_0,
  I(sqrt(z^2+u^2))-I(z)
    = f(z)u^2/2 + f'(z)u^4/(8z)+O(u^6).
At fixed z, its Legendre maximum in u is
  t^2 m(z)/(2a) - t^4 m(z)^4 f'(z)/(8z a^3)+O(t^6).
The maximizing z is
  z_0 + t^2 m'(z_0)/(2a epsilon d_q''(z_0))+O_(epsilon)(t^4),
where d_q''(z_0)=1/(1-z_0^2). Substitution gives (10).
All expansions are within the open disk and are justified by the analytic
implicit function theorem; their constants are not asserted uniform in
epsilon. The displayed positive 1/epsilon coefficient is precisely why
such uniformity fails.

6. Exact sqrt(epsilon) boundary layer at a fixed faithful reference
-----------------------------------------------------------------
Fix q in (0,1/2). For s>=0 define the explicit scalar value
  L_q(s)=max_(-1<=z<=1) { s^2 m(z)/2-d_q(z) }.              (11)
Then, at the actual pressure and its actual optimizers,
  V_(q,epsilon)(sqrt(epsilon)s)/epsilon -> L_q(s).          (12)
For s>0 there is a unique maximizing z_s in (0,z_q), characterized by
  (s^2/2)m'(z_s)-atanh z_s+b=0.                           (13)
Furthermore the actual source coordinates, loss and error satisfy
  z_(epsilon,s) -> z_s,
  u_(epsilon,s)/sqrt(epsilon) -> s m(z_s),
  Delta_(epsilon,s)/epsilon -> s^2 m(z_s)/2,
  e_(epsilon,s)^2/Delta_(epsilon,s) -> 2m(z_s) <=2.         (14)
All statements keep the same fixed sigma_q and ordinary recovery.

Proof. For |z|<1, f(|z|)=atanh(|z|)/|z| is increasing, so
  I(sqrt(z^2+u^2))-I(z) >= u^2/[2m(z)].
This follows by integrating its derivative with respect to u^2, namely
f(sqrt(z^2+u^2))/2. Hence (4), with t=sqrt(epsilon)s, gives
  V(t)/epsilon <= max_z {s^2 m(z)/(2a)-d_q(z)}.
The right side converges to (11) uniformly in z. At any fixed interior
z, test u=sqrt(epsilon)s m(z)/a; the Taylor expansion above makes the
lower limit equal to s^2m(z)/2-d_q(z). At endpoints (11) is negative,
whereas its value at z_q is positive for s>0, so interior tests suffice.
This proves (12).

Strict uniqueness and (13) follow from
  m''(z)=-2(atanh z-z)/[(1-z^2)^2(atanh z)^3]<0,
with m''(0)=-2/3, and d_q''(z)=1/(1-z^2)>0. The derivative of the
objective in (11) is b>0 at z=0 and negative at z=z_q for s>0.
The upper bound just proved forces every maximizing z in (4) to converge
to z_s. Actual source stationarity gives
  t=a u f(sqrt(z^2+u^2)),
so u<=t/a and then u/sqrt(epsilon)->s m(z_s). Expansion of Delta proves
the remaining claims in (14).

The convergence in (12) is locally C^2 in s. To justify differentiation,
write u=sqrt(epsilon)w in (4). On compact subsets around each limiting
interior optimizer the scaled objective is
  s w-w^2/[2m(z)]-d_q(z)+O(epsilon),
with its derivatives of any fixed finite order. Its w Hessian is -1/m(z);
after eliminating w, its z Hessian is
(s^2/2)m''(z)-d_q''(z)<0. Thus the full Hessian is negative definite.
Optimizer convergence and the implicit function theorem give the actual
optimizing branch and C^2 convergence, without a boundary assumption.
In particular
  V_(q,epsilon)''(sqrt(epsilon)s) -> L_q''(s),
  L_q''(s)=m(z_s)
       + s^2 m'(z_s)^2/[d_q''(z_s)-(s^2/2)m''(z_s)].         (15)
The first term is the limiting DIRECT joint BKM contribution, because
Gamma(sqrt(epsilon)s)->(I+z_s Z)/2 tensor I/2. The second term is exactly
the limiting nonnegative self-consistent retained Schur correction.
This identifies the actual pressure response, not just a scalar proxy.

For completeness the profile has the sharp expansions
  L_q(s)=m(z_q)s^2/2
        +(1-z_q^2)m'(z_q)^2 s^4/8+O(s^6),       s->0,
  z_s=3b/s^2+O(s^-4),
  L_q(s)=s^2/2-log cosh b+3b^2/(2s^2)+O(s^-4), s->infinity. (16)
The first is the implicit expansion of (13). For the second, strict
concavity forces z_s->0; (13), m'(z)=-2z/3+O(z^3), and
atanh z=z+O(z^3) first imply z_s=O(s^-2) and then the displayed rate.
Use m(z)=1-z^2/3+O(z^4) and I(z)=z^2/2+O(z^4) in (11) for its value.

7. No uniform initial Taylor estimate, even with all floors fixed
-----------------------------------------------------------------
Choose, for example, the SINGLE rational reference q=1/4, so
  m(z_q)=1/log 3<1.
Let t_j->0 and epsilon_j=t_j^4. From (8),
  V_(q,epsilon_j)(t_j)/t_j^2 ->1/2,
while by (9),
  V_(q,epsilon_j)''(0)/2 ->1/(2 log 3)<1/2.                 (17)
Thus there is NO function omega(t)->0 for which
  V_(q,epsilon)(t)
    <= (1/2)V_(q,epsilon)''(0)t^2+omega(t)t^2              (18)
holds for every 0<epsilon<1 and all sufficiently small positive t.
In particular there is no such remainder C t^(2+alpha), alpha>0.
Nor is there a penalty-uniform modulus of continuity of V'' at zero:
integrating such a modulus twice would imply (18). By (7), this failure
occurs with a common strictly positive lower eigenvalue bound for every
reference, actual source optimizer and actual marginal involved.

This is a failure of uniform local-to-nonlocal plumbing even for a fixed
physical reference. It is not caused by dropping a switch atom.

8. The integrated response and direct BKM transport
--------------------------------------------------
More generally let q_j in (0,1/2), epsilon_j->0, and suppose
  epsilon_j log cosh b_j ->0,
where b_j=(1/2)log((1-q_j)/q_j). Fixed q is included. Then on every bounded
tilt interval, (8) gives uniform convergence
  V_j(t) -> log cosh t.                                    (19)
For each t>0, the actual optimizing sources converge to
  Gamma_j(t) -> x_t=exp(tH)/(4 cosh t).                     (20)

Here is a direct proof of source convergence that does not exchange a
singular optimum with a formal Gibbs field. The objective in (4) converges
uniformly on its closed disk to
  tu-[I(sqrt(z^2+u^2))-I(z)],
since Delta<=log 2 and epsilon_j d_(q_j)(z) is uniformly small:
0<=d_q(z)<=log 2+log cosh b+b, and b<=log cosh b+log 2.
The limiting objective has a UNIQUE maximizer in that disk at
  z=0, u=tanh t.
Indeed for faithful P_z=(I+zZ)/2 the intermediate Gibbs upper value is
  log cosh sqrt(c^2+t^2)-log cosh c, c=atanh z.
For c!=0,t>0 it is strictly less than log cosh t: the derivative of
v -> log cosh sqrt(v) is tanh sqrt(v)/(2sqrt(v)), strictly decreasing.
For z=+/-1 the feasible u is zero and the objective is zero. At z=0 the
unique Gibbs source is x_t. Compactness plus uniform convergence now
proves (20), also uniformly on closed tilt intervals separated from zero.

At the actual optimizer let
  A_j(t)=K_(Gamma_j(t))(H,H)/a_j,
  B_j(t)=V_j''(t)-A_j(t)>=0,                               (21)
where B_j is the genuine retained Schur correction of XXIV 1297. Then
  A_j(t)->sech^2 t for each t>0,   0<=A_j(t)<=1,
and for every fixed T_0>0,
  integral_0^T_0 B_j(t)dt ->0,
  integral_0^T_0 |V_j''(t)-sech^2 t|dt ->0.                 (22)
In particular the total susceptibility measures have no limiting atoms.

These terms can also be checked without invoking the general Schur formula.
Use the exact root (5), and put alpha=tanh R/R, beta=sech^2 R. The Hessian
of g(v,h)=log cosh R is
  g_hh=alpha v^2/R^2+beta h^2/R^2,
  g_vv=alpha h^2/R^2+beta v^2/R^2,
  g_hv=(beta-alpha)hv/R^2.
The retained Z gap is M=1-z^2-g_vv/a>0, since g_vv<=1-z^2. Differentiating
(5) in t gives v'=g_hv/(a^2 M), and V'=u=g_h. Therefore EXACTLY
  A=g_hh/a,        B=g_hv^2/(a^2 M).                       (21a)
These are the joint BKM covariance and its actual Z feedback: g is the
normalized joint log partition. Conjugation by Z_R tensor X_E makes the
retained X,Y cross covariance with H vanish and separates them from Z
in the retained Hessian. Thus (21a) omits no retained feedback mode.

Proof. BKM covariance is continuous near the faithful limit x_t and H
commutes with x_t, so its limit is the ordinary variance sech^2 t.
The upper bound A_j<=1 follows from K_rho(H,H)<=Var_rho(H)<=1.
Envelope differentiation gives V_j'(t)=Tr Gamma_j(t)H=u_j(t), so
  integral B_j = u_j(T_0)-integral A_j ->tanh T_0-tanh T_0=0
by (20) and dominated convergence. Nonnegativity and dominated convergence
for A_j also give the L1 claim. Consequently the actual integrated
curvature splits as
  integral_0^t (t-s) A_j(s)ds ->log cosh t,
  integral_0^t (t-s) B_j(s)ds ->0.                          (23)
There is no omitted singular mass in this argument; (22) controls the
whole nonnegative feedback measure, including any concentrating layers.
The positive atoms exhibited by the different XXIV 1297 family remain
part of the unrestricted problem and must still be included there.

For an explicit unbounded amplification choose
  q_n=1/(1+exp n),   b_n=n/2,   epsilon_n=n^-2.
Equations (9), (19) give, for EVERY fixed 0<t<=2/3,
  V_n''(0)=2 tanh(n/2)/[(1+n^-2)n] ->0,
  V_n(t)->log cosh t>0,
  2V_n(t)/[t^2 V_n''(0)] ~ n log cosh(t)/t^2 ->infinity.   (24)
Even at t_n=n^-1/4, (8) gives V_n(t_n)/t_n^2->1/2 while V_n''(0)->0.
Thus no finite constant depending just on the joint/retained dimensions
and the bounded tilt interval can bound the pressure by a multiple of
its initial BKM quadratic form, uniformly over the allowed penalties
and spectra. Equation (20) also shows at each fixed positive t that
  K_(Gamma_n(t))(H,H)/K_(sigma_(q_n))(H,H)
      ~ n sech^2(t)/2 ->infinity.
This happens for the exact self-consistent optimizers. Their stationarity
defect remains uniformly bounded:
  a_n(log Gamma_n-log sigma_(q_n))
     -T^*(log P_n-log Q_(q_n)) = tH-V_n(t)I,
whose norm is <=t+V_n(t)<=t+t^2/2. A bounded physical tilt or this bounded
self-consistent logarithmic defect therefore does not repair the failed
direct BKM comparison.

9. What this contributes to C(2)=6
----------------------------------
The six test is V_(sigma,W,epsilon)(t)<=3t^2/2 for ALL actual supported
references, projection signs and 0<=t<=2/3, with the physical definitions
of XXIV 1276. The example here is exactly inside that test and has the
stronger global upper bound t^2/(2a). Its actual optimizers and residual
signs, not freely assigned marginal states, are used in (9)--(24).

The new obstruction is precise: the already valid initial/tangent BKM
bound cannot be made into a global pressure bound by an epsilon-uniform
Taylor continuation, even at fixed faithful data. Allowing the retained
spectrum to collapse destroys even a dimension-only multiplicative
initial-covariance majorant. On this family the integrated retained
feedback disappears and the direct covariance carries the finite
pressure, so controlling only switches/Schur mass cannot fix that route.
The exact boundary-layer profile (11)--(16) is a checkable subfamily on
which a proposed integrated estimate can be tested.

Nothing here proves the unrestricted coefficient-six estimate, produces
an above-six score, rules out every possible integrated method, or proves
same-input environmental localization. All those quantifiers remain open.

10. Replay
----------
Run python3 -B replay.py in this directory. It uses SymPy for exact rational
physical checks and mpmath for high-precision scalar evaluations. The
numerical checks verify the pressure/objective identity, actual marginal
and return, susceptibility decomposition and finite boundary-layer
convergence on explicit parameters. They do not replace the universal
proofs or certify a numerical above-six witness. replay-output.json
preserves the actual finite results and assertion count.
```

$\square$

## 1304. Source and scope of the boundary layer

Sections 1276–1277 and 1297 give the actual pressure and its BKM Schur response. The example above evaluates their terms explicitly on a faithful product-reference family. The limiting susceptibility is the direct BKM covariance of the changing actual optimizer. Ordinary Petz recovery in this example satisfies the coefficient-two inequality, and the general coefficient-six problem remains open.

## 追加锚（本行以下为增补区）

## 1305. Complete entropy relaxation for the two-sector Petz composition

**theorem 1305.1 (complete Petz dephasing profile).** Take the actual two-qubit Petz composition in Theorem 1301.1. Across every finite quantum auxiliary system, its relative entropy to the joint fixed-point expectation has sharp uniform decay rate $2(1-\sqrt{1-r^2})$. The exact attenuated entropy is a positive even series with resolvent coefficients. The quartic and higher coefficients give a strict finite-contrast correction for every joint state with nonzero intersector coherence.

**Proof.**

```text
EXACT COMPLETE ENTROPY PROFILE FOR THE PETZ-INDUCED TWO-SECTOR RELAXATION

Source. Theory XXIV §1301 at fdd18786774cd911508d2fc8365ad83199965346
constructs E_r(A)=a^2 A+b^2 X A X for the actual two-qubit reference
x_r=(I+r X tensor X)/4, 0<r<=1/2, retained state p=I/2, and ordinary
Petz composition. Here a^2+b^2=1 and a^2-b^2=sqrt(1-r^2). The sharp
transverse KMS Hilbert-space relaxation rate is
gamma=1-sqrt(1-r^2). The same generator will be used on states, since
E_r is self-adjoint for the trace pairing. All auxiliary systems below
are arbitrary finite-dimensional quantum systems.

Theorem. Let X be a self-adjoint unitary with both signs present, put
J=X tensor I_aux on the physical system and auxiliary system, and let
P=(id+Ad_J)/2. For any joint density rho let A=P(rho), B=rho-A and
g(u)=D(A+uB||A) for |u|<=1. For gamma>0, under the generator gamma(P-id), the
actual semigroup gives rho_t=A+exp(-gamma t)B. For every j>=1 let

 C_(2j) = (1/(2j)) integral_0^infty
       Tr[((A+s I)^(-1/2) B (A+s I)^(-1/2))^(2j)] ds

with operators restricted to the support of A. Then

 g(u)=sum_(j>=1) C_(2j) u^(2j),                 (1)
 g(e^(-gamma t)) <= e^(-2 gamma t) g(1)
           -(e^(-2 gamma t)-e^(-4 gamma t)) [g(1)-C_2].    (2)

Equation (1) holds up to both singular endpoints. If B is nonzero, all
coefficients are strictly positive and at positive finite time the
top-order entropy ratio is strictly less than e^(-2 gamma t). The best
uniform complete rate in D(rho_t||P rho)<=exp(-alpha t)D(rho||P rho)
is alpha=2 gamma. On the exact Petz-induced semigroup in §1301 the
complete rate thus equals 2(1-sqrt(1-r^2)). It tends to zero as r^2
while the original reference and retained eigenvalues have the same
positive floors verified there. This adds the complete entropy rate and
a finite-contrast correction to the existing KMS quadratic norm rate.

Proof. The bounds 0<=rho<=2A give support containment for B, and the
support of A reduces J because A commutes with J. On that support A
is faithful. Since J B J=-B and A±B>=0, for s>0 the Hermitian matrix
K_s=(A+sI)^(-1/2) B (A+sI)^(-1/2) has norm strictly less than one. In
fact -A<=B<=A bounds it by the spectral norm of A(A+sI)^(-1).
For |u|<1, A+uB is positive definite on the support, and Tr B=0.
Differentiating the entropy twice using the log derivative gives

  g''(u)= integral_0^infty Tr[B(A+uB+sI)^(-1)
                              B(A+uB+sI)^(-1)] ds
        = integral_0^infty Tr[K_s^2(I+u K_s)^(-2)] ds.     (3)

The second identity uses conjugation by (A+sI)^(1/2) and cyclicity of
trace. J K_s J=-K_s, so its odd powers have zero trace. For all |u|<1
the Taylor series of the integrand is the nonnegative series
sum_(j>=1) (2j-1) u^(2j-2) Tr K_s^(2j).
The integral of the second trace power is finite, since K_s is
bounded near zero on the support and is O(1/s) at infinity. Higher
trace powers are bounded by that second trace power. Tonelli and
twice integrating from g(0)=g'(0)=0 give (1) for 0<=u<1. Evenness by
Ad_J gives negative values of u. Continuity of entropy on the compact
state interval and monotone convergence give (1) at u=1 and u=-1.
If B is nonzero then K_s is nonzero for every s>0, giving strict
positivity of every coefficient.

Since P T_t=P and T_t(A+B)=A+e^(-gamma t)B, (2) follows from (1)
by bounding every term j>=2 by e^(-4 gamma t) C_(2j). For B nonzero
a strict inequality holds in (2) for t>0 due to j>=3. The complete
rate is attained as a supremum as follows. Choose two unit vectors
of the system in opposite J sectors, without an auxiliary system.
On their span put A=I_2/2 and B_delta=delta X_2/2 in that basis.
For every fixed positive t, the quotient
D(A+e^(-gamma t)B_delta||A)/D(A+B_delta||A) tends to e^(-2 gamma t)
as delta tends to zero from above, by the scalar expansion of the
two eigenvalues. This rules out every larger alpha for the claimed
complete inequality, even with a trivial auxiliary system.

For the actual Petz branch E_r-id=b^2(Ad_X-id)=2b^2(P-id).
Thus gamma=2b^2, exactly the rate in the source. This identifies
both the conditional fixed-point algebra and the target of the
relative entropy after adjoining any auxiliary system. □

Literature. Gao–Rouzé, Complete entropic inequalities for quantum
Markov chains, arXiv:2102.04146v3, §6.1 Eq. (60), discuss general
dephasing and the upper bound alpha<=2 gamma in these conventions.
They cite Brannan–Gao–Junge, Complete logarithmic Sobolev inequalities
via Ricci curvature bounded below I, arXiv:2007.06138, Theorem 4.23.
The contribution here is the explicit positive resolvent expansion
and its finite-contrast correction for the exact Petz-induced
dynamics in §1301. The sharp binary rate is recorded as a consequence
without an external priority claim. The coefficient-six recovery
question is separate and remains open in this note.
```

$\square$

## 1306. Source and scope of the Petz entropy profile

Theorem 1301.1 supplies the original reference, channel and fixed algebra. The resolvent identity gives the entropy profile for every finite auxiliary dimension, including when the joint state is singular. Related dephasing estimates are discussed by Gao and Rouzé, with the general comparison of Brannan, Gao and Junge. [Gao–Rouzé, §6.1](https://arxiv.org/html/2102.04146v3#S6.SS1) · [Brannan–Gao–Junge, Theorem 4.23](https://arxiv.org/html/2007.06138#S4.Thmlemma23).

## 追加锚（本行以下为增补区）
