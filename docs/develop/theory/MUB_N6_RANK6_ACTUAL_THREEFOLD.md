# An explicit irreducible six-outcome rank-six algebraic 3-UM on C^36

## Statement, public scope and priority

We construct three complete projective measurements A,B,C, each with six outcomes of rank six on the complex Hilbert space C^36, that satisfy every algebraic threefold mutual unbiasedness (3-UM) relation. Their commutant consists exactly of scalar operators, so this is a genuine irreducible higher-rank example, not a direct sum of triples of lower rank. In particular this gives a 3-UM at outcome number six, where no real Hadamard matrix exists: normalize a hypothetical real Hadamard first row to all +1, arrange the second row with half +1 and half −1, then the third row orthogonality to both forces each half to have equally many +1 and −1, so its order is divisible by four. We do not claim minimum possible rank, a fourth-order unbiased tuple, or ordinary rank-one MUBs in complex dimension six (Zauner problem).

Designolle–Farkas, *k-fold unbiased measurements and maximal incompatibility*, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), definitions 1–2, Eq.9 and Section III.3 Theorem 7, construct higher-rank 3-UMs at real Hadamard orders. Their Section V Table 1 gives only numerical universal-hierarchy evidence at n=6, and their Eq.24 conditional physical equality depends on actual 3-UM existence. The authors' Section VI separately identifies the genuinely nonbinary k>3 existence question; our witness has k=3 and does not solve that broader question. Bounded literature searches on 2 January 2027 for six-outcome 3-UMs, six-outcome higher-order unbiased measurements, and non-Hadamard-order constructions found no prior actual n=6 witness; ordinary MUB6 and arbitrary pairwise MUM constructions are distinct. This is bounded priority screening, not a guarantee of exhaustive world-first priority.

Protected prior [MUB_DESIGNOLLE_FARKAS_UNIFORM_ALL_OUTCOME_TRIPLE_SOS.md](https://github.com/the-omega-institute/trureturing-source-theories/blob/dev/docs/develop/theory/MUB_DESIGNOLLE_FARKAS_UNIFORM_ALL_OUTCOME_TRIPLE_SOS.md), blob 0e880f2bd16115dfc77b540dfa8ce7aa487cd920, source #2039, proves the actual universal compatibility lower value for every n≥5, expressly without asserting existence at n=5,6,7. The isolated n6 hierarchy dossier MUB_DESIGNOLLE_FARKAS_N67812_EXACT.md likewise does not claim an n6 physical witness. The actual rank-two fourfold n6 nonexistence proof concerns a different order k=4,r=2. Protected searches for six-outcome actual 3-UMs and rank-six constructions found no prior matching witness. The construction here supplies the missing physical attainment at n=6, hence an exact physical universal incompatibility optimum, not merely a hierarchy estimate.

## 1. Literal finite data

Use indices a,b,c,h,j∈{0,1,2,3,4,5}, and ω=exp(2πi/6). All array entries below are interpreted modulo six for Fourier exponents, and modulo four for i powers. The Latin square L has rows a and columns h:
```
L =
0 1 2 3 4 5
1 0 3 2 5 4
2 4 0 5 1 3
3 5 4 0 2 1
4 3 5 1 0 2
5 2 1 4 3 0
```
The Fourier permutation table F has rows j and columns a:
```
F =
0 1 2 3 4 5
5 4 2 3 1 0
3 4 1 5 0 2
2 1 4 5 0 3
0 1 3 4 2 5
2 1 0 4 5 3
```
The phase-exponent table E has rows a and columns h:
```
E =
1 1 1 1 1 1
2 2 2 2 0 0
2 0 2 2 0 2
2 0 2 2 2 0
0 0 0 0 0 0
0 0 0 0 0 0
```
The exact finite properties of these tables are:

1. Every row and column of L is a permutation of the six labels.
2. Each row F_j(a) is a permutation, and for each fixed h the twisted sequence a↦F_{L(a,h)}(a) is a permutation.
3. For any a and any j≠k, define h=L(a,·)^(-1)(k), h'=L(a,·)^(-1)(j), a' by L(a',h)=j and a'' by L(a'',h')=k. Then
```
F_j(a)−F_j(a') = F_k(a'')−F_k(a)    (mod 6),
E(a',h)−E(a,h)−E(a,h')+E(a'',h') = 2    (mod 4).
```
These are literal checks of 180 ordered character/antiphase pairs, not a numerical solution condition. The tables arose by exact finite Latin-square, modular phase and permutation constraints; the proof below depends only on their printed values, and the replay verifies them exhaustively.

## 2. Physical frames and PVMs

Let H=C^6⊗C^6, with first index a and internal index j. On the internal C^6 define the diagonal unitaries U_{ab} and signed/phase monomial unitaries Y_a by
```
(U_{ab})_{jj}=ω^{F_j(a)b},
Y_a e_h=i^{E(a,h)} e_{L(a,h)}.
```
Set V_{ac}=U_{ac}Y_a. Form the two unnormalized full 36×36 block matrices X and Z with blocks X_{ab}=U_{ab}, Z_{ac}=V_{ac}; each block is literally 6×6. Write X_b,Z_c for their block columns, and let J_a:C^6→H be the standard inclusion into row block a. The physical projections are
```
A_a=J_a J_a*,
B_b=(1/6) X_b X_b*,
C_c=(1/6) Z_c Z_c*.
```
Because each F_j is a permutation, Σ_a U_{ab}* U_{ab'}=6 δ_{bb'}I (the finite Fourier sum in each diagonal channel). Thus X*X=6I. Likewise
```
(Z_c* Z_c')_{hh'} =
δ_{hh'} Σ_a ω^{F_{L(a,h)}(a)(c'−c)}
= 6 δ_{hh'}δ_{cc'}
```
by the twisted permutations. The phase i^{E(a,h)} cancels in this diagonal calculation. Since X,Z are square, X/√6 and Z/√6 are unitary. Therefore each of the three listed families is an actual complete PVM with six orthogonal rank-six outcome projections. Every normalized A–B and A–C overlap is visibly unitary, so both pairs are mutually unbiased in the operator compression sense. No abstract local Gram feasibility is being substituted for actual measurements.

## 3. Exact cyclic holonomy, including B–C unbiasedness

First choose third outcome c=0, so V_{a0}=Y_a. Define the unnormalized relative blocks
```
M_b=Σ_{a'} U_{a'b}* Y_{a'},
H_{ab}=U_{ab} M_b Y_a*.
```
We prove H_{ab}+H_{ab}*=2I. Expand H_{ab}=Σ_{a'} U_{ab} U_{a'b}* Y_{a'}Y_a*. For the (j,j) entry, the Latin-column condition forces a'=a as the sole contribution, equal to one. Fix j≠k, and use h,h',a',a'' from property 3. The only contributor to (H_{ab})_{j,k} is
```
ω^{(F_j(a)−F_j(a'))b} · i^{E(a',h)−E(a,h)}.
```
Indeed Y_a* sends e_k to e_h with its conjugate phase, and the unique Y_{a'} sends e_h to e_j. Likewise the unique contribution to the conjugate of (H_{ab})_{k,j} is
```
ω^{(F_k(a'')−F_k(a))b} · i^{E(a,h')−E(a'',h')}.
```
The character identity makes the ω factors identical, and the antiphase identity makes the i factors exact negatives. Their sum vanishes. This verifies every offdiagonal entry and the diagonal, so H+H*=2I.

Conjugating this identity by U_{ab}* on the left and U_{ab} on the right, then summing over a, gives
```
M_b Σ_a Y_a* U_{ab} + Σ_a U_{ab}*Y_a M_b* = 12 I.
```
Both sums are respectively M_b* and M_b by definition. Hence M_b M_b*=6I, so W_b=M_b/√6 is unitary (square finite dimension). This establishes the previously missing B–C mutual unbiasedness for third outcome zero without an independent existence assumption.

For arbitrary c, V_{ac}=U_{ac}Y_a, and the unnormalized B–C relative block is
```
M_{bc}=Σ_a U_{ab}* V_{ac}=M_{b−c}.
```
It follows immediately that W_{bc}=M_{bc}/√6 is unitary for every b,c, so every B–C pair of outcomes obeys mutual unbiasedness. Moreover the literal full holonomy is
```
U_{ab} M_{bc} V_{ac}*
 = U_{ac} H_{a,b−c} U_{ac}*.
```
We used commuting diagonal U at the same row a; no other matrices were commuted. Thus every such unnormalized cyclic holonomy plus its adjoint equals 2I. Dividing by √6 gives
```
U_{ab} W_{bc} V_{ac}* + V_{ac} W_{bc}* U_{ab}* = (2/√6) I.
```
The normalized overlap isometries are J_a, X_b/√6, Z_c/√6. Their three cross-overlaps are U_{ab}/√6, W_{bc}/√6 and V_{ac}/√6 (or the corresponding adjoints). Consequently the compression of B_b C_c+C_c B_b into A_a is exactly
```
A_a (B_b C_c+C_c B_b) A_a = (2/6²) A_a.
```
The cyclic holonomy at either other anchor is a unitary conjugate of the one just proved, as all three normalized overlaps are unitary. Its Hermitian part remains the same scalar. This gives the identical anchored identity at B_b and C_c, for every outcome string. These are precisely the literal algebraic 3-UM conditions (Designolle–Farkas Eq.9). The replay also checks every one of the 648 matrix compressions directly on the full 36-dimensional physical space, so the cyclic explanation and normalization have an independent literal control.

## 4. Irreducibility

Let a complex matrix T commute with every outcome of A,B,C (no positivity assumption on T). Commutation with the coordinate A measurement gives T block diagonal, with blocks T_a of size six. Since T commutes with each B_b, its action on that range is an internal matrix S_b, with T X_b=X_b S_b. Comparing each row block gives T_a U_{ab}=U_{ab} S_b. At b=0, U_{a0}=I, so T_a=T_0=:D is independent of a. At a=0 the same equality yields S_b=U_{0b}* D U_{0b}; substituting then gives D commuting with all diagonal U_{ab}U_{0b}*. The six frequency profiles (F_j(a)−F_j(0))_{a=0}^5 are pairwise distinct modulo six (explicit table/replay). Taking b=1 already separates any two internal channels, hence D is diagonal.

Commutation with C_0 means T Z_0=Z_0 S'_0. Its row blocks are Y_a, so Y_a* D Y_a=S'_0 is independent of a. Y_0 is diagonal because L(0,h)=h; hence S'_0=D. Therefore the diagonal entries satisfy D_{L(a,h),L(a,h)}=D_{hh} for all a,h. Each column h of the Latin square takes every label, so all entries agree. Thus T is scalar. This establishes irreducibility of the actual triple, not merely a claim that its chosen frame matrices look noncommuting.

## 5. Exact physical universal incompatibility optimum

The primary Designolle–Farkas Theorem 3(5) and Appendix A prove spectral equivalence for any algebraic 3-UM; the fixed tuple therefore has robustness η^g=λ_{3,6}/3 by their Theorem 8 with the triple conditional-moment identity Eq.17 (explicit Eq.19 in Section IV.3). This applies because all outcomes have common rank six, and the actual anchored conditions were proved above. The protected source #2039 uniform triple SOS theorem (blob 0e880f2bd16115dfc77b540dfa8ce7aa487cd920, theorem and exact scope) gives the universal lower bound χ^g_3(n)≥λ_{3,n}/3 over **all finite-dimensional POVM triples**, for every n≥5. It supplies a lower certificate, not the actual witness; our construction supplies the opposite inequality at n=6. Hence the exact physical attainment, previously left conditional for six outcomes, is now
```
χ^g_3(6) = λ_{3,6}/3 = (1+c)/3,
c³−c/2−1/18=0, c the largest real root.
```
Equivalently c=(2/√6)cos((arccos(1/√6))/3). A maximal-eigenspace parent for the witness is G_{abc}=Π_{abc}/36 by the primary Theorem 8, with Π_{abc} the spectral projector of A_a+B_b+C_c at λ_{3,6}. This is the physical optimum, not only the earlier exact level-four hierarchy bound. The already-delivered all-n triple certificate, fixed-tuple maximal-eigenspace theorem and algebraic/spectral equivalence are credited; the novel ingredient is the actual six-outcome physical realization and the resulting attainment. No further KPI is counted for repeating those prior dependencies.

## 6. Exact evidence and scope

The accompanying replay uses only integer arithmetic in Z[ζ_12] with ζ_12^4−ζ_12²+1=0, ω=ζ_12² and i=ζ_12³. It tests the literal three tables, all 180 character+antiphase pairs, both full unnormalized 36×36 frame unitarity relations in both orientations, all 36 relative blocks in both orientations, 216 outcome triples at all three holonomy anchors, the six separating frequency vectors, actual projection orthogonality/completeness/idempotence, 216 ordered MUM pair compressions, and all 648 actual full 36×36 anchored triple compression constraints. Denominators are cleared exactly; there are no floating approximations and the replay does not use the discovery search. The actual matrix equalities certify a physical configuration, not merely trace moment feasibility or a numerically optimized candidate. No assertion of minimum rank, n=5 or n=7 existence, general n, fourfold existence, or classical six-dimensional rank-one MUB conjecture. Written proof plus exact replay; native formalization is a separate follow-up.
