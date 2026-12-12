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
