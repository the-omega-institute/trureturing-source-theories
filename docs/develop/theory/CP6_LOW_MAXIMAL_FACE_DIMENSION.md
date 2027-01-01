# Exact low(6)=7 for maximal faces of the completely positive cone

## Literal public target and scope
Kostyukova–Tchemisova, *Refined Estimates on the Dimensions of Maximal Faces of Completely Positive Cones*, Linear Algebra Appl. 752 (2027), 131–151, §5 (https://arxiv.org/pdf/2603.09633; published https://www.sciencedirect.com/science/article/pii/S0024379526003290/pdf#page=20) expressly leaves exact low(n) or a sharper estimate in even order n≥6. Here low(n) is the minimum dimension of a maximal proper face of CP_n. We prove the first remaining even order, low(6)=7. Higher even orders are untouched. Holmgren–Zhang, ELA 41 (2025), 380–392, Theorems 4.8–4.9, https://journals.uwyo.edu/index.php/ela/article/download/9495/7105#page=12 already gives upper bound 7 at n=6; our new contribution is the matching lower bound. In particular no priority claim for the upper bound.

## Reduction to dual extreme rays
Write F(S)={X∈CP_6: <S,X>=0} for S∈COP_6. For arbitrary maximal proper face F, take x∈relint F. Since x is on the boundary of CP_6, a supporting nonzero S∈COP_6 exists with <S,x>=0. For every y∈F, relative interior gives x−ε(y−x)∈F for some ε>0, hence <S,y>=0. Maximality gives F=F(S). The nonzero closed pointed face {T∈COP_6:<T,x>=0} contains an extreme ray (slice by an interior dual functional to obtain a compact convex base); such an extreme ray is also extreme in COP_6. Its exposing matrix still annihilates F by the same relative-interior argument. Therefore it suffices to bound dim F(S) for every extreme copositive ray. No assumption that every extreme COP ray is exposed, nor that all CP faces are exposed, is needed.

For nonnegative zero vectors v of S, vvᵀ∈F(S). If v_1,…,v_6 form a basis, their outer products are independent by invertible congruence to standard basis. Any additional ray w distinct projectively from all six has at least two nonzero coordinates in this basis, yielding a nonzero offdiagonal in wwᵀ, independent of their diagonal span. Also if v_iᵀSv_j=0 then v_i+v_j is a nonnegative zero, and adds exactly such an independent outer product. For any zero v, Sv≥0 and (Sv)_k=0 for k∈supp v; thus compatibility follows from supp w⊆{k:(Sv)_k=0}.

## All extreme rays of COP_6
Use Afonin–Hildebrand–Dickinson, *The extreme rays of the 6×6 copositive cone*, https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf, §2, Lemmas 3.2 and 3.4, Theorem 5.1, Tables 1 and 4 (printed pp.27–28). Positive diagonal scaling and permutation induce invertible congruence on CP, preserving face dimension.

Nonexceptional extremes are nonnegative coordinate matrices or mixed-sign PSD rank one. For E_ij, i≠j, all six pure e_k and all 14 pair mixtures e_u+e_v except the designated pair are zeros; their outer span has dimension 20 by exclusive offdiagonals. For E_ii the five other pure rays and ten pair mixtures give dimension 15. For mixed-sign rank one aaᵀ, the zero cone a⊥∩R^6_+ contains a point with all coordinates positive, hence is relatively open in a⊥ near that point; its outer products span Sym(a⊥), dimension 15, by the polynomial identity principle for quadratic forms. Thus each nonexceptional extreme face has dim≥15.

Padded exceptional order-five S=S_5⊕0: exceptional extreme S_5 is irreducible with respect to the PSD cone (a nonzero PSD summand in a copositive decomposition would by extremality force S_5 PSD, contrary to exceptionality). Lemma 3.4 gives five independent minimal zeros v_i in R^5. In R^6 they remain zeros; e_6 and all five v_i+e_6 are zeros too. Congruence by basis v_1,…,v_5,e_6 gives independent eleven outer products by five distinct exclusive offdiagonals, so dimension≥11. Lower-order exceptional extremes do not exist by source classification.

Positive-diagonal exceptional order-six S: same PSD irreducibility argument and Lemma 3.4 give six independent minimal zeros. Cases 14–17 have seven distinct minimal zero rays; 18 has eight (Table 1), so the extra ray argument gives dimension≥7. Cases 1–13 and 19 have precisely six minimal zero rays, necessarily an independent basis. Cases 1–6 all contain size-two minimal supports 12 and 13. In diagonal-one normalization Lemma 3.2 gives S12=S13=−1 and S23=1, hence (e1+e2)^T S(e1+e3)=0; their sum is a zero adding the seventh dimension.

Remaining cases use Table 4 literal zero action and Table 1 literal supports. In each row below, selected zero u, zero w and required offsupport action rows are:
Case | supp u | supp w | offsupport rows forced zero in Su
7 | 26 | 123 | 1,3
8 | 134 | 135 | 5
9.1 | 456 | 246 | 2
9.2 | 12 | 135 | 3,5
10 | 246 | 456 | 5
11 | 123 | 125 | 5
12 | 124 | 125 | 5
13.1 | 123 | 234 | 4
13.2 | 123 | 234 | 4
19 | 145 | 156 | 6

Table 4 action refers to minimal zero ordinal; the exact replay encodes the Table 1 order (in particular Case 10 places 356 before 456). As supp w is contained in the union of supp u and the forced vanishing rows, each selected pair is compatible, irrespective of angle boundary values or additional optional zeros. All exceptional cases thus yield dimension≥7.

## Sharpness
Holmgren–Zhang Theorem 4.8 exhibits an exposed Case 19 extreme copositive ray, with six independent minimal zeros and exactly one pair compatible, whose complementary maximal face has dimension 7. Their Theorem 4.9 already bounds low(6)≤(6²−5·6+8)/2=7. Combining with the new all-extreme lower bound proves low(6)=7.

## Verification and priority
Exact standalone `jan02-cp6-low-maximal-face-dimension-replay.py` replay, SymPy integer matrices, EXIT0: 19 actual support cases, 10 action-zero subcharts, 15 compatible basis pairs, 57 extra-ray coordinate patterns, padded rank11 and nonexceptional ranks15/20. The analytic arguments establish independence universally, not merely sampled coordinate patterns. Both primary sources cited; latest Kostyukova–Tchemisova expressly leaves even n≥6 and no exact lower bound of 7 for n=6 located in bounded primary-source searches. This is an exact order-six settlement of their first remaining even order, not entire open even-order family. Independent proof audit, primary-source check and exact untouched replay PASS. No complete Lean claim; bounded priority search found no matching previous lower bound, not an exhaustive global-first certification.
