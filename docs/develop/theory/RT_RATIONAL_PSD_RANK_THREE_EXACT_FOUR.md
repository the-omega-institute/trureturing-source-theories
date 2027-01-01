# Exact rational-restricted PSD rank four for the literal integer real-rank-three witness

The actual matrix M from protected source-theories #2079 (head e5a0d9c27b489a250a244351518dfb7e50a5ddf9, merge fc3098744215e702c354c2f32897416ac34e21b5) / experiments #4707 (head 7b860a66e75d427326b48b7a446c18ab82459337, merge ad4c5db1f26f4b0abce4552e7ade14e02a4c8753) is
```
1 0 0 0 1 2
0 1 0 1 1 0
0 0 1 1 0 1
1 1 0 1 0 2
1 0 2 2 1 0
0 1 1 0 1 1
```
The previous protected source RT_RATIONAL_PSD_RANK_THREE_AND_CPSD_DOUBLING.md establishes real symmetric **asymmetric** PSD rank exactly 3 and excludes a rational size-three Gram on two independently chosen PSD families by a nonsquare cross-ratio. It does not determine the exact rational-restricted rank: it states finite size-six diagonal upper bound only. Protected #2084 / experiments #4711 establishes sharp minimum real rank at which field separation occurs (all rank≤2 rational), a different theorem. The present new same-witness result is exact rational-restricted PSD rank 4; no new public-problem KPI, no additional field-separation priority. No claim about the rational CPSD rank of its symmetric companion.

Use four physical coordinates e1,e2,e3,e4, with the former first axis duplicated into span(e1,e2), former second axis e3, former third axis e4. Let D=e1e1^T+e2e2^T, X=e1, Y=e1+e2. Define row PSD factors A_1,...,A_6:
A1=D,
A2=e3e3^T,
A3=e4e4^T,
A4=(X+e3)(X+e3)^T + e2e2^T,
A5=(Y+2e4)(Y+2e4)^T/2 + (e1−e2)(e1−e2)^T/2,
A6=(e3−e4)(e3−e4)^T.
In particular A4 has D on the first block, coordinate3 diagonal1, cross block X; A5 has D on first block, coordinate4 diagonal2, cross block Y. Every displayed coefficient is nonnegative rational, so all A_i are rational symmetric PSD; the first-block orthogonal rank-two residuals are literal, not numerical.

Define column PSD factors B_1,...,B_6:
B1=D/2,
B2=e3e3^T,
B3=e4e4^T,
B4=(e3+e4)(e3+e4)^T,
B5=(X−e3)(X−e3)^T,
B6=(Y−e4)(Y−e4)^T.
All rational symmetric PSD. Their trace products, computed directly as diagonal products and twice matching offdiagonal products or via rank-one identity tr(uu^T vv^T)=(u^T v)^2, give exactly the displayed M. The two nontrivial zero entries are A4 paired with B5: (X+e3)·(X−e3)=1−1=0 and e2·(X−e3)=0; A5 paired with B6: (Y+2e4)·(Y−e4)=2−2=0 and (e1−e2)·(Y−e4)=0. All remaining exact pairings are checked in the executable replay.

For completeness the previously protected lower: the 3×3 identity anchor forces size≥3 and at size3 all its anchor factors rank one (choose independent matched vectors in column ranges and use cross zero). In size3 row factors X4,X5 and column Y4 additionally rank one because each annihilates two independent opposite-family ranges from its zero pattern; prior proof establishes these exactly. The positive 2×2 entries rows4,5 columns4,1 are [[1,1],[2,1]], ratio 1/2, which cannot equal a rational square; for rank-one rational PSD factors, their positive trace products have this square cross-ratio invariant (rational diagonal scalings cancel). Thus rational size3 impossible. Together with the actual rational size4 factors, rank_real=3 and rank_Q=4.

Evidence: direct standard-library Fraction replay `experiments/rational-psd-rank-three-exact-four/replay.py` verifies all 36 trace entries, all PSD factors by weighted rank-one representations, and exact cross ratio 1/2 nonsquare. This is an exact upper completion of prior lower, not a new proof of the already delivered sharp minimum-rank threshold. Direct Python -B EXIT0; independently compared 36 literal matrix traces and 36 weighted-dot expansions. No Lean kernel claim.

Independent audit confirmed the literal #2079/#4707 donor, prior lower, and all new factor identities.
