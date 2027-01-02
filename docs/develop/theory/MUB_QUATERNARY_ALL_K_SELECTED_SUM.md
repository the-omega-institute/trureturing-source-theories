# Arbitrary-rank four-outcome selected-sum inequality, all k≥5

## Scope and prior

For every k≥5 and every k-tuple of four-outcome projective measurements on a nonzero finite-dimensional complex Hilbert space, with arbitrary outcome ranks,
```
max_{outcome strings} ||Σ_i P_{a_i|i}|| >= λ_{k,4}.
```
Moreover the inequality is pointwise strict, using the public prior arbitrary-rank four-outcome algebraic 4-UM nonexistence theorem of Daniel Rupawalla (6 November 2026), *Four-outcome unbiased measurements: an arbitrary-rank algebraic obstruction and spectral rigidity*, Theorem 1.1, p.2: https://www.danielrupawalla.com/research/fourfold-unbiased-measurements/v2/paper.pdf. The reviewed primary PDF explicitly quantifies all four complete four-outcome PVMs, no rank restriction, coefficient 3!/4³ and every anchor/outcome string; its arbitrary-rank theorem concerns algebraic, not general spectral, fourfold unbiasedness. The independent analytic reduction below yields exactly that algebraic relation, so does not assume the prior's limited spectral result extends to general rank. This prior is a computer-assisted published preprint report, with supplied claimed Lean checks, not independently reverified here in full.

The bound uses λ_{k,n}, the largest root of the formal polynomial μ_{k,n}=(1−n^(-1)d/dt)^k t^n from Designolle–Farkas arXiv:2609.20728v1, Eq.5, Theorem 9, Appendix D.3 (https://arxiv.org/html/2609.20728v1). Their arbitrary-rank generalization beyond pairs, binary outcomes and triples is explicitly open. The companion four-setting all-outcome proof and ternary all-setting proof cover the other respective slices; the present result proves the whole remaining n=4 slice, not general n,k≥5. Strictness is pointwise, not a uniform dimension-independent gap. No incompatibility-hierarchy or new physical existence claim; written/exact replay, not full native Lean.

## 1. Residual quartic trial inverse

Omit one setting; let r=k−1≥4, α=1/4, and S=Σ_{i=1}^r A_i with independent uniform selected projections from the r residual PVMs. τ denotes normalized full-dimensional trace. The residual polynomial is
```
q_r(t)=Σ_{j=0}^4 (−1)^j binom(4,j) (r)_j α^j t^(4−j),
```
where (r)_j is falling factorial. Let λ=λ_{r+1,4}. Above the largest residual root, logarithmic derivative q_r'/q_r decreases strictly from infinity to zero, so λ lies strictly above that root and q_r(λ)>0; moreover q_r(λ)=α q_r'(λ) by the recurrence. Set x=λ−r/4. We show below that x>√r/2>0.

Define h(t)=[q_r(λ)−q_r(t)]/[(λ−t)q_r(λ)] by polynomial division even at λ. Its degree is three. Completeness and independence give universal operator moments
```
E S = rα I,
E S² = [rα+(r)_2 α²] I,
E S³ = [rα+3(r)_2 α²+(r)_3 α³] I.
```
For separated repeated letters average the singleton first. Substitution and q_r(λ)=αq_r'(λ) give E h(S)=I exactly (replay).

Suppose all full selected sums are <=λI. For any fixed omitted PVM P and residual selection s, let M_s=λI−S_s. Then M_s>=P_a for all four outcomes a, hence M_s>=I/4 by summation. In particular H=(E M_s^(-1))^(-1) is defined and positive. The exact matrix variational identity
```
E (X_s−M_s^(-1)H)* M_s (X_s−M_s^(-1)H)
 = E X_s* M_s X_s − H
```
holds for E X_s=I. Choosing X_s=h(S_s) and using (λ−t)h(t)=1−q_r(t)/q_r(λ) gives
```
τ H <= 1 − Eτ[h(S)q_r(S)]/q_r(λ).
```

## 2. Complete trace reduction

For trace words additionally sample ordered distinct physical settings uniformly, and take the real part of normalized traces. Let T4=T_ABAB, T6=T_ABABAB, Tp=T_ABACBC, Tc=T_ABCABC, T71=T_ABABCAC, T72=T_ABACABC. Define
```
D4=T4−α³, D6=T6−α⁴, Dp=Tp−α⁴, Dc=Tc−(2α⁵−α⁴),
D7=T71+T72−2α⁵, E3=Dp+Dc.
```
Every cyclic trace word of length at most seven reduces by adjacent idempotence (including cyclic boundary), cyclic rotation, reversal after real part, setting relabeling, and deletion of a singleton setting multiplying by α. The only nonconstant survivors are the six listed. For each normalized set partition of word positions with e distinct labels there are (r)_e literal assignments; this also vanishes correctly for e>r. The replay enumerates all 1156 canonical set partitions at degrees 0,...,7, so does not sample or assume rank equality. Exact expansion gives
```
q_r(λ) Eτ[h(S)q_r(S)]/(r)_2
 = A D4 + B D6 + C(3Dp+Dc) + D D7,
A=x³+(5/2)x²+(21/8)x+7/2−(3/16)r x−(27/16)r,
B=x+7/2,
C=(r−2)(x+7/4),
D=7(r−2).
```
The reference constant at D4=D6=Dp=Dc=D7=0 vanishes algebraically. This does not require existence of any residual UM or any assumption on the actual moments. All coefficients and constant identities are independently reproducible in the supplied exact script.

## 3. Pair and path inequalities

For actual selected A,B from distinct settings let F=ABA−αA. Then D4=Eτ F²≥0 by completeness. On ran A the operator ABA is positive, and the identity
```
t³−α³−3α²(t−α)=(t−α)²(t+2α)
```
gives D6≥2αD4 upon taking traces on ran A and averaging.

For Dp, fix middle outcome B=B_b of one setting. For each other setting i put X_{i,b}=Σ_a (A_{i,a} B_b A_{i,a}−αA_{i,a}). Then for ordered distinct outer settings i,j, expanding the product shows
```
Dp = average_{settings} α³ Σ_b τ(X_{i,b} X_{j,b}).
```
The linear terms vanish by averaging the middle outcome. Terms within each X_{i,b} have pairwise orthogonal supports, so τ X_{i,b}² is the sum of its summand squared norms. For fixed middle setting and outcome, there are r−1 outer settings and
```
Σ_{i≠j} τ(X_{i,b} X_{j,b}) >= −Σ_i τ X_{i,b}²
```
by positivity of τ(Σ_i X_{i,b})². Dividing by the ordered-pair count (r−1)(r−2), then averaging the middle setting and summing over outcomes, proves the sharpened global estimate
```
Dp >= −α D4/(r−2).
```
Here α³ Σ_{a,b} τ F² = α times the average squared norm for an ordered pair. This uses independence of both outer outcomes and actual orthogonality within each PVM.

## 4. Anchored degree-seven identity

For three ordered distinct settings and their chosen projections A,B,C, put
```
X=ABA, Y=ACA, Z=ABCA,
F=X−αA, G=Y−αA,
R=Z+Z*−2α²A, R'=R−2α(F+G).
```
All F,G,R,R' are Hermitian, supported on ran A. As in the three-residual proof, the four terms in τ(Z+Z*)² are two Tp and two Tc after cyclic real trace and setting permutations. Consequently Eτ R²=2E3. Conditional on A, F and G have independent mean-zero outcome variables. Furthermore E_C R=2α F, E_B R=2α G by completeness. These exact conditional identities imply
```
Eτ(F+G)²=2D4,
Eτ[(F+G)R]=4α D4,
Eτ R'²=2(E3−4α²D4).
```
In particular E3'=E3−4α²D4≥0; this is stronger than E3≥0.

The two degree-seven words are precisely τ(X Z Y) and τ(X Y Z), respectively, by cyclic anchor collapse. Their real trace sum is τ[(XY+YX)(Z+Z*)]/2. Expand
```
XY+YX=2α²A+2α(F+G)+FG+GF,
Z+Z*=2α²A+R.
```
The first term is 2α⁵ on average; linear terms vanish; the FG+GF isolated term vanishes by conditional independence. Its pairing with F+G also vanishes (average the variable occurring once), so exactly
```
D7=4α² D4 + (1/2) Eτ[(FG+GF)R'].
```
For fixed A, the positive compression ABA<=A gives (ABA)²<=ABA and hence
```
E_B F² <= α(1−α)A,   E_C G² <= α(1−α)A.
```
Conditional independence, cyclic trace, and positivity give Eτ F²G² <= α(1−α)D4. In the averaged matrix Hilbert–Schmidt inner product, the squared norm of (FG+GF)/2 is at most Eτ F²G² by the elementary two-vector norm inequality. Therefore Cauchy–Schwarz gives
```
D7 >=4α² D4 − sqrt(2α(1−α) D4 E3').
```
No scalar-commutation or equal-rank assumptions appear in this estimate.

## 5. Full coefficient positivity

Put v=α(1−α)=3/16. Since x>0 and r≥4, B,C,D>0. Replace 3Dp+Dc by 2Dp+E3 in the exact correction, and apply Sections 3–4. The result is at least
```
[A+2α B−2α C/(r−2)+4α²(C+D)] D4
 + C E3' − D sqrt(2v D4 E3').
```
Completing the square in sqrt(E3') bounds this below by u D4 where
```
u=A+2α B−2α C/(r−2)+4α²(C+D)−D² v/(2C)
 =[r(4x²+39x−238)+64x⁴+272x³+416x²+238x+588]/[16(4x+7)].
```
To prove u>0, first the exact formal quartic identity at t=r/4+x is
```
256 q_{r+1}(r/4+x)
 =3r²−96r x²+16r x+2r+256x⁴−256x³.
```
At x=√r/2 its value is −5r²−24r√r+2r<0. Since the leading coefficient is positive, the largest root lies strictly above this point. Thus x>√r/2≥1 and r<4x².

If 4x²+39x−238≥0, the numerator of u is plainly positive. Otherwise use r<4x² on this negative coefficient. The resulting strict lower bound is
```
80x⁴+428x³−536x²+238x+588
 =80y⁴+748y³+1228y²+770y+798,  y=x−1>0.
```
All coefficients are positive. This proves u>0 uniformly for every integer r≥4. The script verifies all polynomial identities exactly, including the quartic root evaluation, completed-square coefficient, and shifted positivity polynomial. Thus the correction in Section 1 is nonnegative and τ H≤1. Equality forces D4=0. In that case E3'=E3 and the exact bounds above give a lower bound C E3 for the correction, forcing E3=0 as well.

## 6. Selected-sum lower bound and equality contradiction

Suppose all full selected sums have norm below λ. Finite outcomes give a uniform δ>0 with M_s>=P_a+δI. Positive inverse order yields H>=P_a+δI. Compress by P_a and summing normalized traces gives τ H>=1+δ, contradicting Section 5. This proves the claimed lower bound independently of any fourfold existence or nonexistence theorem.

Under the weaker supposition all norms <=λ, H>=P_a gives τ H>=1 by the same argument. Hence τ H=1, D4=E3=0, and every literal pair and triple residual compression relation holds: D4 and 2E3 are finite positive-weight averages of squared Hermitian norms, namely F and R. The PSD matrices H−P_a have zero P_a-compression traces since their sum equals τ H−1. A zero compression of a PSD matrix implies its product with P_a is zero, by the square root. Thus H P_a=P_a for every a and H=I. Equality of the variational identity in Section 1 implies h(S_s)=M_s^(-1) for every s, because M_s>0. The polynomial identity then gives q_r(S_s)=0.

Retain any m of the r residual settings, in particular m=4. In the notation U_j=sum of ordered products of j distinct selected residual labels (U_0=I, U_1=S), pair and triple compression relations yield
```
S²=S+U_2,
S³=[1+(r−1)α]S+2U_2+U_3,
S⁴=[1+3(r−1)α+(r−1)(r−2)α²]S
    +[3+(2r−3)α]U_2+3U_3+U_4.
```
For S⁴, after collapsing consecutive repeats, multiplicities for reduced words of lengths 1,2,3,4 are 1,3,3,1. A length-three repeat ABA collapses by pair compression. Among length-four repeats with two labels, ABAB reduces to αAB; with three labels, ABAC and ABCB each contribute (r−2)α per ordered final pair, while ABCA contributes (r−1)(r−2)α² per anchor by grouping both orders of the triple. These exhaust the reduced length-four repeat patterns. Thus the displayed identities are operator identities, not merely trace relations.

Expanding q_r(S) in these U_j gives coefficients
```
u0=(r)_4/256,
u1=−r³/16+3r²/8−11r/16+3/8,
u2=3r²/8−15r/8+9/4,
u3=3−r, u4=1.
```
Conditionally averaging removed settings maps U_j to
```
Σ_{e=0}^j binom(j,e) (r−m)_(j−e) α^(j−e) U_e(retained).
```
Each removed distinct label averages once to αI; the coefficient counts its positions and ordered assignments. Symbolic replay confirms all five resulting coefficients are the displayed ones with r replaced by m, identically in r,m. Thus averaging q_r(S_s)=0 yields q_4(T)=0 for every four-setting selected sum T of the retained settings. Each T is PSD, so its norm is at most the largest root λ_{4,4}.

To obtain exact algebraic fourfold unbiasedness from this, no general spectral equivalence is needed. Fix any anchor P among the retained four and S_3 the remaining selected triple. All its settings are actual algebraic 3-UMs by D4=E3=0. Their primary triple spectral equivalence implies S_3 has formal spectrum μ_{3,4}, and λ_{4,4}>λ_{3,4} makes M=λ_{4,4}I−S_3 positive definite. The degree-three trial inverse h_3(t)=[w(λ_{4,4})−w(t)]/[(λ_{4,4}−t)w(λ_{4,4})], w(t)=μ_{3,4}(t), agrees with M^(-1) on that spectrum; its universal average over residual outcomes is I by the formal root equation and universal moments through degree three (the earlier four-setting argument). Since M>=P for every choice of the anchor outcome, P M^(-1) P<=P by conjugation and singular-value comparison. Average over residual outcomes to get equality, hence P h_3(S_3)P=P for every selection. All retained triples are pairwise and triple unbiased, so P S_3 P=3αP, P S_3² P=(3α+6α²)P, and
```
P S_3³ P=(3α+18α²)P + Σ_{π∈S3} P A_{π1} A_{π2} A_{π3} P.
```
Compare the compression equality with E h_3(S_3)=I. Its cubic coefficient is nonzero; lower terms coincide, so the symmetrized compressed triple equals 6α³P exactly. For each anchor and outcome string this is Rupawalla's algebraic fourfold relation with n=4. That prior nonexistence theorem excludes the retained actual quartet, proving pointwise strictness under the stated public prior.

No conclusion about general n≥5 and k≥5 follows, nor about the amount of any strict gap uniformly in dimension.
