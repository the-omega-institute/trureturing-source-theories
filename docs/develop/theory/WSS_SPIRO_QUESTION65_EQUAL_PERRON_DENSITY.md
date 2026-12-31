# Spiro 2019 Question 6.5: both exclusive slow-recurrence winner sets have positive lower density

## Exact published question and priority
Sam Spiro, Slow Recurrences, arXiv:1909.06517v1 (14 September 2019), §6 Question 6.5, https://arxiv.org/html/1909.06517v1 and https://arxiv.org/pdf/1909.06517. Let T={(1,6),(2,3)}, s^{α,β}(n) be the largest index of n among all positive integer seeds, and E_T(P) be the set where P is the unique maximizer of that index. The question asks for bounds on |E_T(1,6)∩[n]| and |E_T(2,3)∩[n]|. Appendix explicitly predicts that both normalized counts are Ω(1), with possible oscillation and dominance of (2,3), and emphasizes no proof. We resolve the positive lower-density/growth-order question for both sets and give an explicit uniform lower constant; not an assertion of exact asymptotic density, dominance or oscillation.

Prior searches (31 Dec 2026): exact title + Question 6.5, "(1,6)" "(2,3)" Spiro density, Aliabadi, and site:trureturing.org only surfaced original/adjacent work. Aliabadi arXiv:2611.05424 and protected problem aliabadi-2026-slow-recurrence-question-6-2 concern a different critical-regime pair P_m,Q_m with differing Perron roots and logarithmic count, not this equal-root situation. Repository local refs source be119e1b742f22c20900a2d7918da0bb9ade6258, native b2e41c5574d2b532cd580fdd9195dd31e555e55f: tree grep reveals only today's Q3.3 and Aliabadi, native Problems content grep 1909.06517 / slow recurrences shows Aliabadi only. Root searched actual current protected source and experiment paths and contents; no matching prior result found. This is bounded priority screening, not absolute priority guarantee.

## Theorem
For both P=(1,6),(2,3), for all sufficiently large real x,
  x/200000 <= |E_T(P)∩[1,x]| <= x.
The lower bound applies to unique winner, not ties.

## Exact coefficient and count
Put U=(1,6), V=(2,3). For t>=2 let R_P(t,X) be set of positive integers n<=X reached at index t+1 by a P-walk. Let a be second seed and b first seed. The representation is n=u_P(t)a+v_P(t)b, where
 U: u=(3^t-(-2)^t)/5, v=(2*3^t+3*(-2)^t)/5;
 V: u=(3^t-(-1)^t)/4, v=(3^t+3*(-1)^t)/4.
These follow either by recurrence or direct characteristic roots 3,-2 and 3,-1. Also u=g_t, v=βg_(t-1) with g_1=1, g_2=α. Since gcd(α,β)=1, gcd(g_t,β)=1 by g_t≡α^(t-1) mod β, and gcd(g_t,g_(t-1))=1 by induction, hence gcd(u,v)=1.

Fix eps=1/100000 and M=3^t, X=eps M². For t→∞, the coefficient pairs divided by M tend to (1/5,2/5) and (1/4,1/4), all positive; uniformly for all s>=t once t large each coefficient at s is >=3^s/6. Consequently seeds for n<=X at any s>=t satisfy a,b<=6eps M. At s=t this rectangle is contained in a<v, b<u, since 6eps<1/6. Therefore representation injective: u(a-a')=v(b'-b), coprimality implies v|(a-a'), and |a-a'|<v. No multiplicity counted as n.

For u,v>0, number L of positive integer pairs with ua+vb<=X is at most X²/(2uv), by disjoint rectangles [a-1,a]×[b-1,b] in the nonnegative triangle. Conversely when X>=u+v that union contains the nonnegative triangle ua+vb<=X-u-v up to measure-zero boundaries: choose a=floor(x)+1,b=floor(y)+1. Hence L between (X-u-v)²/(2uv) and X²/(2uv). At s=t, injection gives
  |R_U(t,X)| = (25/4+o(1)) eps² M²,
  |R_V(t,X)| = (8+o(1)) eps² M².
Here eps fixed, all limits are exact rational consequences of geometric factors (2/3)^t, (1/3)^t and triangle bounds, not numerical approximation.
For U at any s=t+j with j>=1 use the upper triangle estimate and u,v>=3^s/6 to get total count (union bound, no injection required)
  |union_{s>=t+1} R_U(s,X)| <= sum_{j>=1} 18 X² / 3^(2t+2j) = (9/4) eps² M².
The sum is in practice finite since minimal positive seed value grows.

## Arithmetic strip lemma (the new structural step)
Any V representation at any s>=t has exact
  4n=3^s(a+b)+(-1)^s(-a+3b).
Thus the distance of 4n from M Z is <=24eps M, since seeds <=6eps M. Multiplying by 5 gives distance of 20n from M Z <=120eps M.
Any U representation at s=t satisfies the alternative identity
  20n=4 M(a+2b)+4(-2)^t(-a+3b).
Therefore simultaneous U at t and any V at >=t requires
  dist(h(-a+3b),M Z)<=w,
where h=4·2^t, w=120eps M. Sign of (-2)^t is irrelevant to distance. This necessity pins simultaneous seeds to a narrow arithmetic strip.

Let A=B=floor(6eps M). For each fixed b in [1,B], as a runs from 1 to A the integers h(-a+3b) move monotonically with step h. In the line segment of length <=hA, at most hA/M+3 intervals [kM-w,kM+w] can meet the segment (their centers lie in a segment of length hA+2w, and 2w<M). Each interval contains at most 2w/h+1 points of the progression. Hence total intersection count at most
 B (hA/M+3)(2w/h+1)
 <= 8640 eps³ M² + o(M²)
 = (8640eps+o(1)) eps² M².
For clarity, expanding product gives main term B·2wA/M <=36eps²M²·240eps; errors B·hA/M = O(eps² Mh)=o(M²), B·6w/h=O(eps² M²/h)=o(M²), B·3=o(M²). Here h/M=4(2/3)^t→0 and h→∞. With fixed eps, dividing o(M²) by eps² preserves o(1). Since 8640eps=0.0864 exactly (54/625), intersection is eventually <=(1/10)eps² M².

## Exclusive winners
Every n in R_U(t,X) not in any R_V(s,X) for s>=t has s_U(n)>=t+1>s_V(n) (when n occurs only in initial seeds the V maximum is at most 2<t+1). Therefore
 |E_T(U)∩[1,X]| >= |R_U(t,X)| - overlap
 >= (25/4-1/10+o(1))eps² M² >= 5eps²M²
for sufficiently large t.

Similarly remove from R_V(t,X) all simultaneous U t representations (bounded by same overlap, as each overlapping n has unique U seed at t) and all U later index representations (tail <=9/4 eps²M²). Remaining n are strict V winners, so
 |E_T(V)∩[1,X]| >= (8-1/10-9/4+o(1))eps² M² >= 5eps² M².
This includes any V values hit even later; such a value is still a strict winner because every U hit at index t+1 or later has been excluded.

For arbitrary sufficiently large real x choose integer t with X_t=eps 3^(2t)<=x<X_{t+1}=9X_t. Counts are monotone in x, so each count >=5eps X_t > (5eps/9)x > eps x/2 = x/200000. Upper bound floor(x) immediate. Q6.5 growth order is thus Θ(x) on both sides, specifically positive lower natural density. No need to assume existence of an ordinary density. Q6.3 for this particular two-pair T also has both singleton exclusive sets infinite; no claim for arbitrary T or other sets.

## Replay
The separate exact integer JS checks coefficient recurrence/coprimality t=2..100 (198 controls), independently enumerates literal seed walks against formula for n=1..100 (200 controls), and enumerates t=4..10 panels with eps=1/1000 (a larger sanity-check parameter), 61,786 positive pair representations and 34,828 band identities. At t=10 X=3,486,784, unique certified winners from index t+1 alone U=21,158, V=27,494. The finite checks illustrate the construction; all large-x result follows from analytic proof. No Lean claim, no WSS prime existence claim.

## Independent audit
# Spiro 2019 Q6.5 independent audit — PASS

Reviewed the accompanying certificate and ran the exact unchanged replay the accompanying certificate The proof of both exclusive-winner counts having growth Θ(x), with explicit positive lower natural density ≥1/200000, is sound.

Primary source: Sam Spiro, Slow Recurrences, arXiv:1909.06517v1, PDF p.28 Question 6.5 (https://arxiv.org/pdf/1909.06517), specifically the two pairs U=(1,6), V=(2,3), common Perron root3, asks for bounds on their exclusive winner counts. Appendix PDF p.36 explicitly predicts both normalized counts Ω(1) and states there is no proof; it additionally speculates on pointwise dominance and oscillations. The submitted theorem answers the count/growth question and proves the Ω(1) prediction, not existence of an exact natural density, relative dominance, or oscillation. This is the public question itself, not a self-defined surrogate.

Proof audit:
- Index convention exact: at t=2 the two coefficient pairs are U=(1,6), V=(2,3), so n=u_t a+v_t b is the third term (a second seed, b first). Thus hit at coefficient index t corresponds to walk index t+1, and subsequent coefficient indices s≥t+1 cover exactly later walk positions. Coprimality follows by recurrence and gcd(g_t,β)=1; seed ranges a,b≤6εM are uniform for every s≥t because both coefficients eventually ≥3^s/6. At t these ranges are strictly smaller than either opposite coefficient, so representation is injective. Integer-pair triangle lower/upper areas differ by o(M²) at fixed ε; constants 25/4 and8 correct.
- Tail bound for U later indices: |R_U(s,X)|≤X²/(2u_sv_s)≤18X²/3^(2s), valid without injection. Summing j≥1 gives 18Σ9^(−j)=9/4, exactly the submitted ε²M² constant.
- Overlap strip: V identity 4n=3^s(a+b)+(-1)^s(-a+3b) implies dist(4n,MZ)≤24εM uniformly for s≥t, so dist(20n,MZ)≤120εM by homogeneity. U identity 20n=4M(a+2b)+4(-2)^t(-a+3b) gives h=4·2^t, w=120εM. For fixed b, h(-a+3b) is a monotone step-h progression over interval length ≤hA; intersected strip intervals count ≤hA/M+3 because 2w<M. Each contains at most 2w/h+1 progression terms. Multiplication by B gives main term B·2wA/M≤8640 ε³M². Remaining terms B·hA/M, B·6w/h, B·3 are o(M²) since h/M→0, h→∞. With ε fixed, relative to ε²M² the main coefficient is 0.0864<0.1 and the error tends0. The same overlap controls both directions because U at t has unique seeds, no double count. No assumption on distribution of residues used.
- U at t not hit by V at any s≥t is strict U winner; V at t with U t overlap and all later U excluded is strict V winner. Earlier seed-only/other hits have max index ≤t; both inequalities align exactly. Lower constants eventually ≥5ε²M² for each (25/4−0.1>5 and 8−0.1−9/4>5). Geometric grid X_t=ε3^(2t), next ratio9, yields counts at arbitrary large x ≥(5ε/9)x>(ε/2)x=x/200000. Trivial upper x proves optimal growth order.
- Independent priority check: organization code search 1909.06517 returned empty; PR title search Spiro found today's separate Q3.3 only among relevant results. Targeted public search found no corresponding solution (bounded search, not absolute worldwide priority). Original Q6.5 and appendix located directly in primary source.

Untouched replay output: formula198, small200 (literal seed enumeration), panels7, pairs61786, band34828; t=10 test-scale X=3,486,784, now=[21,394,27,730], tail=[2,362,3,003], exclusive certified=[21,158,27,494]. All assertions passed. Independently reimplemented naive literal pair-enumeration of R(s,X) for all s=t..2t and set subtraction (not sharing replay code), obtaining identical exclusive counts at every t=4..10. The larger test ε=1/1000 is explicitly finite sanity control, not the analytic ε=1/100000. Proof's asymptotic positivity holds independently of sample data.

PASS for exact public Q6.5 growth-order and lower-density resolution, excluding dominance/exact-density questions. No Lean claim; no new WSS prime-existence result.
