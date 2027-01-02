# Strict arbitrary-rank ternary selected-sum inequality, every k≥4

## Scope

In every nonzero finite-dimensional complex Hilbert space, every k-tuple (k≥4) of three-outcome projective measurements of arbitrary outcome ranks satisfies
```
max_{outcome strings} ||Σ_i P_{a_i|i}|| > λ_{k,3}.
```
Here λ is the largest root of the Designolle–Farkas formal polynomial μ_{k,n}=(1−(1/n)d/dt)^k t^n, arXiv:2609.20728v1 Eq. 5, Theorem 9, Appendix D.3 (https://arxiv.org/html/2609.20728v1). Their Theorem 9 explicitly leaves arbitrary rank beyond pairs, binary outcomes and triples open. Their Theorem 5 excludes actual three-outcome algebraic 3-UMs. We use and credit the latter and the prior triple algebraic/spectral equivalence. This proves the entire ternary parameter slice of the arbitrary-rank selected-sum question; k=4 overlaps the preceding four-setting proof, not a separate numerical KPI. This is not a dimension-independent quantitative strict gap, general n,k, or a new statement about the universal incompatibility hierarchy.

## 1. Exact cubic trial inverse for arbitrary residual count

Omit one setting from k≥4 and write r=k−1≥3. Use α=1/3, S=Σ_{i=1}^r A_i, where A_i are independent uniform selected projections from the r physical residual PVMs. Write τ=Tr/d. Their formal residual polynomial has degree three:
```
q_r(t)=t³−rt²+r(r−1)t/3−r(r−1)(r−2)/27.
```
Let λ=λ_{k,3}. Then λ is strictly greater than the largest root of q_r by the formal real-rooted derivative recurrence q_{r+1}=q_r−αq_r'. In particular λ>r/3 (the mean of the three real roots), q_r(λ)>0, and q_r(λ)=α q_r'(λ).

Use the polynomial trial inverse
```
h(t)= [q_r(λ)−q_r(t)]/[(λ−t)q_r(λ)].
```
Its numerator after division by λ−t is the degree-two polynomial t²+(λ−r)t+λ²−rλ+r(r−1)/3. Completeness and independence give E S=rαI and E S²=[rα+r(r−1)α²]I. Hence E h(S)=I by substitution and q_r(λ)=αq_r'(λ). The exact symbolic replay checks this identity.

Assume that all residual sums satisfy S≤λI. Put M_s=λI−S_s and H=(E M_s^(-1))^(-1) when positive definite. The matrix variational identity
```
E (X_s−M_s^(-1)H)* M_s (X_s−M_s^(-1)H)
   = E X_s* M_s X_s − H
```
holds when E X_s=I. Thus X_s=h(S_s) gives
```
τ H <= 1 − Eτ[h(S)q_r(S)]/q_r(λ).
```
We only use this inequality when the residual matrices are strictly positive definite; below that follows automatically from full selected-sum comparison. No singular inverse convention needed.

## 2. Exact averaged correction

Let T4 be the average real normalized trace ABAB under uniform ordered distinct settings and independent selected outcomes A,B. Define
```
D4=T4−α³=Eτ(ABA−αA)² >=0.
```
The equality follows by expanding the square and averaging Eτ ABA=α², Eτ A=α. It holds without equal ranks. Let M_j=Eτ S^j. Every cyclic trace word of length at most five reduces by collapsing adjacent equal projections, rotating the trace, taking reversal after real part, and deleting a singleton setting with factor α. Besides constants the only remaining reduced word is ABAB. The exact expansion is obtained by partitioning the word positions by their distinct setting labels. For each normalized partition with e labels count the falling factorial r(r−1)...(r−e+1); this holds also for e>r, where the factor vanishes.

For clarity the moment deviations from the corresponding expression replacing T4 by α³ are
```
ΔM_j=0 (j≤3),
ΔM_4=r(r−1)D4,
ΔM_5=5 r(r−1)[1+(r−2)α]D4.
```
The complete word replay expands all constants as well. Substituting into the degree-five polynomial h(t) q_r(t) gives exactly
```
Eτ[h(S)q_r(S)]
 = r(r−1)[λ+(5−r)/3] D4 / q_r(λ).
```
In particular the constant part at T4=α³ is zero (verified algebraically, without assuming a residual UM exists). Since λ>r/3, the bracket is strictly positive. Therefore τ H≤1, with equality forcing all literal pair compressions ABA=αA in the residual settings.

## 3. Lower bound and strictness

Suppose all full selected sums are <=λI. Fix the omitted measurement P. We have M_s>=P_a for every residual string s and every outcome a. Summing the three inequalities yields M_s>=I/3, so all inverse operations above are legitimate. If every full selected sum is strictly below λ, some uniform δ>0 exists with M_s>=P_a+δI. By reversal of positive inverse order H>=P_a+δI, and compression by P_a followed by summing normalized traces over a gives τ H>=1+δ, impossible.

Under the non-strict original supposition H>=P_a for all a, so the same compression gives τ H>=1. Consequently τ H=1, D4=0, and all residual ordered pairs are mutually unbiased compression-wise. The nonnegative matrices H−P_a have zero P_a-compressions: their compressed traces are nonnegative and sum to τ H−1=0. For a PSD operator B, P_a B P_a=0 implies B P_a=0 by the square root. Hence (H−P_a)P_a=0, and summing gives H=I.

Equality in the variational identity of Section 1 follows because its nonnegative left side has zero averaged trace. Each M_s>0 and each selection has positive weight, so h(S_s)=M_s^(-1)H=M_s^(-1). The exact polynomial equation (λ−t)h(t)=1−q_r(t)/q_r(λ) then gives q_r(S_s)=0 for every selection.

It remains to turn this into a forbidden genuine three-outcome algebraic triple, without any general higher-order spectral equivalence premise. Choose any three of the r residual settings. Let U_j be the sum of all ordered products of j distinct selected settings, with U_0=I and U_1=S. Idempotence and pair MUM compression imply
```
S²=S+U_2,
S³=[1+(r−1)α]S+2U_2+U_3.
```
Thus
```
q_r(S)=−r(r−1)(r−2)/27 I
       +[1−r+(r²−1)/3] U_1 + (2−r) U_2+U_3.
```
More generally, retaining m settings and averaging all other independent outcomes maps U_j to
```
Σ_{e=0}^j binom(j,e) (r−m)_(j−e) α^(j−e) U_e(retained).
```
Here (z)_l is the falling factorial. Indeed choose the e positions occupied by retained labels, and fill the others with ordered distinct removed labels. Each such removed setting occurs just once and averages to αI. The four exact polynomial coefficients after this transformation are the displayed coefficients with r replaced by m (replay verifies all four for arbitrary r,m). Therefore q_r(S_s)=0 implies q_3(T)=0 for every selected sum T of the retained triple.

These three actual measurements are pairwise MUMs. In particular all outcome ranks agree: ABA=αA and BAB=αB imply αTr A=Tr AB=αTr B, and completeness then gives rank d/3>0. Each selected triple T has spectrum among the three distinct roots of q_3 (distinctness also follows from the primary formal root properties, or directly q_3(t)=t³−3t²+2t−2/9 has nonzero discriminant). Its normalized trace and second moment are 1 and 5/3 respectively, since the pairwise overlaps have normalized trace α². These equal one-third of the first and second power sums of the three roots; together with total spectral weight 1, the invertible three-node Vandermonde matrix forces each spectral weight to be 1/3. Thus the selected characteristic polynomial is q_3^(d/3) for every string. The prior Designolle–Farkas Theorem 3(5) makes this a genuine algebraic 3-UM, contrary to their three-outcome nonexistence Theorem 5.

Therefore even equality of the full selected-sum maximum is impossible. This proves strictness for every k≥4, arbitrary finite outcome ranks, with no appeal to a physical universal dimension bound. No native Lean closure is asserted.
