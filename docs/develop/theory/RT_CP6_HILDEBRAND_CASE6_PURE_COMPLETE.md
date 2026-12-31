# CP6 genuine Hildebrand Case6: complete pure sector rational factorization

## Statement and actual prior supplier

Let S be a normalized genuine Case6 exceptional copositive extreme matrix in Afonin–Hildebrand–Dickinson, *The extreme rays of the 6×6 copositive cone* (19 April 2020), Table 1 and §5, p.21, https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf. Let D_s=diag(d1,...,d6) have strictly positive real entries. For any rational completely positive 6×6 matrix A exposed by S_s=D_s S D_s (up to simultaneous permutation), if A16=A15=0, then A has a finite rational nonnegative Gram factorization. Together with existing protected RT_CP6_HILDEBRAND_CASE6_MIXED.md, the entire genuine Case6 exposure is settled, not the general order-six rational CP question.

Repository-first: protected source origin/dev has RT_CP6_HILDEBRAND_CASE6_MIXED.md, which proves actual compatibility and mixed-sector rationality (A16>0), and identifies the pure normalization as a quadratic open bottleneck. That proof establishes minimal zero rays p12,p13 and U245,V345,W246,Z356. The four triples are mutually incompatible; pair12 is incompatible with all triples, pair13 only compatible with Z. A16=A15=0 excludes pair13-Z mixing because either product is strictly positive in a mixed factor. Pair-pair mixing is allowed. Thus every original factor column is in the pair span or on one of the four pure triple rays. This proof uses those already-established facts, not a generic zero-pattern assumption.

Write P_pair for the grouped pair contribution, R_U,R_V,R_W,R_Z for the four grouped rank-one contributions (allowing absent groups). The pair block is supported on rows1,2,3 and is rank≤2, since on its factor span d1 x1=d2 x2+d3 x3. Every involved support principal block S_s[J,J] is PSD: the pair block is the scaled Gram of (1,−1,−1), and each triple block is the rank-two planar Gram from the genuine source chart. This supportwise PSD fact is essential, including for signed columns in the conjugation argument below.

## 1. Simple missing-group cases and rank-one pair contribution

Let δ=(R_W)66 and γ=(R_Z)66, so M=A66=δ+γ. If W or Z is absent, δ=0 or γ=0 hence both rational. If U is absent and W active, A24,A26,A46 are unique W reads, giving δ=A26 A46/A24. If V is absent and Z active, A35,A36,A56 likewise give γ=A36 A56/A35. Thus any missing triple gives rational δ,γ.

When δ>0, W's normalized sixth-coordinate-one ray has second/fourth coordinates A26/δ,A46/δ; when γ>0, Z's normalized ray has third/fifth coordinates A36/γ,A56/γ. So rational δ,γ determine the actual rational W,Z contributions, with absent groups harmless. Subtract these and use the mixed-proof two-moment recovery of U,V: row4 and row5 now occur only in U,V; corrected moments M0,M1,M2, plus U's rational fifth/fourth ratio A25/A24' and strict distinctness of U/V ratios, determine both weights and ratios. If just one active, its unique readout suffices; if neither, nothing to recover. Accordingly all four rank-one blocks are rational, and the remaining rational CP pair block, in order at most three, rationally factors by the known order≤4 theorem. Weighted rational rays factor by four rational squares.

Independently, if pair block has rank zero or one, it is rational: every nonzero pair-span column has positive row1, and no triple uses row1. For rank one the block equals A[:,1]A[1,:]/A11, with all entries outside 123 zero. Subtracting gives a rational CP matrix on the five actual rows2..6. The protected complete order-five theorem (or the earlier rank-four-zero-entry theorem for this residual, which has rank≤4 and R23=0) furnishes a rational Gram factor. Reinsert the rational pair block. Thus only all-four-active and pair block rank two needs the new argument.

## 2. All six actual rays are independent: full A is positive definite

Use normalized (unscaled) sine kernels from the source. Put a=φ1,b=φ2,c=φ3,d=φ4,e=φ5, T_ang=a+b+c. Source conditions: all positive, a+c+e<d and b+d+e<π. In particular T_ang+2e<π.

The pair vectors are e1+e2 and e1+e3 in the normalized coordinates. The quotient by their span, restricted to triples whose row1 is zero, identifies coordinates by (x2+x3,x4,x5,x6). Scaling back by the invertible D_s does not affect independence. In these quotient coordinates the four sine kernel columns, in order U,V,W,Z, are:
  (sin c, sin(b+c), sin b, 0),
  (sin c, sin a, sin(a+c), 0),
  (sin d, sin(b+d), 0, sin b),
  (sin(a+e), 0, sin e, sin a).
The U,V submatrix on rows4,5 has determinant
sin(b+c)sin(a+c)−sin a sin b = sin c sin T_ang>0.
Eliminate the merged first row on U,V by subtracting L4 times row4 and L5 times row5, where
L4=sin((a+c−b)/2)/sin(T_ang/2),
L5=sin((b+c−a)/2)/sin(T_ang/2).
These follow directly by solving the two linear equations and the sine-difference identity. Normalize W and Z by their positive sixth coordinates. Their residual first-row coordinates are respectively
W_res=(sin d−L4 sin(b+d))/sin b = sin(d+b−T_ang/2)/sin(T_ang/2),
Z_res=(sin(a+e)−L5 sin e)/sin a = sin(T_ang/2+e)/sin(T_ang/2).
Writing x=T_ang/2+e, the two strict source inequalities give
0<x<π/2 and x<d+b−T_ang/2<π−x.
Therefore W_res>Z_res. The projected W,Z columns are independent on the residual first row and row6. Together with invertible U,V rows4,5, the quotient has rank four, so all six normalized pair/triple rays are linearly independent. With every triple active and pair block rank two, the actual A is positive definite. This exact proof uses no numerical angle tests.

## 3. Rational equations in one normalization parameter

In the all-four-active branch define rational positive reads
x=δ (not assumed rational), y=M−x=γ, M=A66;
w=A26,h=A46,z=A36,l=A56,u=A25,v=A34;
X=A24,Y=A35,L=A45,D4=A44,D5=A55.
Use x,y as variables on a neighborhood of the actual value, y=M−x. Let
p=Xx−wh, q=Yy−zl, P=p/x, Q=q/y.
Thus P=U24>0, Q=V35>0 at the actual point, from W24=wh/x and Z35=zl/y. Define the two triple moments
T=U45>0, J=L−T=V45>0.
All rank-one block entries are recovered from x,y,P,Q,T,J:
- W on 246 has diagonal (w²/x,h²/x,x), offdiagonal (wh/x,w,h).
- Z on 356 has diagonal (z²/y,l²/y,y), offdiagonal (zl/y,z,l).
- U on 245 has diagonal (uP/T, PT/u, uT/P), offdiagonal (P,u,T).
- V on 345 has diagonal (vQ/J, vJ/Q, QJ/v), offdiagonal (v,Q,J).
These are the actual grouped matrices, not individual factor scalings. The unknown x is exactly their sixth squared mass.

In particular the fifth/fourth normalized ratios are r=u/P, s=Q/v. The genuine scaled sine kernels give r=(d4/d5) sin b/sin(b+c), s=(d4/d5) sin(a+c)/sin a, hence s>r from sin c sin T_ang>0. Define D=pq−uvxy=xy(PQ−uv)>0 at the actual x. The bottom diagonal equations are
D4=h²/x+P T/u+v J/Q,
D5=l²/y+u T/P+Q J/v.
Because s>r, these are nondegenerate linear equations for T (with J=L−T).

Set
N4=u[(D4 x−h²)q−vLxy],
N5=v[(D5 y−l²)p−uLxy],
C=Lq−v(D5 y−l²),
B=Lp−u(D4 x−h²).
All are rational polynomials of degree≤2 (B,C affine). The diagonal equations imply
T=N4/D=p C/D, J=N5/D=q B/D.
These identities follow by clearing denominators; identically N4+qB=LD and pC+N5=LD. The actual x satisfies
F(x)=N4−pC=N5−qB=0,
where F is rational polynomial of degree≤2. This is the previous quadratic bottleneck. In every expression, x,y,p,q,D,T,J,C,B are nonzero at the actual point.

The remaining pair block P_pair=A−R (R the four triple blocks) is determined entrywise by this x. The R entries except diagonals22 and33 are fixed rational reads, including R23=0. The only variable diagonals are
R22=w²/x+u p/(xT), R33=z²/y+v q/(yJ).
The pair block is supported on 123, and the two unknown entries are these diagonal complements.

## 4. Nonzero F: algebraic conjugation and supportwise PSD force rationality

If F is not identically zero and x irrational, it has real degree two over Q. All the displayed recovered block entries belong to K=Q(x), and their denominators are nonzero. Let σ be its nontrivial real embedding and apply it entrywise. A is rational, hence
A=P_pair^σ+R_U^σ+R_V^σ+R_W^σ+R_Z^σ.
The conjugate rank-one blocks may a priori have signed entries and signed weights; we do NOT assume their entrywise nonnegativity.

To show all conjugate blocks are PSD, express each actual rank-one triple matrix over K as λ vvᵀ with λ>0 a nonzero diagonal and v the corresponding normalized column, all entries in K. For the rank-two pair block, let a0=A11>0, b0=A12, c0=A13. Its exact Schur complement after row1 is a PSD rank-one 2×2 matrix, with strictly positive diagonals: the pair-span relation d1x1=d2x2+d3x3 implies the remaining direction in rows2,3 is nonzero with both coordinates nonzero and opposite signs. In particular κ=P_pair,22−b0²/a0>0. Write
P_pair=a0 vvᵀ+κ zzᵀ,
v=(1,b0/a0,c0/a0,0,0,0),
z=(0,1,(A23−b0c0/a0)/κ,0,0,0).
All entries are in K, with both weights positive. Thus the original A is Fmat Λ Fmatᵀ for a 6×6 K-matrix Fmat of six independent vectors (Section 2, and the pair span is unchanged), Λ diagonal strictly positive. Its determinant is nonzero in K, hence Fmat^σ is real invertible and Λ^σ diagonal real nonzero. Since A=Fmat^σ Λ^σ (Fmat^σ)ᵀ is positive definite, congruence implies every diagonal weight in Λ^σ is positive. Therefore all conjugate blocks are PSD, even if some entries could be signed.

Each conjugate block remains supported on its original literal support, on which S_s is PSD. Consequently every pairing ⟨S_s,R_i^σ⟩ and ⟨S_s,P_pair^σ⟩ is nonnegative. Their sum is ⟨S_s,A⟩=0, so each vanishes. The actual principal block S_s[246] has a one-dimensional kernel (the genuine W ray). Thus the nonzero PSD rank-one W^σ is a positive multiple of the original W matrix. Its unique offdiagonal entry at 26 is the same fixed rational w>0, forcing that multiple to equal one. Its 66 entry therefore says x^σ=x, a contradiction. This proves x rational when F is not identically zero. No assumption on conjugation of trigonometric parameters or the exposing S_s was made: S_s is kept fixed as a real supportwise PSD quadratic form.

## 5. Identically zero F: exact Möbius reduction and double-root argument

Suppose F is identically zero as a rational polynomial. Then the above formulas for T,J agree as rational functions, not just at the original x. On a sufficiently small interval around the actual x, the listed denominators and all positive triple masses and coordinates remain strictly positive. The recovered four blocks are then actual nonnegative rank-one PSD matrices with the fixed original offdiagonal entries and bottom diagonals. Thus A−R remains supported on 123, and only its 22,33 entries may vary.

Here
R22=(w² C+uD)/(x C), R33=(z² B+vD)/(y B).
Because N4=pC is an identity, evaluating at x=0 gives −u h² q(0)=−wh C(0), so w² C(0)+uD(0)=0 (D(0)=−wh q(0)). Therefore the numerator w² C+uD, of degree≤2, is divisible by x; its quotient E is affine rational. Similarly N5=qB evaluated at x=M (y=0) gives −v l² p(M)=−zl B(M), hence z² B(M)+vD(M)=0 and its degree≤2 numerator divisible by y. Its quotient H is affine rational. Thus R22=E/C and R33=H/B are rational Möbius functions, including possible constant or affine degeneracies. C,B are nonzero and positive close to actual x since T=pC/D,J=qB/D with p,q,D,T,J positive.

Write a0=A11>0,b0=A12,c0=A13 and fixed rational e0=A23−b0c0/a0. The 2×2 Schur complement of the varying P_pair has diagonals
Y22=A22−b0²/a0−E/C, Y33=A33−c0²/a0−H/B,
with fixed offdiagonal e0. At the actual point it is PSD rank one with positive diagonals, so det=0. Both diagonals remain strictly positive in some neighborhood. Its determinant equals G(x)/(C B), where
G=[(A22−b0²/a0)C−E][(A33−c0²/a0)B−H]− e0² C B
is a rational polynomial of degree≤2.

We claim G(x)<0 at every nearby x different from actual x0. Otherwise G≥0, the positive diagonals and CB>0 imply the Schur complement PSD and hence P_pair PSD. Together with the four PSD triangle blocks this furnishes another PSD block decomposition of the exact same rational A, each supported on actual principal support where S_s is PSD. Pairings again sum to zero and must each vanish. The W block must be on the same one-dimensional S_s[246] kernel, and its fixed positive 26 entry forces its 66 mass to be the original x0. This contradicts x≠x0. No nonnegative factorization of the tentative pair block is needed in this step.

Therefore G is nonzero, G(x0)=0, and G is strictly negative on both punctured sides. A nonzero polynomial of degree≤2 with a root of even multiplicity must be quadratic with double root. Its coefficients are rational; writing G=g2 x²+g1 x+g0 gives x0=−g1/(2g2) rational. This handles the identically-zero normalization polynomial without genericity, rank assumptions on a pencil determinant, or extending rational density to singular spectrahedra.

## 6. Factorization and exact scope

All pure sectors now have rational actual grouped contributions (or in the rank≤1 pair case, rational CP5 residue by the protected theorem). In the all-four rank-two case, x is rational, so every displayed block is rational; pair block is rational CP supported in order3, and each pure rank-one block is rational PSD nonnegative. A nonzero rational PSD nonnegative rank-one block can be written λ vvᵀ with positive rational λ and rational nonnegative v; four rational squares absorb λ. The known rational CP theorem of order≤4 handles the pair block. Concatenate these rational factor matrices. Together with the previously established mixed sector A16>0, all genuine Hildebrand Case6 exposures have rational factors.

This is a complete exposed-family closure, not a proof of rational CP for arbitrary order-six matrices. In particular all other Hildebrand types and general singular/nonexposed boundary conditions are not asserted here. No new general open-problem KPI is claimed. A separate exact replay verifies literal rational trigonometric kernels, matrix rank, all normalization formulas, missing cases, and degenerate polynomial reduction; mathematical proof is universal and not inferred from replay.

## Prior-art and exact controls

The primary paper is published as Afonin–Hildebrand–Dickinson, *Journal of Global Optimization* 79 (2021), 153–190, DOI 10.1007/s10898-020-00930-y. The exact Case6 trigonometric matrix and both strict inequalities were checked in the April 2020 primary PDF printed p.21. Targeted searches for rational factorization of the actual Case6 and order-six rational CP found prior general interior rational-factor theorem (Dutour Sikirić–Schürmann–Vallentin, 2017) and the actual extreme-ray classification, not a complete Case6 rational-factor treatment. The more general order5/6 problem remains explicit in Eriksson v2 §7 item2 per protected supplier; original PDF direct open was inaccessible on this audit. No world-first or global order6 claim.

Untouched accompanying Python exact replay PASS: 64 heterogeneous genuine rational trigonometric/scaling panels, 64 six-ray rank tests, 384 actual copositive minimal-ray zero/action checks, 640 exact moment tests, 960 missing-activity-mask controls. Three separately labelled synthetic identically-zero polynomial panels verify six exact Möbius reductions and degree≤2 Schur-polynomial numerators. All integer/rational or symbolic calculations; the synthetic cases do not purport to be genuine exposed matrices.

Independent audit: primary source and protected exact mixed supplier checked, all six-ray independence, supportwise PSD, quadratic conjugation/inertia, identically-zero Möbius/Schur argument and every branch checked. Untouched exact code and independent broader exact angles PASS (108 panels, 648 exact zero/PSD/rank checks). Full genuine Case6 exposure result together with its previously proved mixed sector; not the general order-six rational CP question.
